---
name: fix-git
description: Diagnose and fix Git and GitHub problems in the student's course repo without losing work. Use for a failed commit, push or pull, sign-in or permission errors, "rejected", merge conflicts, files too large, or when they say Git is broken.
---

# Fix Git

Git isn't graded, so help fully. **Their work comes first: nothing uncommitted may be lost.**

1. **Look before touching.** Run `git status`, `git branch -vv`, `git remote -v` and `git log --oneline -5`, and read the error. Tell them in one sentence what's wrong.
2. **Back up.** If the fix changes files or history, first copy their changed files to a new dated folder next to the repo, such as `../ds250-backup/2027-01-12-1430/`, keeping the folder structure. Never reuse a backup folder or use a temporary one. Tell them where it is.
3. **Fix it**, naming each command and what it does. If a command is blocked by Codex itself (no approval, no network, or it can't write to `.git`), ask the student to approve it. That isn't a Git problem. Before you commit or push, list the files, ask for their one-line message, and get one yes that covers both.
   - **"Please tell me who you are"**: they haven't signed in to GitHub Desktop. Have them sign in; it fills in their name and email from their GitHub account. Then try again. Only if it's still missing, ask for their name and the email on their GitHub account, then `git config user.name "…"` and `git config user.email "…"`.
   - **Asks for a password, "Authentication failed", "could not read Username"**: GitHub doesn't take passwords here. Have them push from GitHub Desktop, or from VS Code's **Source Control** panel, which opens a browser sign-in. Never ask for a password or token in the chat.
   - **"Repository not found", 403, or SSO**: have them open the repo's link in their browser, accept the invitation if it's still waiting, and finish the BYU-I sign-in. Then sign out of GitHub Desktop and back in. Also check that `git remote -v` shows their own `ds250-` repo.
   - **"Rejected", "fetch first"**: GitHub has commits this computer doesn't. Commit their work, then `git pull --no-rebase --no-edit`, then push.
   - **Merge conflict**: show both versions of each spot and ask which to keep, or both. The choice is theirs. Remove the `<<<<<<<`, `=======` and `>>>>>>>` lines, render the file if it's a `.qmd`, then `git add` it and `git commit --no-edit`.
   - **File too large (over 100 MB)**: if it's in the last commit and not pushed, `git reset --soft HEAD~1`, unstage that file, and commit the rest. If it's in an older commit, stop and send them to their teacher or TA.
   - **"index.lock"**: close GitHub Desktop and wait for other Git commands to finish. Delete the lock file only when nothing is using Git.
   - **"Not a git repository"**: they opened the wrong folder. Have them open the whole `ds250-` folder in VS Code.
4. **Prove it.** Run `git status -sb` and check that their files are still there.

**Never** force-push, `git reset --hard`, `git clean`, discard changes, delete the repo or its `.git` folder, change where the repo points, or change who can see it. If a fix seems to need one of these, or two tries haven't worked, stop. Write a short Slack message for them to post: what they were doing, the exact error, and what you tried.

Done when the push works and no work is lost, or they have that message.
