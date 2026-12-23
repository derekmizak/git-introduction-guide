# Assessment

This file contains a practice test with solutions (formative), and a project brief with a marking rubric (summative). The weights and dates are proposals. Your lecturer's published module information takes precedence.

---

# Part A: Practice Test (45 min, formative)

Work alone, with only `git help`. Use Git Bash on Windows or Terminal on macOS. Every task can be completed offline. The solutions are at the end of this part.

## Setup

Run this in an empty directory. It builds a small repository that contains several problems.

```bash
git init -b main practice-test
cd practice-test
printf 'timeout=30\nretries=3\n' > settings.txt
git add settings.txt
git commit -m "Add settings"
git tag -a v1.0.0 -m "Release 1.0.0"

echo "def area(w, h): return w * h" > shapes.py
git add shapes.py
git commit -m "Add area function"

echo "def area(w, h): return w + h" > shapes.py
git commit -am "Tidy up shapes"

echo "Usage notes" > NOTES.md
git add NOTES.md
git commit -m "Add notes"

git switch -c feature/timeouts v1.0.0
printf 'timeout=60\nretries=3\n' > settings.txt
git commit -am "Increase timeout to 60"

git switch main
printf 'timeout=45\nretries=3\n' > settings.txt
git commit -am "Increase timeout to 45"
echo "draft" > draft.txt
```

## Tasks

| Task | Marks |
|---|---|
| **1.** List the commits on `main` that are not in `v1.0.0`. Give the command and the number of commits. | 2 |
| **2.** `draft.txt` must never be committed. Make Git ignore it, and commit that rule. | 2 |
| **3.** `area(2, 3)` should return 6 but returns 5. Identify the commit that introduced the fault, with evidence. | 3 |
| **4.** `main` has been shared with your team. Undo the faulty commit appropriately, and justify your choice of command. | 4 |
| **5.** Merge `feature/timeouts` into `main`. The agreed timeout is 60. | 4 |
| **6.** Delete `feature/timeouts`, then restore it as if the deletion had been a mistake. | 3 |
| **7.** Mark the result as a release. Choose the version number and justify it. | 2 |
| **Total** | **20** |

<details>
<summary>Solutions and marking guide</summary>

**Task 1.** `git log --oneline v1.0.0..main` lists 4 commits. (1 mark command, 1 mark number.)

**Task 2.**

```bash
echo "draft.txt" > .gitignore
git add .gitignore
git commit -m "Ignore draft file"
git status --short
```

The last command prints nothing. (1 mark rule, 1 mark committed.)

**Task 3.**

```bash
git log -p --oneline -- shapes.py
```

The commit "Tidy up shapes" changed `w * h` to `w + h`. `git bisect` or `git blame shapes.py` are equally valid. (2 marks commit, 1 mark evidence.) Note that the message hides a change in behaviour, which shows why accurate messages matter.

**Task 4.**

```bash
bad=$(git log --format=%h --grep="Tidy up shapes" -1)
git revert --no-edit "$bad"
cat shapes.py
```

`git revert` adds a new commit, so colleagues can pull normally. `git reset` or a rebase would replace shared commits and make their copies diverge. (2 marks result, 2 marks justification.)

**Task 5.**

```bash
git merge feature/timeouts
# CONFLICT in settings.txt
printf 'timeout=60\nretries=3\n' > settings.txt
git add settings.txt
git commit -m "Merge feature/timeouts, use agreed timeout of 60"
```

(1 mark merge, 2 marks correct file without markers, 1 mark completed merge commit.)

**Task 6.**

```bash
git branch -d feature/timeouts
# Deleted branch feature/timeouts (was <id>).
git branch feature/timeouts "$(git log --format=%h --grep='Increase timeout to 60' -1)"
git branch --list
```

Using the ID printed on deletion, or `git reflog`, is equally valid. (1 mark deletion, 2 marks recovery to the correct commit.)

**Task 7.**

```bash
git tag -a v1.1.0 -m "Release 1.1.0"
```

A function was added in a compatible way, so the MINOR number increases. Accept another version if it is justified with semantic versioning. (1 mark annotated tag, 1 mark justification.)

</details>

---

# Part B: Project (summative, individual with peer review)

## Brief

Build a small command-line tool or static website of your choice, and develop it on GitHub as a professional would. **Your process is assessed, not the size of the program.** About 100 to 200 lines of code are enough. Plan roughly 15 hours over four weeks.

