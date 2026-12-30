#!/usr/bin/env bash
# Render every project template with the workspace's Quarto and Python.
# Usage: bash .github/render-templates.sh html|typst
# Used by .github/workflows/fresh-copy-check.yml; run it locally the same way.
set -euo pipefail
format="${1:?usage: render-templates.sh html|typst}"

# Templates that cannot render on a fresh copy yet.
skip=(
  # Its starter cell runs an empty SQL query, which errors even with the baseball
  # database present. The fix belongs in the course website's template; remove
  # this line once the fixed template is copied here.
  "projects/unit3/unit3_task2_template.qmd"
)

failed=0
while IFS= read -r qmd; do
  # Code-A-Long walkthroughs have blanks for students to fill in (and planned errors
  # the class video fixes), so they never render as written. CI doesn't test them;
  # their source is DS250_Polars_Course_Code, where changes get tested before copying here.
  if [[ "$qmd" == *_codealong_* ]]; then echo "SKIP  $qmd (Code-A-Long)"; continue; fi
  for s in "${skip[@]}"; do
    if [[ "$qmd" == "$s" ]]; then echo "SKIP  $qmd"; continue 2; fi
  done
  echo "::group::$format  $qmd"
  if uv run --locked quarto render "$qmd" --to "$format"; then
    echo "::endgroup::"; echo "OK    $qmd"
  else
    echo "::endgroup::"; echo "FAIL  $qmd"; failed=1
  fi
done < <(find projects -name '*.qmd' | sort)

exit "$failed"
