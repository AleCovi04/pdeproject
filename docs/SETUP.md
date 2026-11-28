# Setup (Windows + VS Code + Claude Code)

## 1. Install uv (Python and dependency manager)
In PowerShell:
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
Close and reopen the terminal, then check with `uv --version`.

## 2. Create the environment
```powershell
cd "$HOME\Desktop\PDI Project"
uv sync                          # installs Python 3.12 + dependencies into .venv
uv run pytest -m "not slow"      # should report: all "xfailed" (expected: they're yours to implement!)
uv run pre-commit install        # formats/checks the code on every commit
```

In VS Code: `Ctrl+Shift+P` → **Python: Select Interpreter** → choose `.venv`.

## 3. Git & GitHub
Follow `docs/GIT_GUIDE.md` §2–3 (first commit + push + green CI).

## 4. Claude Code
Open the folder in VS Code, open Claude Code and:
1. Check that the output style is **quant-tutor** (`/` → *Output style*).
2. Type `/start-session` to begin.
3. Try `/agents` to see the project's subagents.

## How your Claude setup works

| File | Role |
|---|---|
| `CLAUDE.md` | Project memory: goals, conventions, teaching rules. Read at every session. |
| `.claude/output-styles/quant-tutor.md` | Changes Claude's behaviour: leaves `TODO(human)` on the key parts. |
| `.claude/agents/*.md` | Subagents with their own role and separate context (math reviewer, tests, examiner, git mentor). |
| `.claude/skills/*/SKILL.md` | Repeatable procedures, invoked with `/name` (or used by Claude automatically). |
| `.claude/settings.json` | Permissions (git write commands forbidden for Claude) and hooks (auto-formatting after every edit). |

These files are **yours**: change them as you learn what works. That's part of learning too.
