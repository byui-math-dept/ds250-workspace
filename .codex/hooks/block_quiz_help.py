"""Stop a message that asks for help with a Competency Quiz before Codex sees it.

Codex runs this for every message (.codex/hooks.json). It looks for words, so it
can't spot a pasted question that never mentions a quiz; the tutor's own rules
in AGENTS.md cover that. If this can't run, hooks.json lets the message through,
so a broken setup never stops a student from asking for help.
"""

import json
import re
import sys

QUIZ = re.compile(
    r"\bcomp(?:etency)?[.\s-]*quiz"  # competency quiz, comp. quiz
    r"|\bunit\s*(?:\w+\s+)?quiz"  # unit quiz, unit 3 quiz, unit three quiz
    r"|\b(?:the|my|this|our|next|upcoming|today'?s|tomorrow'?s)\s+(?:ds\s*250\s+)?quiz(?!\w*\s+column)"
    r"|\b(?:with|on|have|take|taking)\s+a\s+quiz"
    r"|\b(?:study|prep|review|ready)\w*\b.{0,20}\bfor\b.{0,20}\bquiz"
    r"|\bquiz(?:zes)?\s+(?:\d|answer|retake|(?:question|problem)\s*#?\d)",
    re.IGNORECASE,
)  # "quiz me on filter" and "quiz questions on joins" are practice, so they get through

REASON = (
    "Competency Quizzes are closed to AI, so I can't help with one. "
    "To practice the same skills, work on a Core Task from that unit, or ask me "
    'about a skill by name, such as "help me practice filter".'
)


def main() -> None:
    prompt = json.loads(sys.stdin.buffer.read()).get("prompt") or ""
    # VS Code can add open files above the student's own words.
    prompt = prompt.split("## My request for Codex:")[-1]
    if QUIZ.search(prompt.replace("\u2019", "'")):
        print(json.dumps({"decision": "block", "reason": REASON}))


if __name__ == "__main__":
    main()
