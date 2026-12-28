---
name: get-baseball-db
description: Download the Unit 3 baseball database (lahmansbaseballdb.sqlite) into the student's workspace. Use when they ask to get, install or download the baseball or SQL database, or when Unit 3 code fails with "no such table" or can't open the database.
---

# Get the baseball database

This is setup, not graded work, so do it for them.

1. From the workspace folder, run:

   ```bash
   uv run python scripts/get_baseball_db.py
   ```

   It saves `lahmansbaseballdb.sqlite` (63 MB) in `projects/unit3/`. It prints nothing if a complete copy is already there. If it can't reach the internet, ask the student to approve network access or to run the command in their own terminal.
2. Check that `projects/unit3/lahmansbaseballdb.sqlite` exists and is about 63 MB.
3. If their code still says "no such table", it is opening a different file. SQLite makes a new, empty database when the path is wrong. Their `.qmd` belongs in `projects/unit3/`, and the path in `sqlite3.connect()` should be `lahmansbaseballdb.sqlite`.

Done when the file is there and their code can read a table. Writing the query is the graded part: leave that to them.
