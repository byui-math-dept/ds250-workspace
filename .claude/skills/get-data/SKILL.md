---
name: get-data
description: Check a DS 250 unit's data file and replace it with a fresh copy if it's missing or broken. Use for "get the data", "get the baseball database", "my data file won't open", "file not found" on a course data file, or Unit 3 "no such table".
---

# Get the data

Setup, not graded work, so do it for them. The data is already in each unit's folder, so check before you replace anything.

1. **Find the file.** "Data" in `knowledge/setup-guide.md` lists each unit's file. If it's in `projects/unitN/` and opens, the file is fine and the code is looking in the wrong place: their `.qmd` belongs in that same folder, with the file name spelled exactly. Fix that and stop here.
2. **Explain and ask.** Say which file is missing or broken, and that a fresh copy replaces that unit's data files, including any changes they made to them. Their `.qmd` files aren't touched. Wait for a yes.
3. **Get it**, for that one unit:

   ```bash
   uv run python scripts/get_data.py unit3
   ```

   If Codex blocks the internet, ask the student to approve the command. If the download fails, their current file is unchanged: wait a minute and try once more, then have them post the error in the class Slack.
4. **Check it**: load the file and show its size or first rows.

Done when the file opens. Writing the analysis or the query is the graded part: leave that to them.
