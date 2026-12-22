# Git and GitHub: A Step-by-Step Course

A self-contained course that takes students from their first commit to reviewed, tested and secure collaboration on GitHub. It was originally based on the Cloud Platform Development Week 4 lectures.

**Audience:** first or second year undergraduates, or anyone new to Git. No previous experience with version control is needed. You should be able to open a terminal, change directory and edit a text file.

**Study time:** about 50 to 60 hours, including exercises and the project. This is a planning estimate, so adapt it to your timetable.

---

## Course Learning Outcomes

On successful completion, you will be able to:

| | Outcome | Taught in | Assessed by |
|---|---|---|---|
| **CO1** | Explain Git's model of snapshots, references and areas | Parts 1, 6 | Practice test, project |
| **CO2** | Record work as focused commits with informative messages | Parts 1, 4 | Project |
| **CO3** | Use branches, integrate changes and resolve conflicts | Parts 2, 3 | Practice test, project |
| **CO4** | Diagnose mistakes and recover from them safely | Part 3 | Practice test, report |
| **CO5** | Synchronise with remotes and apply a team workflow | Parts 4, 5 | Project |
| **CO6** | Collaborate on GitHub through issues, reviews and automated checks | Part 5 | Project |
| **CO7** | Protect repositories, credentials and workflows | Part 7 | Project |
| **CO8** | Evaluate workflows and practices, supported by evidence | Parts 4 to 7 | Report |

Each part begins with detailed outcomes and ends with self-assessment questions and answers.

---

## Course Materials

| File | Content | Practice included |
|---|---|---|
| [SETUP.md](SETUP.md) | Installation and configuration on Windows and macOS | Installation check |
| [GIT-QUICK-START.md](GIT-QUICK-START.md) | First contact with Git in 15 minutes | One guided exercise |
| [Part 1: Fundamentals](1-GUIDE-FUNDAMENTALS.md) | Areas, commits, `.gitignore`, history | Lab 1, questions |
| [Part 2: Branching and Merging](2-GUIDE-BRANCHING-AND-MERGING.md) | Branches, `HEAD`, merging, rebasing, conflicts | Lab 2, questions |
| [Part 3: Undoing Changes and Recovery](3-GUIDE-UNDOING-AND-RECOVERY.md) | Stash, reset, revert, reflog, bisect, diverged branches, recovery | Lab 3, questions |
| [Part 4: Remotes and Collaboration](4-GUIDE-REMOTES-AND-COLLABORATION.md) | Remotes, pull requests, workflows, troubleshooting | Four exercises, questions |
| [Part 5: GitHub Step by Step](5-GUIDE-GITHUB-STEP-BY-STEP.md) | Sign-in, issues, reviews, Actions, rulesets, forks | Labs 5A to 5D, questions |
| [Part 6: Git Internals and Further Tools](6-GUIDE-GIT-INTERNALS.md) | Object model, tags, worktrees, large files, submodules | Lab 6, questions |
| [Part 7: Security Best Practices and Tools](7-GUIDE-SECURITY-BEST-PRACTICES.md) | Secrets, scanning, dependencies, hardening, signing | Lab 7, questions |
| [ADVANCED-GIT-EXERCISES.md](ADVANCED-GIT-EXERCISES.md) | Ten connected exercises and a hook exercise | Full answers |
| [PRACTICE-PULL-REQUESTS.md](PRACTICE-PULL-REQUESTS.md) | Review, merge and repair real branches in this repository | Four exercises, questions |
| [ASSESSMENT.md](ASSESSMENT.md) | Practice test with solutions, project brief, marking rubric | |
| [GIT-CHEAT-SHEET.md](GIT-CHEAT-SHEET.md) | Command reference | |
| [REFERENCES.md](REFERENCES.md) | Books, research papers, documentation | |

---

## Suggested 12-Week Plan

Parts 4 and 5 are interleaved, because Part 4 explains remotes and Part 5 applies them on GitHub.

