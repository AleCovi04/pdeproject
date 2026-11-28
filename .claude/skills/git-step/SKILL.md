---
name: git-step
description: Guide the human through the next Git/GitHub step (commit, branch, push, pull request, merge) explaining each command - the human types the commands. Use when the human says "let's commit", "push it", "open a PR", or after a feature is complete.
---

# Git step (guided)

Delegate to the `git-mentor` agent with the current goal, or follow the same rules directly:

1. Inspect state read-only: `git status`, `git branch --show-current`, `git diff --stat`, `git log --oneline -5`.
2. Decide the natural next step from this standard flow:

   ```text
   main ──► git switch -c feat/<name>  ──► edit + test ──► git add <files> ──► git commit -m "feat: ..."
        ◄── merge PR on GitHub ◄── CI green ◄── open PR ◄── git push -u origin feat/<name>
   then: git switch main && git pull  (and delete the old branch)
   ```

3. Give the human **only the next 1–3 commands**, each with a one-line "what it does / why".
4. Wait. Then verify with `git status` / `git log --oneline -3` and explain the new state.
5. On GitHub steps (PR, Actions, merge), describe exactly where to click.
6. Close with "🧠 Concept:" and one sentence.

Never run git write commands yourself (they are denied in `.claude/settings.json` on purpose).
