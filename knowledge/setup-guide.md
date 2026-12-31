---
name: setup-guide
shape: reference
scope: The DS 250 setup steps in order, the course page for each, where each unit's data is, and known problems with their fixes.
consumed_by: [AGENTS.md, skills/setup, skills/fix-git, skills/get-data, skills/debug-with-me]
last_updated: 2026-12-28
provenance:
  sources:
    - "Setup pages on the public course site, https://byuidatascience.github.io/DS250-Course-Polars/setup.html"
---

# Setup guide

Send students to the page for the full steps. If a page and this file disagree, the page wins, except about data: it's already in the workspace, even if a page says to download it.

Site: `https://byuidatascience.github.io/DS250-Course-Polars/` (paths below are relative to it).

## The steps, in order

| Step | Page | Done when |
|---|---|---|
| 1. Slack: join BYUI DSS | `setup.html` | They see their section's DS 250 channel |
| 2. VS Code and its extensions | `Setup/vs_code_setup.html` | Python, Jupyter and Quarto extensions are installed |
| 3. Git, a GitHub account, GitHub Desktop | `Setup/git_github_setup.html` | They're signed in to GitHub Desktop, which gives Git their name and email |
| 4. Get the repo: `/ds250-repo their-github-username` in their section's Slack channel | `Setup/workspace_setup.html` | They accepted the invitation and can open the repo |
| 5. Clone it (on the repo's GitHub page: **Code → Open with GitHub Desktop**) and open the folder in VS Code | `Setup/workspace_setup.html` | They see the `projects` folder in VS Code |
| 6. Codex, the AI tutor | `Setup/copilot_setup.html` | They're signed in and have trusted the course hook |
| 7. Install uv, Python, the packages and Quarto: they type `setup` in Codex (`setup` skill), or type the commands on the page | `Setup/workspace_setup.html` | The Project 0 template renders |
| 8. SQL (Week 6) | `Setup/sql_setup.html` | The test query on that page shows a table |

## Three GitHub Desktop buttons

Point students to these first. They need no commands. If the buttons are hidden, there is work that isn't committed yet; the same choices are in the **Repository** menu.

- **Open in Visual Studio Code**: start working, with the whole folder open.
- **Show in Finder** (Mac) or **Show in Explorer** (Windows): find a file, such as the HTML for Canvas.
- **View on GitHub**: check that their work arrived.

## Which BYU-I login goes where

- **Slack**: the student email, three letters and five numbers (`abc12345@byui.edu`).
- **Codex / ChatGPT**: their username (`username@byui.edu`), *not* the student email.
- **GitHub**: their own GitHub account. If GitHub asks for single sign-on, they continue with their BYU-I account.

## Data

Every unit's data is already in the workspace, next to its templates. Nothing needs downloading.

| Unit | File in `projects/unitN/` | Loads with |
|---|---|---|
| 1 | `names_year.csv.gz` | `pl.read_csv` (it opens the compressed file as it is) |
| 2 | `flights_missing.json`; `mtcars_missing.json` (Code-A-Longs) | `pl.read_json` |
| 3 | `lahmansbaseballdb.sqlite` | `sqlite3.connect`, then `pl.read_database` |
| 4 | `dwellings_ml.csv`; optional `dwellings_neighborhoods_ml.csv`, `dwellings_denver.csv` | `pl.read_csv` |
| 5 | `StarWars_with_emails.csv` | `pl.read_csv` with `encoding="utf8-lossy"` |

When data won't load, it's a setup problem, not graded work. Help fully:

- **File not found, or Unit 3 "no such table"**: their `.qmd` isn't in the same folder as the data, or the name is misspelled. Move the `.qmd` into that unit's folder. (SQLite makes a new, empty database when the name or folder is wrong, so "no such table" means it opened the wrong file. Delete the empty one after they say yes.)
- **The data file is missing, empty (0 bytes) or won't open**: the `get-data` skill gets a fresh copy. Check the size first for Unit 3 "no such table": if the database was deleted, SQLite leaves an empty file with the right name.
- **Data they load from a web link** (their own data, or an older copy of a template) fails with `TapeError … ('<')`, `object-store error`, `Max retries exceeded` or `timed out`: the download failed, and their code is probably fine. Tell them so. If it's course data, use the file in the folder. Otherwise wait a minute and rerun, then open the link in a browser: if it doesn't open there, it's the site or their internet. If Codex ran the code, it may have blocked the internet; ask them to approve it. Don't turn off certificate checks.

## The install command

Installs Python, the course packages and Quarto. Safe to run again, and it's the repair for most problems below.

- **Mac or Linux**: `uv sync --locked`
- **Windows**: `powershell -ExecutionPolicy ByPass -File scripts\install_windows.ps1`. It checks the processor and adds the Windows on ARM settings only on those laptops. Always use it instead of plain `uv sync`.

## Known problems

- **No Run Cell buttons, or a `.qmd` opens as plain text**: the Quarto, Python or Jupyter extension is missing. In VS Code's Extensions panel, type `@recommended` and install them.
- **Codex asks them to review or trust a hook**: that's the course's quiz block. It checks each message for Competency Quiz requests, which are closed to AI, and stops those. Ask them to approve it. Codex skips it until they do. In VS Code, Codex doesn't ask: it's under the gear at the top right of the Codex panel, **Codex settings → Hooks**, then their `ds250-` folder, then **Trust**.
- **"Restricted Mode" banner, or Codex or other extensions are missing**: they haven't trusted the folder. Click **Manage** on the banner, then **Trust**.
- **Windows asks whether to let Visual Studio Code through the firewall**, the first time they run a cell: it can appear because VS Code starts Python to run the code. Our test clicked **Allow** and cells ran. Cancel hasn't been tested. If they can't click Allow (it may need an administrator), have them cancel and run the cell again to see if it works.
- **"Command failed", then Codex asks for approval; or "access denied" on `C:\uv`**: normal on Windows. uv keeps its files outside the course folder, so Codex needs the student's OK. Say what the command does and ask them to approve it. It isn't a broken setup.
- **`uv` not found**: close the terminal and open a new one, or restart VS Code. If it's still missing, install it:
  - Mac or Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
  - Windows: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
  - After installing, they quit VS Code completely and reopen it, so Codex can find `uv`. Check again after that.
- **"No module named …"**: they ran plain `python` or `quarto`. Use `uv run python …` or `uv run quarto …`. If it still fails, run the install again.
- **Still "No module named" when rendering**: an old Jupyter kernel is in the way. In `uv run jupyter kernelspec list`, the `python3` line should point inside this workspace's `.venv`. If it points somewhere else, explain and ask first, then `uv run jupyter kernelspec remove -y python3`.
- **VS Code runs cells with the wrong Python**: choose **Select Kernel**, then the one in this workspace's `.venv`.
- **The install fails partway**: check the internet connection and free disk space, then run it again. It continues where it stopped.
- **`.venv` is damaged, or the folder was moved or renamed**: `.venv` holds only installed packages, none of their work. Ask, then delete it and run the install again.
- **uv refuses matplotlib, seaborn, plotly, altair, bokeh or plotnine**: that's on purpose. The course uses lets-plot.
- **Windows: `uv sync` fails building `quarto-cli` with "No such file or directory" or "The filename or extension is too long"**: Windows limits file paths to 260 characters. The Windows install script gives uv a short folder, so run it.
- **Windows on ARM** (such as Snapdragon laptops): lets-plot has no ARM version, and Polars rejects the processor ("unknown feature flag"). The Windows install script detects ARM and uses the Intel version of Python (about 10 minutes). Don't save `UV_PYTHON` with `setx`: it would break their other courses. Then they quit and reopen VS Code. If it still fails, they ask in the class Slack. The course also has a cloud computer option: `Setup/aws_setup.html`.
- **Repo invitation missing or expired**: run `/ds250-repo` again in Slack. It never makes a second repo.
- **Codex says "Unauthorized"**: they're probably signed in with the wrong account. Sign out, then sign in with `username@byui.edu`. If it still happens, ask in the class Slack.
