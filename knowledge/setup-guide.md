---
name: setup-guide
shape: reference
scope: The DS 250 setup steps in order, the course page for each, and known problems with their fixes.
consumed_by: [AGENTS.md, skills/setup, skills/fix-git]
last_updated: 2026-12-28
provenance:
  sources:
    - "Setup pages on the public course site, https://byuidatascience.github.io/DS250-Course-Polars/setup.html"
---

# Setup guide

Send students to the page for the full steps. If a page and this file disagree, the page wins.

Site: `https://byuidatascience.github.io/DS250-Course-Polars/` (paths below are relative to it).

## The steps, in order

| Step | Page | Done when |
|---|---|---|
| 1. Slack: join BYUI DSS | `setup.html` | They see their section's DS 250 channel |
| 2. VS Code and its extensions | `Setup/vs_code_setup.html` | Python, Jupyter and Quarto extensions are installed |
| 3. Git, a GitHub account, GitHub Desktop | `Setup/git_github_setup.html` | They're signed in to GitHub Desktop, and its **Git** settings show their name and email |
| 4. Get the repo: `/ds250-repo their-github-username` in their section's Slack channel | `Setup/workspace_setup.html` | They accepted the invitation and can open the repo |
| 5. Clone it (on the repo's GitHub page: **Code → Open with GitHub Desktop**) and open the folder in VS Code | `Setup/workspace_setup.html` | They see the `projects` folder in VS Code |
| 6. Codex, the AI tutor | `Setup/copilot_setup.html` | They're signed in |
| 7. Install uv, Python, the packages and Quarto: they type `setup` in Codex (`setup` skill), or type the commands on the page | `Setup/workspace_setup.html` | The Project 0 template renders |
| 8. SQL (Week 6) | `Setup/sql_setup.html` | `lahmansbaseballdb.sqlite` is in `projects/unit3/` |

## Three GitHub Desktop buttons

Point students to these first. They need no commands. If the buttons are hidden, there is work that isn't committed yet; the same choices are in the **Repository** menu.

- **Open in Visual Studio Code**: start working, with the whole folder open.
- **Show in Finder** (Mac) or **Show in Explorer** (Windows): find a file, such as the HTML for Canvas.
- **View on GitHub**: check that their work arrived.

## Which BYU-I login goes where

- **Slack**: the student email, three letters and five numbers (`abc12345@byui.edu`).
- **Codex / ChatGPT**: their username (`username@byui.edu`), *not* the student email.
- **GitHub**: their own GitHub account. If GitHub asks for single sign-on, they continue with their BYU-I account.

## The data didn't download

The templates load their data from the web each time they run. When the site hiccups, the error looks like broken code, but it isn't the student's mistake.

**How to recognize it:** the error is on the line that loads the data (`read_json`, `read_csv` or `requests.get`), the link is unchanged from the template, and the message is one of these:

- `InternalError(TapeError) at character 0 ('<')` (or character 1): the site sent an error page (`<html>`) instead of data.
- `object-store error`, `Max retries exceeded`, `ConnectionError`, `timed out`: the site couldn't be reached.

**What to do:**

1. Say it plainly: "The data didn't download. Your code is fine."
2. Compare the link with the template's (`git diff` on their file). If it changed, that's the problem: show them the original link.
3. Wait a minute and run it again. This usually fixes it.
4. If it fails again, have them open the link in a browser. If it doesn't open there either, it's their internet or the site: check the internet connection, then try later.
5. If it opens in the browser but still fails in Python, or it's still down after an hour, have them post the link and the error in the class Slack.

If you ran the code yourself, Codex may have blocked the internet. Ask the student to approve it before you blame the site.

Don't rewrite how the data loads, switch to another copy of the data, or turn off certificate checks.

## Known problems

- **`uv` not found**: close the terminal and open a new one, or restart VS Code. If it's still missing, install it:
  - Mac or Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
  - Windows: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
  - After installing, they quit VS Code completely and reopen it, so Codex can find `uv`. Check again after that.
- **"No module named …"**: they ran plain `python` or `quarto`. Use `uv run python …` or `uv run quarto …`. If it still fails, run `uv sync`.
- **Still "No module named" when rendering**: an old Jupyter kernel is in the way. In `uv run jupyter kernelspec list`, the `python3` line should point inside this workspace's `.venv`. If it points somewhere else, explain and ask first, then `uv run jupyter kernelspec remove -y python3`.
- **VS Code runs cells with the wrong Python**: choose **Select Kernel**, then the one in this workspace's `.venv`.
- **`uv sync` fails partway**: check the internet connection and free disk space, then run it again. It continues where it stopped.
- **`.venv` is damaged, or the folder was moved or renamed**: `.venv` holds only installed packages, none of their work. Ask, then delete it and run `uv sync`.
- **uv refuses matplotlib, seaborn, plotly, altair, bokeh or plotnine**: that's on purpose. The course uses lets-plot.
- **Windows: `uv sync` fails building `quarto-cli` with "No such file or directory" or "The filename or extension is too long"**: Windows limits file paths to 260 characters. Run `setx UV_CACHE_DIR C:\uv`, have them quit VS Code completely and reopen it, then `uv sync`. To retry in the same session, set `$env:UV_CACHE_DIR = "C:\uv"` as well.
- **Windows on ARM** (such as Snapdragon laptops; `$env:PROCESSOR_ARCHITECTURE` says `ARM64`): lets-plot has no ARM version, and Polars rejects the processor ("unknown feature flag"). Use the Intel version of Python: `setx UV_CACHE_DIR C:\uv`, `setx UV_PYTHON cpython-3.14-windows-x86_64-none`, `setx POLARS_SKIP_CPU_CHECK 1`, quit and reopen VS Code, delete `.venv` if there is one, then `uv sync` (about 10 minutes). If it still fails, they ask in the class Slack. The course also has a cloud computer option: `Setup/aws_setup.html`.
- **Unit 3 database missing**: the `get-baseball-db` skill.
- **Repo invitation missing or expired**: run `/ds250-repo` again in Slack. It never makes a second repo.
- **Codex says "Unauthorized"**: they're probably signed in with the wrong account. Sign out, then sign in with `username@byui.edu`. If it still happens, ask in the class Slack.
