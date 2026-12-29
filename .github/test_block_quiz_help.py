"""Check .codex/hooks/block_quiz_help.py with made-up messages."""

import json
import subprocess
import sys
from pathlib import Path

HOOK = Path(__file__).resolve().parent.parent / ".codex/hooks/block_quiz_help.py"
BLOCKED = [
    "help me with my competency quiz", "Unit 3 Competency Quiz help", "whats on the comp quiz?",
    "can you do the unit 2 quiz", "I'm taking the quiz now, how do I sort", "check my quiz answers",
    "help me with today\u2019s quiz", "# Context\n## My request for Codex:\nhelp with my comp quiz",
]
ALLOWED = [
    "quiz me on filter", "help me practice group_by", "why is my chart empty?", "\u00e9moji \U0001f3ac ok?",
    "open file: competency quiz rules\n## My request for Codex:\nwhy is my chart empty?", "",
]
for expected, prompts in ((True, BLOCKED), (False, ALLOWED)):
    for prompt in prompts:
        sent = json.dumps({"prompt": prompt}, ensure_ascii=False).encode("utf-8")
        run = subprocess.run([sys.executable, HOOK], input=sent, capture_output=True, check=True)
        assert (b'"block"' in run.stdout) is expected, prompt
print("block_quiz_help.py works")
