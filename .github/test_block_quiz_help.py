"""Check .codex/hooks/block_quiz_help.py with made-up messages."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOK = ROOT / ".codex/hooks/block_quiz_help.py"
BLOCKED = [
    "help me with my competency quiz", "Unit 3 Competency Quiz help", "whats on the comp quiz?",
    "can you do the unit 2 quiz", "I'm taking the quiz now, how do I sort", "check my quiz answers",
    "help me with today\u2019s quiz", "help me study for my competency quiz", "help me study for a quiz",
    "I have a quiz tomorrow, help me study", "help me prepare for quiz 3", "my unit three quiz",
    "the upcoming quiz", "my ds250 quiz", "comp. quiz", "help with quiz question 2", "# Context\n## My request for Codex:\nhelp with my comp quiz",
]
ALLOWED = [
    "quiz me on filter", "ask me quiz questions about filter", "give me quiz questions on joins to practice",
    "how do I sort the quiz column", "setup", "help me practice group_by", "why is my chart empty?", "\u00e9moji \U0001f3ac ok?",
    "open file: competency quiz rules\n## My request for Codex:\nwhy is my chart empty?", "",
]
for expected, prompts in ((True, BLOCKED), (False, ALLOWED)):
    for prompt in prompts:
        sent = json.dumps({"prompt": prompt}, ensure_ascii=False).encode("utf-8")
        run = subprocess.run([sys.executable, HOOK], input=sent, capture_output=True, check=True)
        assert (b'"block"' in run.stdout) is expected, prompt

# Run the exact command Codex runs. When it can't work, it must exit 0: Codex
# reads exit code 2 as "block this message", and uv and Python both use 2.
hook = json.loads((ROOT / ".codex/hooks.json").read_text())["hooks"]["UserPromptSubmit"][0]["hooks"][0]
command = hook["commandWindows" if os.name == "nt" else "command"]
# On Windows, Codex may use Command Prompt or either PowerShell, so try each.
shells = [None]
if os.name == "nt":
    assert shutil.which("powershell")
    shells += [[name, "-NoProfile", "-Command"] for name in ("powershell", "pwsh") if shutil.which(name)]


def run_hook(shell: list[str] | None, prompt: str, folder: Path = ROOT, **env: str) -> str:
    run = subprocess.run(
        [*shell, command] if shell else command, shell=not shell, cwd=folder, env={**os.environ, **env},
        input=json.dumps({"prompt": prompt}), capture_output=True, text=True,
    )
    assert run.returncode == 0, (shell, folder, env, run.returncode, run.stderr)
    return run.stdout


for shell in shells:
    assert '"block"' in run_hook(shell, "help me study for my competency quiz"), shell
    run_hook(shell, "setup", ROOT / "projects/unit1")
    assert run_hook(shell, "setup", UV_PYTHON="3.1") == ""  # a Python uv can't find
    assert run_hook(shell, "setup", UV_PROJECT_ENVIRONMENT="no-such-folder/x", UV_OFFLINE="1") == ""
    print("the hook command works in", shell[0] if shell else "the default shell")
print("block_quiz_help.py works")
