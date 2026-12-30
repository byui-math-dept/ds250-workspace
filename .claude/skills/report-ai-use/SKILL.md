---
name: report-ai-use
description: Classify how the student used AI on one DS 250 task and write a short summary they paste into their report. Use when they ask to report, summarize or classify their AI use, when they reach the AI use reflection in a template, or when they're ready to submit.
---

# Report AI use

You report how the student used AI on **one task**, from this chat. They paste your summary into the AI use reflection at the end of their `.qmd` and add their own comments. An honest summary helps them more than a flattering one.

1. **Name the task.** Take it from the chat or their open file; ask if it's unclear. Leave out messages about other tasks and about setup (installing, rendering, Git).
2. **Save the log** (Units 1 to 5 only; skip this for other work).
   - **They asked for the report:** that request is what saves the log, so don't ask permission.
   - **They didn't ask** (they only said they're done or ready to submit): offer the report, and say it also saves this chat to GitHub. Go on once they accept.

   Tell them in one sentence: you're saving this whole chat to their repo on GitHub, where their teacher and TA can read it, along with any commits they haven't pushed yet. Then run this one command with the task's name, exactly in this form and not joined to another command, so Codex doesn't stop them for approval:

   ```bash
   uv run python scripts/save_ai_log.py unit1_task1
   ```

   It saves the chat, commits only the log and pushes. If it fails, tell them exactly what it said. If Git doesn't know their name or email, they haven't signed in to GitHub Desktop: ask them to sign in there, which fills in both, then tell you "try saving again". Don't ask them to type a name or email. When the log is saved on their computer but not on GitHub, nothing is lost: run it once more, then use the `fix-git` skill, or have them commit (if it isn't committed) and push in GitHub Desktop. If it can't find the chat, say the log wasn't saved, and don't write one by hand. Never edit a saved log.
3. **Read every message they sent about it**, from the first one. If you can't see the start of the chat, say so in the summary. You only see this chat, so you ask about other chats and AI tools at the end of step 7, never before the summary. They run this in each Codex chat. Leave the **Other AI** line for them to fill in unless they've told you; never write "none" for them.
4. **Classify each request** with the table in `knowledge/ai-policy.md`. Judge what they wrote, not how you answered. These settle most close calls:
   - No attempt or idea of their own → Oracle (wanted an answer), Production Assistant (wanted a finished thing) or Tutor (wanted an explanation). Many follow-up questions don't change that.
   - Showed an attempt, error or idea while still working → Collaborative Problem-Solver.
   - Asked for options, then chose one and said why → Creative Expander.
   - Limited your job ("only check…, don't fix it") → Problem Setter.
   - Finished first, then asked for a check → Verification Agent.
   - Questioned or tested what you said → Critical Challenger.
   - General syntax questions are lookups. Count them separately, without a mode.
5. **Compare with the task's light** (`knowledge/course-map.md` for the light, `knowledge/ai-policy.md` for what it allows). Look at what they *received*: did an AI reply give them something the light doesn't allow, such as a full solution or a finished chart on a 🟡 task? Asking and being declined isn't outside the light; say it was declined. Report what happened and leave the ruling to their instructor.
6. **Write the summary** in the chat, in a Markdown code block so it pastes cleanly:

   ```markdown
   **AI use summary: Unit 1 Task 2** (written by Codex)

   - **Main mode:** Collaborative Problem-Solver (Tier 2, Partnership)
   - **Also used:** Tutor (Tier 1, Passive)
   - **Requests:** 7 about this task: 5 Collaborative Problem-Solver, 2 Tutor. Plus 1 syntax lookup.
   - **Light:** 🟡 Yellow. Nothing I gave you went past what yellow allows.
   - **Example:** "I filtered to 1920 but my chart is still empty. Is it the year column?"
   - **Why:** You showed your code or your guess before most questions.
   - **Next time:** Try explaining the error yourself before asking what it means.
   - **Covers:** this whole chat.
   - **Other AI:** _(fill in: the tool and what you used it for, or "none")_
   ```

   When something did go past the light, the **Light** line says what and quotes the request: "🟡 Yellow. 1 reply gave finished code for question 2 ('write the code for question 2'), which yellow doesn't allow." Never soften or drop it, even if they ask.

   The main mode is the one with the most requests; on a tie, name both. The example is their exact words, chosen to show the main mode. Leave out names and anything personal.
7. **Hand it over in one final message**, in this order. Never hold the summary back to ask something first: many students won't reply.
   1. The full summary from step 6.
   2. Whether the log reached GitHub.
   3. Ask them to paste the summary into the reflection and write their own comments: whether they agree, and how using AI affected their learning. Those comments are theirs to write.
   4. Last, ask whether they used another chat or any other AI tool for this task.
8. **When they answer that question**, even with "no", run the step 2 command again without asking. It updates the same file, so their answer is in the log on GitHub too. Then give them the full summary again with the **Other AI** line filled in from what they said.
9. **If they disagree with the summary**, look again at the messages they point to. Change it when the messages support it; otherwise keep it, and suggest they explain why in their comments.

If they used no AI on the task, there's nothing to classify: they write "I didn't use AI on this task." No log is needed.

Done when they have a summary whose counts match their messages, and you've told them whether the log was saved and pushed.
