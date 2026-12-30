"""Check scripts/save_ai_log.py on a made-up Codex chat, in a throwaway repo."""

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


def event(kind, record="event_msg", **fields):
    return {"timestamp": "2026-12-30T15:46:22.318Z", "type": record, "payload": {"type": kind, **fields}}


def git(*args, cwd):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, encoding="utf-8").stdout.strip()


with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    home, hub, repo = (Path(tmp) / name for name in ("home", "hub.git", "repo"))
    git("init", "--bare", "-b", "main", str(hub), cwd=tmp)
    git("clone", str(hub), str(repo), cwd=tmp)
    git("config", "user.name", "Student", cwd=repo)
    git("config", "user.email", "student@example.com", cwd=repo)
    (repo / "scripts").mkdir()
    shutil.copy(ROOT / "scripts/save_ai_log.py", repo / "scripts")
    git("add", ".", cwd=repo)
    git("commit", "-m", "start", cwd=repo)
    git("push", "-u", "origin", "HEAD:main", cwd=repo)

    def run(*args):
        env = {**os.environ, "CODEX_HOME": str(home), "CODEX_THREAD_ID": CHAT}
        return subprocess.run([sys.executable, repo / "scripts/save_ai_log.py", *args], env=env).returncode

    assert run("unit1_task1") == 1  # no such chat
    folder = home / "sessions" / "2026"
    folder.mkdir(parents=True)
    events = [
        {"payload": {"type": "message", "role": "user", "content": "hidden setup text"}},
        item("UserMessage", content=[{"type": "text", "text": "Why is my chart empty? 🎬"}]),
        item("CommandExecution", command=["secret"]),
        item("FileChange", changes={"projects/unit1/a.qmd": {}}),
        item("AgentMessage", content=[{"type": "Text", "text": "What does your filter keep?"}]),
    ]
    chat = folder / f"rollout-{CHAT}.jsonl"
    lines = [json.dumps(e, ensure_ascii=False) for e in events]
    chat.write_text("\n".join(lines + ['{"half": ']), encoding="utf-8")

    (repo / "draft.qmd").write_text("unfinished", encoding="utf-8")
    git("add", "draft.qmd", cwd=repo)  # staged, but must not go with the log
    assert run("../oops") == 2
    assert run("unit1_task1") == 0
    assert run("unit1_task1") == 0  # again, nothing new: no second commit
    (log,) = (repo / "ai-logs" / "unit1_task1").iterdir()
    text = log.read_text(encoding="utf-8")
    for expected in ("Why is my chart empty? 🎬", "What does your filter keep?", "a.qmd"):
        assert expected in text, expected
    assert "hidden" not in text and "secret" not in text
    name = log.relative_to(repo).as_posix()
    assert git("log", "--format=%s", "main", cwd=hub).splitlines() == ["AI log: unit1_task1", "start"]
    assert git("show", "--name-only", "--format=", "main", cwd=hub) == name

    # the other format, which Codex in VS Code uses
    old = [
        event("message", "response_item", role="user", content="hidden setup text"),
        event("user_message", message="Is it the year column?\n", images=[], local_images=["a.png"]),
        event("custom_tool_call", "response_item", input='tools.exec_command({cmd:"secret"})'),
        event("custom_tool_call", "response_item", input='apply_patch("*** Begin Patch\\n*** Update File: projects/unit1/b.qmd\\n@@")'),
        event("agent_message", message="Show me your filter 🎬"),
    ]
    chat.write_text("\n".join(json.dumps(e, ensure_ascii=False) for e in old), encoding="utf-8")
    assert run("unit2_task1") == 0
    (old_log,) = (repo / "ai-logs" / "unit2_task1").iterdir()
    text = old_log.read_text(encoding="utf-8")
    for expected in ("Is it the year column?\n[image]", "Show me your filter 🎬", "\n\nb.qmd\n"):
        assert expected in text, expected
    assert "hidden" not in text and "secret" not in text

    # one chat with both formats: keep every message once
    both = [*events, event("agent_message", message="What does your filter keep?"), old[1]]
    chat.write_text("\n".join(json.dumps(e, ensure_ascii=False) for e in both), encoding="utf-8")
    assert run("unit3_task1") == 0
    (both_log,) = (repo / "ai-logs" / "unit3_task1").iterdir()
    text = both_log.read_text(encoding="utf-8")
    assert "Why is my chart empty? 🎬" in text and "Is it the year column?" in text
    assert text.count("What does your filter keep?") == 1

    # Git is busy (GitHub Desktop, VS Code): never claim the log is on GitHub
    lock = repo / ".git" / "index.lock"
    lock.touch()
    assert run("unit4_task1") == 3
    lock.unlink()
    assert run("unit4_task1") == 0  # trying again works

    # GitHub can't be reached: say so, and keep the log committed here
    git("remote", "set-url", "origin", str(Path(tmp) / "gone.git"), cwd=repo)
    more = item("UserMessage", content=[{"type": "text", "text": "one more question"}])
    chat.write_text("\n".join([*lines, json.dumps(more)]), encoding="utf-8")
    assert run("unit1_task1") == 3
    assert "one more question" in git("show", f"HEAD:{name}", cwd=repo)
print("save_ai_log.py works")
