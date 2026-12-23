# Practice with Real Branches and Pull Requests

The labs in this course build their own small repositories. Here you work with branches that somebody else has written, in **this** repository. That is closer to daily work: you did not make the changes, so you must first understand them.

**Before you start:** complete Parts 1, 2 and 5. **Time:** about 90 minutes.

| Exercise | Branch | Skill |
|---|---|---|
| 1 | `practice/1-review` | Find a fault in a change that passes its tests |
| 2 | `practice/2-conflict` | Resolve a conflict by asking what each side intended |
| 3 | `practice/3-squash` | Turn five untidy commits into one |
| 4 | `practice/4-clean-but-broken` | Discover that a merge without conflicts can still be wrong |

The branches belong to the open [pull requests](https://github.com/derekmizak/git-introduction-guide/pulls) marked **[Practice]**. Read the description and the **Files changed** tab of each. They stay open on purpose and are never merged.

**Please do not comment on these pull requests.** Everyone in the course uses them. Write your review in your own notes, or work in a fork as described at the end.

## Setup

Clone the repository once. You need no permission to push, because everything happens in your copy.

```bash
git clone https://github.com/derekmizak/git-introduction-guide.git
cd git-introduction-guide
git branch -r --list 'origin/practice/*'     # Lists four branches
```

The project is in `practice/study-planner`. Check that its tests pass before you change anything:

```bash
(cd practice/study-planner && python3 -m unittest)
```

The parentheses run the commands in a subshell, so you stay in the main folder.

Every exercise begins with a new branch from `main`. If you make a mistake, you can delete the branch and start again.

---

### Exercise 1: Review a Change

```bash
git switch -c try-1 main
git log --oneline main..origin/practice/1-review
git diff main...origin/practice/1-review
```

1. What does the change add, and does its test pass?
2. Find an input for which the new function fails.
3. Write a review comment that would help the author.

### Exercise 2: Resolve a Conflict

```bash
git switch -c try-2 main
```

Merge `origin/practice/2-conflict`. Use the commit messages of **both** sides to decide on the correct value. The tests must pass afterwards.

### Exercise 3: Squash

```bash
git switch -c try-3 main
git log --oneline main..origin/practice/3-squash
```

Bring the change into `try-3` as **one** commit with a good message.

### Exercise 4: Clean but Broken

```bash
git switch -c try-4 main
```

Merge `origin/practice/4-clean-but-broken` and run the tests. Explain what went wrong, although Git reported no conflict, and repair it.

---

<details>
<summary>Solutions</summary>

**Exercise 1**

```bash
git merge --no-edit origin/practice/1-review
(cd practice/study-planner && python3 -m unittest)                                     # OK
(cd practice/study-planner && python3 -c "import planner; planner.average_hours([])")  # Fails
```

The change adds `average_hours`, and its test passes. An empty list causes a `ZeroDivisionError`. A helpful comment names the input, the result and a question: "`average_hours([])` raises `ZeroDivisionError`. A student who has not studied yet would have an empty list. Should it return 0, as `total_hours` does? Please add a test for the decision."

**Exercise 2**

```bash
git merge origin/practice/2-conflict      # CONFLICT in planner.py
git log --format='%h %s%n%b' main...origin/practice/2-conflict -- practice/study-planner/planner.py
sed -i.bak -e '/^<<<<<<< /d' -e '/^=======$/,/^>>>>>>> /d' practice/study-planner/planner.py
rm practice/study-planner/planner.py.bak
grep WEEKLY_GOAL practice/study-planner/planner.py
(cd practice/study-planner && python3 -m unittest)
git add practice/study-planner/planner.py
git commit -m "Merge practice/2-conflict, keep the agreed goal of 15"
```

The branch raised the goal to 12 as a first suggestion. `main` later set it to 15 and states that this was agreed with the lecturers. The value from `main` is therefore correct. The `sed` command keeps the upper side of the conflict. Editing the file by hand is equally good, and usually clearer.

Choosing 12 also passes the tests. Only the commit messages show which value is right, which is why they matter.

**Exercise 3**

```bash
git merge --squash origin/practice/3-squash
git commit -m "Add longest_session to the study planner"
git log --oneline main..try-3             # One commit
(cd practice/study-planner && python3 -m unittest)
```

**Exercise 4**

```bash
git merge --no-edit origin/practice/4-clean-but-broken    # No conflict
(cd practice/study-planner && python3 -m unittest)        # Fails: ImportError
git log --oneline -S remaining_hours -- practice/study-planner
sed -i.bak 's/remaining_hours/hours_left/g' practice/study-planner/report.py
rm practice/study-planner/report.py.bak
(cd practice/study-planner && python3 -m unittest)        # OK
git commit -am "Use the new name hours_left in the report"
```

After the branch was created, `main` renamed `remaining_hours` to `hours_left`. The branch added a new file that uses the old name. The changes are in different files, so Git had nothing to complain about. This is called a **semantic conflict**. Only running the program or its tests reveals it.

</details>

---

## Optional: Do It on GitHub

To practise with real pull requests, reviews and merges, use your own fork:

1. Click **Fork**, and **clear** the option to copy only the `main` branch. Otherwise the practice branches are missing.
2. In your fork, open a pull request from `practice/2-conflict` to `main`. Check that the **base repository is your fork**. GitHub suggests the original repository by default.
3. Review it, resolve the conflict and merge it.

---

## Self-Assessment

1. Why does `git diff main...origin/practice/1-review` use three dots?
2. You ran `git fetch`, but `git branch` does not list the practice branches. Where are they?
3. In Exercise 2 both values pass the tests. What does this tell you about tests, and about commit messages?
4. How could a team find the problem in Exercise 4 before it reaches `main`?
5. After Exercise 3, `git branch --no-merged try-3 -r` still lists `origin/practice/3-squash`. Why?

<details>
<summary>Show answers</summary>

1. It compares the branch with the common ancestor, so you see only what the branch changed. With two dots, newer changes on `main` would appear as if the branch had reversed them.
2. They are remote-tracking branches. `git branch -r` lists them. `git switch practice/1-review` would create a local branch.
3. Tests check what somebody thought of testing. They cannot know which goal was agreed. The reason for a decision belongs in the commit message.
4. By requiring checks to run on the up-to-date combination of branch and `main`, for example with the ruleset option that branches must be up to date before merging.
5. A squash merge creates a new commit. The original commits are not ancestors of `try-3`, so Git regards the branch as unmerged, although its content is there.

</details>

---

*Continue to [Part 7](7-GUIDE-SECURITY-BEST-PRACTICES.md) for security*
