"""Check scripts/save_ai_log.py on a made-up Codex chat."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAT = "00000000-0000-0000-0000-0000testchat"


def item(kind, **fields):
    return {"payload": {"type": "item_completed", "completed_at_ms": 1767000000000, "item": {"type": kind, **fields}}}


def run(home, *args):
    env = {**os.environ, "CODEX_HOME": home, "CODEX_THREAD_ID": CHAT}
    return subprocess.run([sys.executable, ROOT / "scripts/save_ai_log.py", *args], env=env).returncode


logs = ROOT / "ai-logs" / "unit1_task1"
assert not logs.exists(), "run this in a copy with no unit1_task1 log"
with tempfile.TemporaryDirectory() as home:
    assert run(home, "unit1_task1") == 1  # no such chat
    folder = Path(home) / "sessions" / "2026"
    folder.mkdir(parents=True)
    events = [
        {"payload": {"type": "message", "role": "user", "content": "hidden setup text"}},
        item("UserMessage", content=[{"type": "text", "text": "Why is my chart empty? 🎬"}]),
        item("CommandExecution", command=["secret"]),
        item("FileChange", changes={"projects/unit1/a.qmd": {}}),
        item("AgentMessage", content=[{"type": "Text", "text": "What does your filter keep?"}]),
    ]
    lines = [json.dumps(e, ensure_ascii=False) for e in events] + ['{"half": ']
    (folder / f"rollout-{CHAT}.jsonl").write_text("\n".join(lines), encoding="utf-8")
    try:
        assert run(home, "../oops") == 2
        assert run(home, "unit1_task1") == 0
        assert run(home, "unit1_task1") == 0  # again: updates the same log
        (log,) = logs.iterdir()
        text = log.read_text(encoding="utf-8")
        for expected in ("Why is my chart empty? 🎬", "What does your filter keep?", "a.qmd"):
            assert expected in text, expected
        assert "hidden" not in text and "secret" not in text
    finally:
        shutil.rmtree(logs, ignore_errors=True)
print("save_ai_log.py works")