## Requirements

1. **Repository:** public or shared with your lecturer, with a README (purpose, installation, usage), a license and a suitable `.gitignore`.
2. **Planning:** at least five issues with acceptance criteria.
3. **Development:** at least four pull requests, each linked to an issue, spread over at least three weeks.
4. **Review:** a partner reviews at least two of your pull requests. You review at least two of theirs, with specific comments.
5. **Conflict:** at least one merge conflict, resolved in a pull request and explained there.
6. **Automation:** a GitHub Actions workflow with at least three meaningful tests, required by a ruleset on `main`.
7. **Security:** two-factor authentication on your account, no secrets in the history (attach the redacted output of `gitleaks git . --redact`), dependency alerts enabled, minimal workflow permissions, and a `SECURITY.md`.
8. **Release:** an annotated tag and a GitHub release with notes.
9. **Report:** 1,000 words (plus or minus 10%), as described below.

## Report

Support each answer with links to your own commits, issues or pull requests, and cite at least three sources, one of them peer-reviewed.

1. Which branching workflow and merge method did you choose, and which alternative did you reject? Why?
2. Describe one mistake you made with Git, how you diagnosed it, and how you corrected it.
3. Explain your merge conflict in terms of the common ancestor and the two branch tips.
4. Evaluate one review comment that improved your code, and one check that CI could not have performed.

## Submission

Submit the repository URL, the ID of the commit to be marked (`git rev-parse v1.0.0^{commit}`, adjusted to your tag), and the report as a PDF.

## Marking Rubric

| Criterion | Weight | 70-100% | 60-69% | 40-59% | Below 40% |
|---|---|---|---|---|---|
| **Commit history** (CO1, CO2) | 20% | Each commit is one logical change; messages consistently explain why | Mostly focused commits; clear messages | Some large or mixed commits; messages describe what but rarely why | Few or bulk commits; uninformative messages |
| **Branching and integration** (CO3, CO5) | 20% | Consistent, justified workflow; conflict resolved correctly and explained precisely | Consistent workflow; conflict resolved with adequate explanation | Workflow used irregularly; superficial explanation | Work done directly on `main`; no conflict shown |
| **Collaboration** (CO5, CO6) | 20% | Testable issues; reviews identify substantive points and are acted upon | Clear issues; useful reviews | Brief issues; reviews mostly approve without comment | Few or no issues or reviews |
| **Automation and security** (CO6, CO7) | 15% | Tests cover normal, boundary and error cases; rules verified; clean scan interpreted critically; least privilege applied | Working checks and rules; reasonable tests; security requirements met | Workflow runs, but tests are trivial or not required; security partly addressed | Missing or failing; security ignored |
| **Report** (CO4, CO8) | 25% | Critical evaluation, supported by evidence and well-chosen sources; accurate use of the Git model | Sound explanation with evidence and sources | Mainly descriptive; limited evidence | Inaccurate or unsupported |

CO1 to CO8 are the course outcomes listed in the [README](README.md#course-learning-outcomes).

A secret committed to the repository limits **Automation and security** to 40%, unless the report documents correct handling: revocation first, then a reasoned decision about history.

## Academic Integrity

- The commits must show your own work as it developed. Do not fabricate history or alter dates.
- Cite code that you did not write, in the README or in a comment, and respect its license.
- If you use AI tools, follow your institution's policy, and state in the report which tools you used and for what. You must be able to explain every commit.
- Rewriting your **own unpublished** commits to improve clarity is good practice and not misconduct.

Your lecturer may ask you to explain or repeat parts of your work in a short interview.

---

# Notes for Lecturers

**Checking a submission:**

```bash
git clone <url> submission
cd submission
git shortlog -sne --all              # Commits per author
git log --graph --oneline --all      # Shape of the history
git log --merges --oneline           # Merge commits
git tag -n                           # Tags with messages
gitleaks git . --redact              # Secrets anywhere in the history
git log --format='%h %ad %s' --date=short --reverse
```

- The commit count is a poor measure of contribution. Look at content, reviews and discussion.
- Squash merging removes individual commits from `main`. Look at the pull requests before judging the commit history.
- Dates and author names in Git can be set freely. Do not use them as sole evidence of misconduct.
- The practice test solutions are public to students. Change the setup script before using it for a graded test.
