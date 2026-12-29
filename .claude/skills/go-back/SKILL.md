---
name: go-back
description: Find an earlier version of a file in Git and bring it back safely. Use when the student deleted or broke something, says "it worked yesterday", or wants to undo changes or see an old version.
---

# Go back

1. **Find it.** Ask which file and roughly when it worked. Run `git log --oneline --date=short --format="%h %ad %s" -- <file>` and read the likely versions with `git show <commit>:<file>`. For a deleted file, start with `git log --diff-filter=D --name-only`.
2. **Show the difference** between that version and today's, in plain words. Name what they'd lose by going back. If only one part broke, offer to bring back just that part.
3. **Keep today's version.** Copy it to `../ds250-backup`, next to the repo (never a temporary folder), before changing anything, and tell them where it is.
4. **Bring back only that file**, once they say yes: `git restore --source=<commit> -- <file>`. Other files stay as they are.
5. **Check it.** Render or run it with them. Then offer to save it with the `save-my-work` skill.

If it was never committed, Git doesn't have it. Say so, then try VS Code: open the file and look at **Timeline** at the bottom of the Explorer panel.

Never use `git reset --hard`, `git checkout .` or `git clean`: they erase work that isn't saved.

On a 🟡 task, bring back what *they* wrote. Don't fill gaps with code of your own.

Done when the version they wanted is back and today's version is still in the backup.
