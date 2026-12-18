# Assignment 1 - Python and Database Programming

## Question 1: API retrieval and SQLite

`q1_api_books.py` fetches Python-related book records from Open Library Search, validates the response, and stores title, authors, year, and the Open Library key in SQLite. The source key is unique, so rerunning the script updates existing records instead of duplicating them. SQL values are parameterized.

Run: `python assignment-1/q1_api_books.py`

## Question 2: Student scores and chart

`q2_student_scores.py` accepts a JSON API URL through `STUDENT_SCORE_API_URL`, calculates the mean score, and saves a bar chart as `student_scores.png`. As public student-score APIs are not suitable for this exercise, the default is an explicitly synthetic JSON fixture in `data/student_scores.json`. Set the environment variable to a permitted endpoint to use live data. The expected response is a list of objects with `name` and numeric `score` fields, or an object containing that list under `students`.

Run with fixture: `python assignment-1/q2_student_scores.py`

Run with an API: `STUDENT_SCORE_API_URL=https://example.test/api/scores python assignment-1/q2_student_scores.py`

## Question 3: CSV import into SQLite

`q3_csv_import.py` reads `data/users.csv`, checks that the required headers and values exist, and inserts records into SQLite with parameterized SQL. Email is normalized and unique; rerunning the import updates a matching user's name rather than creating duplicate rows.

Run: `python assignment-1/q3_csv_import.py`

## Questions 4 and 5: Existing work

**Most complex Python code:** [DriftWatch-TE](https://github.com/Rdvprasad36/DriftWatch-TE). It is a Python research harness for evaluating security drift in hosted LLM agents, including indirect prompt-injection scenarios, English/Telugu/Tenglish attack conditions, deterministic outcome checks in a simulated shop, and offline tests. The repository README documents its provider integrations, analysis pipeline, locked suites, and CI. A further Python example is [TalentAI-IQ](https://github.com/Rdvprasad36/TalentAI-IQ), whose ranking pipeline streams candidates and maintains a top-100 heap.

**Most complex database work:** [VIIT-AMS PostgreSQL/Supabase schema](https://github.com/Rdvprasad36/VIIT-AMS/blob/main/supabase_schema.sql). The schema defines role and status enums plus related tables for users, assets, requests, maintenance logs, audits, notifications, and utilization reports. It uses primary keys, unique constraints, foreign keys, and delete behavior to express relationships. This answer refers to the schema in the repository; do not claim database implementation details beyond work you personally completed. Before any production use, review authentication design and ensure plaintext passwords are never stored.
