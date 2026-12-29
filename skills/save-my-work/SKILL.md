---
name: save-my-work
description: Commit the student's work and push it to GitHub, teaching each Git step on the way. Use when they say "save my work", "commit", "push", "is it on GitHub?", or finish a task.
---

# Save my work

Their teacher and TA see only what's pushed. You run the steps; they learn what each one does and write the message.

1. **Look.** Run `git status` and `git diff --stat`. Tell them in plain words which files changed. Point out anything that doesn't belong (data over 50 MB, passwords or keys, files from outside the course) and leave it out.
2. **Ask for the message and a yes.** The message is one line saying what they did, in their words. If they're stuck, ask "What works now that didn't before?" Then get one yes to commit those files and push them. If they already gave you both, go ahead.
3. **Commit.** Stage the files by name, not with `git add .`, then `git commit -m "their message"`. Say what it does: a commit is a saved version on their computer.
4. **Push.** `git push` sends their commits to GitHub.
5. **Check.** Run `git fetch`, then `git status -sb`. Saved means nothing is listed as `ahead`. Tell them it's on GitHub, and what wasn't included, if anything.

Rendered `.html` files don't show up: they go to Canvas, not GitHub.

If a command is blocked by Codex itself (no approval, no network, or it can't write to `.git`), ask the student to approve it. That isn't a Git problem. If a step fails for another reason, use the `fix-git` skill. If they'd rather click, GitHub Desktop does the same: write a summary, **Commit to main**, **Push origin**.

Done when their commits are on GitHub, or they know exactly what's stopping it.
