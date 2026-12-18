"""Import users from CSV into SQLite, upserting by normalized email."""

import csv
import sqlite3
from pathlib import Path

CSV_PATH = Path(__file__).parent / "data" / "users.csv"
DATABASE_PATH = "users.db"


def main() -> None:
    with CSV_PATH.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        required_headers = {"name", "email"}
        if reader.fieldnames is None or not required_headers.issubset(reader.fieldnames):
            raise ValueError("CSV must contain 'name' and 'email' headers")
        users: list[tuple[str, str]] = []
        for row_number, row in enumerate(reader, start=2):
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().casefold()
            if not name or not email:
                raise ValueError(f"CSV row {row_number} has a blank name or email")
            users.append((name, email))

    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )"""
        )
        connection.executemany(
            """INSERT INTO users (name, email) VALUES (?, ?)
               ON CONFLICT(email) DO UPDATE SET name = excluded.name""",
            users,
        )
        rows = connection.execute(
            "SELECT id, name, email FROM users ORDER BY id"
        ).fetchall()

    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
