---
name: fix-setup
description: Check and repair the student's DS 250 setup, covering uv, Python, packages, Quarto, VS Code, the notebook kernel and Codex sign-in. Use when something won't install, run or render, for "uv not found" or "No module named", on a new computer, or when they ask what setup step is next.
---

# Fix setup

Setup isn't graded, so help fully: run the checks and make the fixes. Read `knowledge/setup-guide.md` first. It has the steps in order, the course's setup pages and the known problems.

1. **Find the first thing that fails.** From the workspace folder, run these in order and stop at the first failure:

   | Check | Command | Good |
   |---|---|---|
   | Right folder | list the files | `pyproject.toml` and `projects/` are there |
   | uv | `uv --version` | a version number |
   | Python and packages | `uv sync --locked` | finishes without an error |
   | Python version | `uv run python --version` | 3.14 |
   | Course packages | `uv run python -c "import polars, lets_plot, sklearn"` | no error |
   | Quarto | `uv run quarto --version` | a version number |
   | A real report | `uv run quarto render projects/project0/P0_template.qmd` | makes `P0_template.html` |

   If a command is blocked because it needs the internet, ask the student to approve it. That isn't a broken setup.
2. **Explain it** in one sentence, then fix that one thing with `knowledge/setup-guide.md`. For a problem not listed there, read the setup page for that step.
3. **Run the checks again** from the one that failed.
4. **Tell them what's next** in the setup steps, with the link to its page.

**Keep the workspace standard**, because everyone's has to match: don't use `pip` or Anaconda, install another Python or Quarto, edit `pyproject.toml` or `uv.lock` to get past an error, or uninstall software from other classes. Never ask for a password.

If two fixes haven't worked, stop. Write a short Slack message for them to post: their computer type, the step, the exact error, and what you tried.

Git and GitHub problems: use the `fix-git` skill. If the checks pass, or the error comes from the student's own code, it isn't setup: use the `debug-with-me` skill and the task's light.

Done when the Project 0 report renders, or they have that message.
