"""Save this Codex chat as the AI log for one task, and push it to GitHub.

The report-ai-use skill runs this from inside the student's Codex chat:

    uv run python scripts/save_ai_log.py unit1_task1

It copies what the student typed, what Codex answered and which files Codex
edited to ai-logs/<task>/, commits only that log, and pushes. Running it again in
the same chat updates that log. .codex/rules/ai-log.rules lets Codex run it
without asking the student.
"""

import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read_chat(chat_id: str) -> list[tuple[datetime, str, str]]:
    """(time, who, text) for each message and file edit, in order.

    Codex stores a chat in one of two formats: "items" (the terminal) or
    "events" (seen in VS Code on 2026-12-30). If one chat has both, keep both.
    """
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    items, events, has_events = [], [], False
    for file in sorted((home / "sessions").rglob(f"*{chat_id}*.jsonl")):
        for line in file.read_text(encoding="utf-8").splitlines():
            try:
                record = json.loads(line)
            except json.JSONDecodeError:  # the line Codex is still writing
                continue
            event = record.get("payload") or {}
            kind = event.get("type")
            if kind == "item_completed":
                item = event["item"]
                when = datetime.fromtimestamp(event["completed_at_ms"] / 1000)
                if item["type"] in ("UserMessage", "AgentMessage"):
                    who = "Student" if item["type"] == "UserMessage" else "Codex"
                    parts = [p.get("text") or f"[{p.get('type')}]" for p in item["content"]]
                    items.append((when, who, "\n".join(parts).strip()))
                elif item["type"] == "FileChange":
                    names = ", ".join(Path(p).name for p in item.get("changes") or {})
                    items.append((when, "Codex edited files", names or "(names not recorded)"))
            elif kind in ("user_message", "agent_message"):
                has_events = True
                who = "Student" if kind == "user_message" else "Codex"
                pictures = (event.get("images") or []) + (event.get("local_images") or [])
                parts = [(event.get("message") or "").strip(), *["[image]"] * len(pictures)]
                events.append((local_time(record), who, "\n".join(parts).strip()))
            elif kind == "custom_tool_call":
                names = edited_files(event.get("input") or "")
                if names:
                    events.append((local_time(record), "Codex edited files", names))
    if not has_events:
        return items
    seen = {entry[1:] for entry in items}
    return sorted(items + [e for e in events if e[1:] not in seen], key=lambda e: e[0])


def local_time(record: dict) -> datetime:
    return datetime.fromisoformat(record["timestamp"]).astimezone().replace(tzinfo=None)


def edited_files(command: str) -> str:
    """The files named in an edit command, which may be quoted inside a script."""
    paths = re.findall(r"^\*\*\* (?:Add|Update|Delete) File: (.+)", command.replace("\\n", "\n"), re.MULTILINE)
    return ", ".join(re.split(r"[\\/]", path.strip())[-1] for path in paths)


def git(*args: str) -> bool:
    """Run git in the repo. False if it fails, is missing, or waits on a sign-in."""
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    try:
        return subprocess.run(["git", *args], cwd=ROOT, env=env, timeout=90).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def main() -> int:
    task = sys.argv[1] if len(sys.argv) == 2 else ""
    if not re.fullmatch(r"unit[1-5]_task[1-4]", task):
        print("Name the task, for example: save_ai_log.py unit1_task1", file=sys.stderr)
        return 2
    chat_id = os.environ.get("CODEX_THREAD_ID", "")
    entries = read_chat(chat_id) if chat_id else []
    if not entries:
        print("Couldn't find this chat. Run this from inside the Codex chat.", file=sys.stderr)
        return 1

    log = ROOT / "ai-logs" / task / f"{entries[0][0]:%Y-%m-%d}_{chat_id[-8:]}.md"
    log.parent.mkdir(parents=True, exist_ok=True)
    text = [f"# AI log: {task}", "Copied from Codex by scripts/save_ai_log.py."]
    text += [f"## {who} ({when:%Y-%m-%d %H:%M})\n\n{body}" for when, who, body in entries]
    log.write_text("\n\n".join(text) + "\n", encoding="utf-8")
    name = log.relative_to(ROOT).as_posix()
    print(f"Saved {name}", flush=True)

    committed = git("add", "--", name) and (
        git("diff", "--quiet", "HEAD", "--", name)  # nothing new since the last save
        or git("commit", "--quiet", "-m", f"AI log: {task}", "--", name)
    )
    if not committed:
        print("The log is saved on this computer, but it isn't committed or on GitHub.", file=sys.stderr)
        return 3
    if not git("push", "--quiet"):
        print("The log is saved and committed on this computer, but it isn't on GitHub.", file=sys.stderr)
        return 3
    print("The log is on GitHub.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