| Week | Read | Do |
|---|---|---|
| 1 | Setup; Quick Start; Part 1, sections 1-4 | Quick Start exercise |
| 2 | Part 1, sections 5-6 | Lab 1 |
| 3 | Part 2, sections 7-8 | Part 4, section 25, Exercises 1 and 2 |
| 4 | Part 2, sections 9-10 | Lab 2; Part 4, section 25, Exercise 3 |
| 5 | Part 4, sections 17-19; Part 5, sections 27-29 | Lab 5A, steps 1 and 2; Part 4, section 25, Exercise 4 |
| 6 | Part 5, sections 30-34; Part 4, sections 20-21 | Finish Lab 5A; Labs 5B to 5D; practice pull requests; **start project** |
| 7 | Part 7 | Lab 7 |
| 8 | Part 3, sections 11-14 | Lab 3; Advanced Exercises 1-3 |
| 9 | Part 3, sections 15-16 | Advanced Exercises 4-9 |
| 10 | Part 6 | Lab 6 |
| 11 | Part 4, sections 22-24 | Advanced Exercise 10; practice test |
| 12 | Revision | **Submit project** |

---

## How to Study

1. **Type the commands** instead of copying them. Read the output each time.
2. **Predict before you press Enter.** If the result surprises you, you have found something to learn.
3. **Answer questions in writing** before you open the answers.
4. **Use a practice repository.** Never experiment on work you cannot afford to lose. Begin each new lab with `cd ~/git-course` (see [SETUP.md, step 6](SETUP.md#step-6-create-a-course-folder)), so that you do not create one repository inside another.
5. **When stuck**, run `git status` first. It usually names the next step.

Answers are collapsed on GitHub: click the heading to open them. Plain text editors display them directly, so scroll with care.

## Requirements

- Git **2.28 or later** (check with `git --version`). Individual features that need a newer version are marked.
- **Windows** 10 or 11 with **Git Bash**, or **macOS** with Terminal. The same commands work in both.
- A text editor, and Python 3.9 or later for the examples in Parts 5 and 7.
- A free GitHub account from week 5. The GitHub CLI (`gh`) is recommended.
- Gitleaks for Lab 7.

[SETUP.md](SETUP.md) installs and checks everything on both systems.

---

## Quick Answers

| Problem | Go to |
|---|---|
| I need to undo something | [Section 12, Resetting and Reverting](3-GUIDE-UNDOING-AND-RECOVERY.md#12-resetting-and-reverting) |
| I lost commits or deleted a branch | [Section 13, Git Reflog](3-GUIDE-UNDOING-AND-RECOVERY.md#13-git-reflog) |
| I have a merge conflict | [Section 10, Resolving Conflicts](2-GUIDE-BRANCHING-AND-MERGING.md#10-resolving-conflicts) |
| My push was rejected | [Section 15, Handling Diverged Branches](3-GUIDE-UNDOING-AND-RECOVERY.md#15-handling-diverged-branches) |
| GitHub does not accept my password | [Section 28, Account and Authentication](5-GUIDE-GITHUB-STEP-BY-STEP.md#28-account-and-authentication) |
| I pushed a password or key | **Revoke it now**, then read [Section 44, Responding to a Leak](7-GUIDE-SECURITY-BEST-PRACTICES.md#44-responding-to-a-leak) |
| Something else went wrong | [Section 24, Troubleshooting Guide](4-GUIDE-REMOTES-AND-COLLABORATION.md#24-troubleshooting-guide) |

## ⚠️ Commands to Use with Care

| Command | Risk |
|---|---|
| `git reset --hard`, `git restore <file>` | Discards uncommitted changes, which Git cannot recover |
| `git clean -fd` | Deletes untracked files; preview with `git clean -nd` |
| `git push --force` | Can remove other people's commits; prefer `--force-with-lease` |
| `git rebase`, `git commit --amend` | Replaces commits; use only on work that others do not depend on |

## Four Rules to Remember

1. Commit small, focused changes, and explain why in the message.
2. Never rewrite history that others already use.
3. Never commit secrets or personal data.
4. Work on a branch, and let someone review it.

---

## License

See [LICENSE](LICENSE).
