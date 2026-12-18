"""Fetch book data from Open Library and persist it in SQLite."""

import sqlite3
from typing import Any

import requests

API_URL = "https://openlibrary.org/search.json"
DATABASE_PATH = "books.db"


def main() -> None:
    response = requests.get(
        API_URL,
        params={"q": "python", "limit": 10},
        timeout=15,
    )
    response.raise_for_status()
    payload: Any = response.json()
    books = payload.get("docs") if isinstance(payload, dict) else None
    if not isinstance(books, list):
        raise ValueError("Open Library response does not contain a books list")

    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS books (
                source_key TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                authors TEXT NOT NULL,
                first_publish_year INTEGER
            )"""
        )
        for book in books:
            if not isinstance(book, dict) or not isinstance(book.get("key"), str):
                continue
            title = book.get("title")
            if not isinstance(title, str) or not title.strip():
                title = "Unknown"
            author_names = book.get("author_name", [])
            if not isinstance(author_names, list):
                author_names = []
            authors = ", ".join(
                name.strip()
                for name in author_names[:3]
                if isinstance(name, str) and name.strip()
            )
            year = book.get("first_publish_year")
            if not isinstance(year, int) or isinstance(year, bool):
                year = None
            connection.execute(
                """INSERT INTO books (source_key, title, authors, first_publish_year)
                   VALUES (?, ?, ?, ?)
                   ON CONFLICT(source_key) DO UPDATE SET
                       title = excluded.title,
                       authors = excluded.authors,
                       first_publish_year = excluded.first_publish_year""",
                (book["key"], title.strip(), authors, year),
            )

        rows = connection.execute(
            """SELECT title, authors, first_publish_year
               FROM books ORDER BY title"""
        ).fetchall()

    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
