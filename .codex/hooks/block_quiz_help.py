"""Stop a message that asks for help with a Competency Quiz before Codex sees it.

Codex runs this for every message (.codex/hooks.json). It looks for words, so it
can't spot a pasted question that never mentions a quiz; the tutor's own rules
in AGENTS.md cover that.
"""

import json
import re
import sys

QUIZ = re.compile(
    r"\bcomp(?:etency)?[\s-]*quiz"  # competency quiz, comp quiz
    r"|\bunit\s*\d?\s*quiz"  # unit quiz, unit 3 quiz
    r"|\b(?:the|my|this|our|next|today'?s|tomorrow'?s)\s+quiz"
    r"|\bquiz(?:zes)?\s+(?:question|problem|answer|retake)",
    re.IGNORECASE,
)  # "quiz me on filter" is practice, so it gets through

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
