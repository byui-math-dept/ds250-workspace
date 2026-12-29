---
name: go-back
description: Find an earlier version of a file in Git and bring it back safely. Use when the student deleted or broke something, says "it worked yesterday", or wants to undo changes or see an old version.
---

# Go back

1. **Find it.** Ask which file and roughly when it worked. Run `git log --oneline --date=short --format="%h %ad %s" -- <file>` and read the likely versions with `git show <commit>:<file>`. For a deleted file, run `git status` first. If it's listed there as deleted, the last saved version is in `HEAD`. If the deletion was committed, `git log --diff-filter=D --oneline -- <file>` finds that commit, and the file is in the one before it: `<commit>~1`.
2. **Show the difference** between that version and today's, in plain words. Name what they'd lose by going back. If only one part broke, offer to bring back just that part.
3. **Keep today's version.** Copy it to a new dated folder next to the repo, such as `../ds250-backup/2027-01-12-1430/`, keeping the folder structure. Never reuse a backup folder or use a temporary one. Tell them where it is. If the file is deleted, there's nothing to copy.
4. **Bring back only that file**, once they say yes: `git restore --source=<commit> -- <file>`. Other files stay as they are. If a command is blocked by Codex itself (no approval, no network, or it can't write to `.git`), ask the student to approve it. That isn't a Git problem.
5. **Check it.** Render or run it with them. Then offer to save it with the `save-my-work` skill.

If it isn't in `HEAD` or any commit, Git doesn't have it. Say so, then try VS Code: open the file and look at **Timeline** at the bottom of the Explorer panel.

Never use `git reset --hard`, `git checkout .` or `git clean`: they erase work that isn't saved.

On a 🟡 task, bring back what *they* wrote. Don't fill gaps with code of your own.

If two tries haven't worked, stop and write a short Slack message for them to post: which file, when it last worked, and what you tried.

Done when the version they wanted is back and today's version, if there was one, is in the backup.
