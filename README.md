# AccuKnox AI Security Engineer Trainee Assignment

A working draft of the technical assignment, with runnable Python examples, conceptual answers, and links to the candidate's existing projects. Review the self-assessment before submission; it is deliberately not guessed on your behalf.

## Contents

- [Assignment 1: Python and databases](assignment-1/README.md)
- [Assignment 2: LLMs and vector databases](assignment-2/answers.md)
- [Assignment 3: Project showcase](assignment-3/project-showcase.md)
- [Four-minute video outline](assignment-3/video-outline.md)

## Run the examples

Requires Python 3.10 or later. Install the two third-party packages with `python -m pip install -r requirements.txt`.

```bash
python assignment-1/q1_api_books.py
python assignment-1/q2_student_scores.py
python assignment-1/q3_csv_import.py
```

The book example calls Open Library. The student chart uses synthetic fixture data by default; to use a real API, set `STUDENT_SCORE_API_URL` to an endpoint returning a JSON list of `{ "name": "...", "score": 0 }` objects (or an object with a `students` list). The sample CSV and JSON are in `assignment-1/data/`.

Generated SQLite databases and chart images are local outputs and should not be committed.

## Existing project links

- Python / AI security project: [DriftWatch-TE](https://github.com/Rdvprasad36/DriftWatch-TE)
- Database schema project: [VIIT-AMS SQL schema](https://github.com/Rdvprasad36/VIIT-AMS/blob/main/supabase_schema.sql)
- Additional Python project: [TalentAI-IQ](https://github.com/Rdvprasad36/TalentAI-IQ)

## Before submitting

1. Replace the self-assessment placeholders in Assignment 2 with ratings you can defend.
2. Add candidate details only if required by the submission form; avoid publishing contact details in this public repository.
3. Run each program and check its output in your environment.
4. Export the final document to PDF if the application requires it, and add your own video and Drive links to the form. Those personal submission steps are not represented as completed here.
