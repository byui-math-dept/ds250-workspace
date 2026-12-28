---
name: export-html
description: Render a DS 250 student's .qmd to one self-contained HTML file they can upload to Canvas, and show them where it is. Use when they ask to export, render, convert to HTML, or "get this ready to submit", or when their uploaded HTML lost its charts or styling.
---

# Export to HTML

Rendering isn't graded work, so help fully. The code and writing inside the report are graded: leave them as the student wrote them.

1. **Find the file.** Use the `.qmd` they have open or name. If more than one fits, ask which. Have them save it first.
2. **Render it** from the workspace folder, with their file's path in quotes:

   ```bash
   uv run quarto render "projects/unit1/unit1_task1_template.qmd" --to html
   ```

   `_quarto.yml` keeps charts and styling inside the one file. If a `_files` folder appears beside the `.html`, the file's own header turned that off: remove `embed-resources: false` or `self-contained: false` from it and render again. Put the file path right after `render`; with an option first, Quarto renders the whole project.
3. **If it fails**, read the error.
   - A setup problem (`uv`, Quarto, a missing package, no network): fix it with them.
   - An error in their own code: switch to the `debug-with-me` skill. Never hide it with `error: true`, `eval: false` or by deleting the cell.
4. **Check the result.** The command finished without an error, and the `.html` beside the `.qmd` is newer than the `.qmd`.
5. **Hand it over.** Give the full path to the `.html`. Ask them to open it in a browser and check that every chart, table and written answer shows, that their name is on it, and that their AI use is cited. Then they upload that one `.html` file to Canvas, not the `.qmd` and not a link.

If they change the `.qmd` afterward, they need to export again.

Done when the student has opened the new HTML file and knows which file to upload.
