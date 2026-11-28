# Git & GitHub Guide for this project

> Quick reference. In practice: ask Claude for `/git-step` and it walks you through step by step.
> **Project rule:** you always type the git commands yourself.

## 1. The mental model (the most important part)

```text
 Working tree  ──git add──►  Staging area  ──git commit──►  Local repository  ──git push──►  GitHub (remote)
 (your files)                ("ready for                    (commit                          (online copy)
                              the snapshot")                  history)
```

- **commit** = a "snapshot" of the project with a message. Small and frequent.
- **branch** = a parallel line of work. `main` must always work.
- **Pull Request (PR)** = a proposal on GitHub to merge a branch into `main`. CI runs the tests there.

## 2. One-time setup (Windows)

```powershell
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"   # the same one as on GitHub
git config --global init.defaultBranch main
git config --global core.autocrlf true                    # handles Windows line endings
```

## 3. First commit and publishing to GitHub

```powershell
cd "$HOME\Desktop\PDI Project"
git init                     # creates the repository (hidden .git folder)
git status                   # what does git see? (you'll use this constantly)
git add .                    # ONLY this time: add everything
git commit -m "chore: initial project scaffold"
```

Then on github.com → **New repository** → name `pde-project`, **without** README/license (you already have them) → Create.
GitHub shows you the commands; they'll look like:

```powershell
git remote add origin https://github.com/<your-username>/pde-project.git
git push -u origin main
```

Go to GitHub → **Actions** tab: you should see CI start and turn green ✅.

## 4. The cycle for every feature

```powershell
git switch main
git pull                                  # get up to date
git switch -c feat/black-scholes          # new branch
# ... work, tests green ...
git status
git diff                                  # review your changes
git add src/pdeproject/analytic/black_scholes.py tests/test_black_scholes.py
git commit -m "feat: Black-Scholes closed-form call and put"
git push -u origin feat/black-scholes
```

On GitHub: **Compare & pull request** → describe what you did → wait for green CI → **Merge** → **Delete branch**.
Then locally:

```powershell
git switch main
git pull
git branch -d feat/black-scholes
```

## 5. Commit messages (Conventional Commits)

| Prefix | When |
|---|---|
| `feat:` | new feature |
| `fix:` | bug fix |
| `test:` | tests only |
| `docs:` | documentation, journal, derivations |
| `refactor:` | restructuring without changing behaviour |
| `chore:` | setup, dependencies, configuration |

## 6. "Help, I made a mistake"

| Situation | Command |
|---|---|
| I staged a file by mistake | `git restore --staged <file>` |
| I want to discard uncommitted changes to a file | `git restore <file>` ⚠️ irreversible |
| Wrong message on the last commit (not pushed yet) | `git commit --amend -m "new message"` |
| Undo a commit that's already pushed | `git revert <hash>` (creates an inverse commit) |
| I don't know what state I'm in | `git status` and `git log --oneline --graph -10` |

## 7. In VS Code
The **Source Control** panel (Ctrl+Shift+G) does the same things with buttons.
Tip: use the terminal for the first few weeks, then feel free to use the panel. You'll know what it does under the hood.
