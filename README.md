# DS 250 workspace

Your workspace for DS 250. One command installs Python, every package the course uses, and Quarto. Every project template is already in the `projects/` folder.

The same steps work on Windows, Mac and Linux.

## Set it up (once)

1. **Get your own private copy.** In your section's DS 250 Slack channel, type `/ds250-repo your-github-username`, confirm your profile, and accept the GitHub invitation.
2. **Copy it to your computer.** On your repo's GitHub page, click **Code → Open with GitHub Desktop**, then **Clone**.
3. **Open the folder in VS Code.** In GitHub Desktop, click **Open in Visual Studio Code**.

   Then add the course's extensions (add-ons for VS Code): click the **Extensions** icon on the left side, type `@recommended`, and click **Install** on Python, Jupyter, Quarto and Codex if you don't have them yet.

   **Shortcut:** once [Codex is set up](https://byuidatascience.github.io/DS250-Course-Polars/Setup/copilot_setup.html), type `setup` and it does steps 4 and 5 with you.

   Setting up Codex includes one step it won't ask you about: **trust the course hook**, a small check for Competency Quiz requests. That page shows where to click.
4. **Install uv**, the tool that installs everything else. In VS Code, open a terminal (**Terminal → New Terminal**) and paste the lines for your computer:

   Mac or Linux:

   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   Windows:

   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   setx UV_CACHE_DIR C:\uv
   ```

   The second line gives uv a short folder name. Without it, Windows stops the next step because some file paths are too long.

   Then **quit VS Code completely and open it again** (on a Mac, a new terminal is enough).
5. **Install Python, the packages and Quarto:**

   ```bash
   uv sync
   ```

   The first time takes a few minutes. You don't need to install Python or Quarto any other way.

## Render a project

Each task's template is in `projects/`, grouped by unit (`projects/unit1/`, `projects/unit2/`, …). Open the one for your task, write your work in it, then render it:

```bash
uv run quarto render projects/unit1/unit1_task1_template.qmd
```

The `.html` file appears next to the `.qmd`. Upload that to Canvas.

Stretch Tasks have no template: make a new `.qmd` in that unit's folder and render it the same way. You can also ask your AI tutor to export a file for you.

To make a PDF instead (no LaTeX needed):

```bash
uv run quarto render projects/unit1/unit1_task1_template.qmd --to typst
```

Charts made with lets-plot show up in the HTML file but not yet in the PDF.

The data for every unit is already in its folder, such as `projects/unit1/`. There is nothing to download. If a data file is missing or won't open, ask your AI tutor to "get the data", or run `uv run python scripts/get_data.py unit1` with your unit.

## If something goes wrong

- **`uv: command not found`**: close the terminal and open a new one, or restart VS Code.
- **Windows: `uv sync` fails while building `quarto-cli`, with "No such file or directory" or "The filename or extension is too long"**: run `setx UV_CACHE_DIR C:\uv`, quit VS Code completely, open it again, and run `uv sync`.
- **A package seems missing**: run `uv sync` again.
- Still stuck? Post the full error message in the class Slack.

## Windows on ARM

**Windows on ARM** (for example, Snapdragon laptops) needs three extra settings, because some course packages have no ARM version yet. To check, open **Settings → System → About** and look for "ARM-based processor". If you have one, run these after installing uv, then quit VS Code and open it again:

```powershell
setx UV_CACHE_DIR C:\uv
setx UV_PYTHON cpython-3.14-windows-x86_64-none
setx POLARS_SKIP_CPU_CHECK 1
```

Then run `uv sync` as usual. It can take 10 minutes. This is new, so if something doesn't work, ask in the class Slack.
