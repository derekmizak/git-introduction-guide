# Testing the Course on Windows and macOS

For the course maintainer. Students do not need this page.

## 1. Automatic Checks

Run in **Git Bash** (Windows) or **Terminal** (macOS), after completing [SETUP.md](../SETUP.md):

```bash
git clone https://github.com/derekmizak/git-introduction-guide.git
cd git-introduction-guide
python3 tools/check_course.py
```

The script runs the labs, exercises and answers as they are written, in temporary folders. A check passes only if the expected commands fail, no others do, and the expected output appears. `SKIP` means that a tool or branch is missing, so that part was **not** tested.

## 2. Manual Checks on a Clean Windows Computer

The script cannot test these. Follow the text literally and note every difference.

| Check | Expected result |
|---|---|
| SETUP.md, step 2: each `winget` command in PowerShell | Installs without an error |
| SETUP.md, step 3: open a new Git Bash window, run `python3 --version` | Prints a version, not a Microsoft Store message |
| SETUP.md, step 5 | Every command prints a result |
| Open Git Bash from the Start menu and from a folder | Works as described |
| Visual Studio Code terminal | Uses Git Bash after the profile is changed |
| `git commit` without `-m` | Opens the configured editor |
| Quick Start | All steps work as written |
| Part 5, section 28, Method A: `gh auth login` in Git Bash | Arrow keys work, or the PowerShell note applies |
| Part 5, section 28, Method B: SSH key **with a passphrase**, and agent | `ssh -T git@github.com` greets the user |
| Part 5, section 28, Method C: push with a token | The Credential Manager window matches the description |
| Part 7, section 45: virtual environment, `pip-audit`, `bandit` | Activation path is correct; both tools run |
| Part 7, section 47: signing with an SSH key | `git log --show-signature -1` reports a good signature |

## 3. Manual Checks on GitHub

Use a **test account**, not your own: Labs 5A to 5D, and the fork section of [PRACTICE-PULL-REQUESTS.md](../PRACTICE-PULL-REQUESTS.md).

## Maintaining the Practice Branches

- The four `practice/*` branches are part of the course. Do not merge or delete them.
- Merge course changes with a **merge commit**. Squashing or rebasing the commits that contain `practice/study-planner` would change the common ancestor, and the exercises would no longer work.
- Do not change `WEEKLY_GOAL` or `hours_left` in `practice/study-planner/planner.py` on `main`. Exercises 2 and 4 depend on them.
