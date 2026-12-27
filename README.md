# Campus events • PA2 v0.2.0
Local educational demo. Python 3.14.3, Django 5.2.20, Windows. From the repo root in PowerShell:

```
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py demo
.\.venv\Scripts\python manage.py test -v 2
.\.venv\Scripts\python manage.py runserver --noreload
```

Visit http://127.0.0.1:8000/ and use student, student2 or organizer with local-demo. Only seed a fresh disposable database. Register for Campus photo walk, try student2 (Full), check organizer roster, cancel as student and retry as student2. Events expire after 1–3 days. No real records or public hosting. The session key rotates on restart.

See PROTOCOL.md and results.txt (local paths removed). The test database test-campus.sqlite3 is disposable. For the planned PostgreSQL repeat, configure PGDATABASE, PGHOST, PGPORT, PGUSER and local libpq authentication for a dedicated disposable database with test database creation rights. Repeat migrate and test. Never use production credentials.

## Decisions
ADR1 F6/F10. A unique pair alone cannot prevent two different users taking the final seat. Lock the event before counting and inserting in one transaction. SQLite IMMEDIATE serializes writers, PostgreSQL uses row locking. Retest before release.
ADR2 F8/N1. Scope roster queries by club owner. An organizer group alone would allow cross-club reads. Shared ownership would require a new association.

## Development record
Protocol → initial migration and service → four local tests → PostgreSQL gate added to B3. See BACKLOG.md. Publishing, role grants, membership and attendance remain planned.

## AI Use Statement
I used AI tools for planning and testing. I asked AI for help to write the report and Django code.

## Key requests (summarized and translated)
- Use Assignment 1 and the Assignment 2 brief as the starting point.
- Prepare the report and implement the project on the local computer.
- Publish the source and test evidence to GitHub.
- Use simple English, follow the previous report format and remove code comments.
