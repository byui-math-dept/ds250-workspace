---
name: setup
description: Set up the student's DS 250 workspace for the first time (install uv, then Python, the packages and Quarto), or check and repair it, covering uv, Python, packages, Quarto, VS Code, the notebook kernel and Codex sign-in. Use for "setup", "/setup", "set up my workspace" or "install uv", when something won't install, run or render, for "uv not found" or "No module named", on a new computer, or when they ask what setup step is next.
---

# Setup

Setup isn't graded, so help fully: run the checks and make the fixes. Read `knowledge/setup-guide.md` first. It has the steps in order, the course's setup pages and the known problems.

## First-time setup

For "setup", "/setup", "set up my workspace" or "install uv". Say in one or two plain sentences what you'll install (uv, then Python, the course packages and Quarto) and that it takes a few minutes. Tell them Codex will ask them to approve commands, and that a "Command failed" message just before it asks is normal. Before each approval, say in plain words what the command does (for example, "this checks your processor, then installs Python and the course packages"). Once they say yes:

1. **Check for uv**: `uv --version`. If it's there, skip to 3.
2. **Install uv** with the command for their computer in `knowledge/setup-guide.md`. This terminal won't find it yet, so for the rest of this chat run it by its full path: `~/.local/bin/uv` on Mac or Linux, `& "$env:USERPROFILE\.local\bin\uv.exe"` on Windows.
3. **Install the rest**: `uv sync --locked` on Mac or Linux. On Windows, run `powershell -ExecutionPolicy ByPass -File scripts\install_windows.ps1` instead. It checks the processor itself and prints it.
4. **Windows only**: VS Code sees the saved settings after a restart. Until then, set `$env:UV_CACHE_DIR = [Environment]::GetEnvironmentVariable("UV_CACHE_DIR", "User")` in the same command as each `uv` call in this chat, and `$env:POLARS_SKIP_CPU_CHECK = "1"` too if the script printed `Processor: ARM64`.
5. **Prove it**: render `projects/project0/P0_template.qmd`, and tell them how to open the report with **Show in Finder** or **Show in Explorer** in GitHub Desktop.
6. **Check the VS Code extensions.** Python, Jupyter and Quarto are needed to run code cells. Look for `ms-python.python`, `ms-toolsai.jupyter` and `quarto.quarto` in `code --list-extensions`. If `code` isn't found, ask them to look in VS Code's Extensions panel. If one is missing, have them open that panel, type `@recommended` and click **Install** on each.
7. **Check that Git knows who they are**: `git config user.name` and `git config user.email`. If `git` isn't found, have them quit VS Code completely and reopen it, then check again; if it's still missing, they install Git from step 3's page. If either is empty, they skipped part of step 3 in the setup guide. Tell them so kindly, say why it matters (without it, their work and AI reports can't be saved to GitHub), and have them sign in to GitHub Desktop. Signing in fills in both from their GitHub account, so don't ask them to type a name or email. Include the link to the step's page. Check again when they say they're signed in.
8. **Have them trust the course hook.** Ask whether they already did it from the setup page; if so, move on. If not, give them the clicks, because Codex in VS Code doesn't ask: the gear at the top right of the Codex panel, **Codex settings → Hooks**, their `ds250-` folder under **From Projects**, then **Trust**. Say what it is: a small check on each message for Competency Quiz requests, which are closed to AI. It doesn't change files or send anything. You can't see whether it's done, so ask them to tell you when it is.
9. **Have them quit VS Code completely and reopen it**, so every new terminal finds uv. Setup isn't complete until the report opens, the extensions are there, Git has their name and email, and they've trusted the hook.

If a step fails, use the checks below.

## Check and repair

1. **Find the first thing that fails.** From the workspace folder, run these in order and stop at the first failure:

   | Check | Command | Good |
   |---|---|---|
   | Right folder | list the files | `pyproject.toml` and `projects/` are there |
   | uv | `uv --version` | a version number |
   | Git name and email | `git config user.name` and `git config user.email` | both show something; if not, use step 7 above |
   | Python and packages | the install command in step 3 | finishes without an error; on Windows it ends with `Ready:` |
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

Done when the Project 0 report renders, Git has their name and email, and they've trusted the course hook, or they have that message.
