# Advanced Git Exercises

These hands-on exercises will help you practice advanced Git scenarios. Work through them in order, as they build on each other.

**Prerequisites:**
- Complete the basic Git guide (Parts 1-2). Exercises 1-3 and 9 practise Part 3, and Exercises 4, 5 and 10 also use Part 4
- Understand branching, merging, and basic Git operations
- Have Git installed and configured (see [SETUP.md](SETUP.md)). On Windows, use Git Bash

**Setup:**
Create a practice repository for these exercises:
```bash
mkdir git-advanced-practice
cd git-advanced-practice
git init -b main   # Requires Git 2.28+

# Both commands must print a value. If not, set your identity first
# (see Part 1, Initial Configuration). It must be global, because
# later exercises create several repositories.
git config --global user.name
git config --global user.email
```

---

## Exercise 1: Stashing Workflow

**Scenario:** You're working on a feature when an urgent bug needs fixing.

### Tasks:

1. Create and commit a base file:
```bash
echo "Production code v1.0" > app.js
git add app.js
git commit -m "Initial production code"
```

2. Start working on a new feature (DON'T commit):
```bash
echo "Work in progress feature" >> app.js
echo "Unfinished function" >> feature.js
git add feature.js
```

3. Urgent bug! You need to switch context. Stash your work:
```bash
# Stash with a descriptive message
# Include both staged and unstaged changes
```

4. Fix the bug:
```bash
echo "Production code v1.0 - FIXED BUG" > app.js
git add app.js
git commit -m "Fix critical production bug"
```

5. Return to your feature work:
```bash
# Apply your stashed changes
# Expect a conflict in app.js: the bug fix and your feature
# both changed the same part of the file
# Resolve it, keeping the fixed line AND your feature line
# Stage and commit the feature
# Remove the stash entry (Git keeps it when a pop conflicts)
```

### Questions:
- What command stashes both staged and unstaged changes?
- How do you list all stashes?
- What's the difference between `git stash pop` and `git stash apply`?
- Why does Git keep the stash entry when `git stash pop` causes a conflict?

### Expected Result:
- Bug fix commit in history
- Feature work committed after bug fix
- No leftover stashes

---

## Exercise 2: Reset vs Revert

**Scenario:** Understanding when to use reset vs revert.

### Part A: Using Reset (Local Only)

1. Create three commits:
```bash
echo "Commit 1" > file1.txt
git add file1.txt
git commit -m "Commit 1"

echo "Commit 2" > file2.txt
git add file2.txt
git commit -m "Commit 2"

echo "Commit 3" > file3.txt
git add file3.txt
git commit -m "Commit 3"
```

2. You realize commits 2 and 3 were mistakes. Reset to commit 1:
```bash
# Use git reset to go back to commit 1
# Keep the changes from commits 2 and 3 unstaged
```

3. Verify:
```bash
git log --oneline  # "Commit 1" is now the latest commit (Exercise 1 commits are below it)
git status  # Should show file2.txt and file3.txt as untracked
```

### Part B: Using Revert (After Push)

1. Create a clean start:
```bash
git add .
git commit -m "Re-add files properly"
```

2. Simulate pushing (just mark this commit as "pushed"):
```bash
git tag pushed-commit
```

3. Now "break" something:
```bash
echo "BROKEN CODE" > file1.txt
git commit -am "Introduce bug"
```

4. You can't use reset (it's been "pushed"). Use revert:
```bash
# Revert the bug commit
# This creates a new commit that undoes the bug
```

### Questions:
- When is it safe to use `git reset --hard`?
- Why is revert safer for shared branches?
- How can you revert multiple commits at once?

---

## Exercise 3: Reflog Recovery

**Scenario:** Accidentally deleted commits - use reflog to recover.

### Tasks:

1. Create some commits:
```bash
echo "Important work 1" > important.txt
git add important.txt
git commit -m "Important commit 1"

echo "Important work 2" >> important.txt
git commit -am "Important commit 2"

echo "Important work 3" >> important.txt
git commit -am "Important commit 3"
```

2. "Accidentally" hard reset:
```bash
git reset --hard HEAD~3
```

3. Panic! Your commits are gone:
```bash
git log --oneline  # Commits missing!
```

4. Use reflog to recover:
```bash
# View reflog
# Find the lost commit
# Reset to recover it
```

5. Verify recovery:
```bash
git log --oneline  # All commits should be back
cat important.txt  # Should contain all three entries
```

### Challenge:
Delete a branch with unmerged commits, then recover it using reflog.

```bash
# Create and switch to new branch
git switch -c experimental

# Make commits
echo "Experiment" > experiment.txt
git add experiment.txt
git commit -m "Experimental feature"

# Switch back and delete branch
git switch main
git branch -D experimental  # Force delete

# Recover the branch using reflog
# Hint: Look for the commit hash in reflog
```

---

## Exercise 4: Handling Diverged Branches

**Scenario:** Simulate local and remote divergence.

### Setup:

1. Create a "remote" simulation:
```bash
# Create main repo
cd ..
mkdir remote-repo
cd remote-repo
git init --bare -b main

# Go back to your practice repo
cd ../git-advanced-practice

# Add remote
git remote add origin ../remote-repo
git push -u origin main
```

2. Create divergence:
```bash
# Make local commit
echo "Local change" > local.txt
git add local.txt
git commit -m "Local commit"

# Simulate teammate's push (update "remote")
cd ..
mkdir teammate-repo
cd teammate-repo
git clone ../remote-repo .
echo "Remote change" > remote.txt
git add remote.txt
git commit -m "Remote commit"
git push origin main

# Back to your repo
cd ../git-advanced-practice
```

### Tasks:

1. Try to push (it will fail):
```bash
git push origin main
# ! [rejected] main -> main (fetch first)
```

2. Fetch and inspect:
```bash
git fetch origin
# Compare branches
git log --oneline --graph --all

# Bookmark this state so that you can try both options
git branch before-integration
```

3. **Option A:** Resolve with merge:
```bash
git pull --no-rebase origin main
# Or: git merge origin/main
git log --oneline --graph
```

**Note:** Since Git 2.33, a plain `git pull` on diverged branches stops with "Need to specify how to reconcile divergent branches" unless you pass an option or configure a default.

4. **Option B:** Go back to the diverged state, then resolve with rebase:
```bash
git reset --hard before-integration
git pull --rebase origin main
# Or: git rebase origin/main
git log --oneline --graph
```

5. Remove the bookmark and push:
```bash
git branch -D before-integration
git push origin main
```

### Questions:
- What's the difference between the graph after merge vs rebase?
- When would you use merge over rebase?
- What does `git pull --ff-only` do?

---

## Exercise 5: Rewriting History (Accidental Push)

**Scenario:** You pushed something you shouldn't have.

### Tasks:

1. Create and push a commit:
```bash
echo "password=secret123" > config.env
git add config.env
git commit -m "Add configuration"
git push origin main
```

2. Realize you pushed a password! Fix it immediately:
```bash
# Remove the sensitive file
git rm config.env

# Commit the removal
git commit -m "Remove sensitive data"

# Add to gitignore
echo "config.env" >> .gitignore
echo "*.env" >> .gitignore
git add .gitignore
git commit -m "Add .env to gitignore"

# Push the fixes
git push origin main
```

3. The file is still in history! Check:
```bash
git log --all --full-history -- config.env
# File exists in commit history
```

### Challenge (Advanced):
Research and document (don't execute unless you understand the consequences):
- How would you use `git filter-repo` to remove the file from all history?
- What would you need to communicate to your team?
- What other steps are necessary (credential rotation, etc.)?

---

## Exercise 6: Interactive Rebase

**Scenario:** Clean up messy commit history before pushing.

### Tasks:

1. Create messy commits:
```bash
echo "Feature part 1" > feature.txt
git add feature.txt
git commit -m "Start feature"

echo "Feature part 2" >> feature.txt
git commit -am "WIP"

echo "Feature part 3" >> feature.txt
git commit -am "Fix typo"

echo "Feature part 4" >> feature.txt
git commit -am "Actually finish feature"

echo "Feature part 5" >> feature.txt
git commit -am "Forgot something"
```

2. View the messy history:
```bash
git log --oneline
```

3. Clean it up with interactive rebase:
```bash
# Rebase last 5 commits
git rebase -i HEAD~5

# In the editor:
# - Squash WIP commits into meaningful commits
# - Reword commit messages
# - Reorder if needed
```

4. Verify clean history:
```bash
git log --oneline  # Should be cleaner now
```

### Questions:
- What's the difference between `squash` and `fixup`?
- When should you do interactive rebase?
- Why is it dangerous on pushed commits?

---

## Exercise 7: Merge Conflict Resolution

**Scenario:** Handle conflicts during merge and rebase.

### Part A: Merge Conflicts

1. Create two diverging branches:
```bash
# Create file on main
echo "Line 1 from main" > conflict.txt
git add conflict.txt
git commit -m "Add conflict.txt on main"

# Create branch and modify same file
git switch -c feature-branch
echo "Line 1 from feature" > conflict.txt
git commit -am "Modify conflict.txt on feature"

# Back to main, modify again
git switch main
echo "Line 1 from main - updated" > conflict.txt
git commit -am "Update conflict.txt on main"
```

2. Try to merge (conflict!):
```bash
git merge feature-branch
# CONFLICT!
```

3. Resolve the conflict:
```bash
# Open conflict.txt
# You'll see conflict markers:
# <<<<<<< HEAD
# =======
# >>>>>>> feature-branch

# Decide what to keep
# Remove conflict markers
# Save file
```

4. Complete the merge:
```bash
git add conflict.txt
git commit -m "Merge feature-branch, resolved conflicts"
```

### Part B: Rebase Conflicts

1. Create another conflict scenario:
```bash
git switch -c another-feature
echo "Feature change" >> conflict.txt
git commit -am "Feature change"

git switch main
echo "Main change" >> conflict.txt
git commit -am "Main change"
```

2. Rebase feature onto main:
```bash
git switch another-feature
git rebase main
# CONFLICT!
```

3. Resolve during rebase:
```bash
# Resolve conflict in file
# Stage resolved file
git add conflict.txt
# Continue rebase
git rebase --continue
```

### Questions:
- How do you abort a merge? A rebase?
- What's different about conflict resolution in merge vs rebase?
- When might you encounter multiple conflicts during a rebase?

---

## Exercise 8: Cherry-Pick

**Scenario:** You need specific commits from another branch.

### Tasks:

1. Create a branch from main with multiple commits:
```bash
git switch main
git switch -c cherry-source
echo "Experiment 1" > exp1.txt
git add exp1.txt
git commit -m "Experiment 1"

echo "Experiment 2" > exp2.txt
git add exp2.txt
git commit -m "Experiment 2"

echo "Important fix" > fix.txt
git add fix.txt
git commit -m "Important fix - needs to go to main"

echo "Experiment 3" > exp3.txt
git add exp3.txt
git commit -m "Experiment 3"
```

2. You only want the "Important fix" commit on main:
```bash
# Note the commit hash of "Important fix"
git log --oneline

# Switch to main
git switch main

# Cherry-pick just that commit
git cherry-pick <commit-hash>
```

3. Verify:
```bash
# fix.txt should exist on main
ls
git log --oneline
```

### Challenge:
Cherry-pick multiple non-consecutive commits in one command.

---

## Exercise 9: Git Bisect

**Scenario:** Find which commit introduced a bug.

### Setup:

1. Create a series of commits, one with a "bug":
```bash
git switch main

# Good commits
echo "v1" > app.js
git add app.js
git commit -m "Version 1"

echo "v2" > app.js
git commit -am "Version 2"

echo "v3" > app.js
git commit -am "Version 3"

# Bug introduced!
echo "v4 BUG" > app.js
git commit -am "Version 4"

# More commits
echo "v5 BUG STILL HERE" > app.js
git commit -am "Version 5"

echo "v6 BUG STILL HERE" > app.js
git commit -am "Version 6"
```

2. You know v1 was good and current is bad. Use bisect:
```bash
# Start bisect
git bisect start

# Mark current as bad
git bisect bad

# Mark v1 as good (use commit hash or HEAD~5)
git bisect good HEAD~5

# Git checks out a middle commit
# Test it (check if "BUG" is in app.js)
cat app.js

# If bug exists:
git bisect bad

# If no bug:
git bisect good

# Repeat until Git identifies the problematic commit

# End bisect
git bisect reset
```

### Challenge:
Automate bisect with a test script:
```bash
# Create test script
cat > test.sh << 'EOF'
#!/bin/bash
if grep -q "BUG" app.js; then
  exit 1  # Bad
else
  exit 0  # Good
fi
EOF

chmod +x test.sh

# Run automated bisect
git bisect start HEAD HEAD~5
git bisect run ./test.sh

# End bisect
git bisect reset
```

---

## Exercise 10: Complex Workflow Simulation

**Final Challenge:** Combine everything you've learned.

### Scenario:
You're on a team working on a project. Simulate a realistic workflow.

### Tasks:

1. **Setup multi-developer environment:**
```bash
# Create central repo
cd ..
mkdir team-project
cd team-project
git init --bare -b main

# Developer 1 (you)
cd ..
mkdir dev1
cd dev1
git clone ../team-project .
echo "# Team Project" > README.md
git add README.md
git commit -m "Initial commit"
git push origin main

# Developer 2 (simulated)
cd ..
mkdir dev2
cd dev2
git clone ../team-project .
```

2. **As Dev1: Create feature branch**
```bash
cd ../dev1
git switch -c feature-login
echo "login() function" > login.js
git add login.js
git commit -m "Add login function"
```

3. **As Dev2: Update main**
```bash
cd ../dev2
echo "database config" > config.js
git add config.js
git commit -m "Add database config"
git push origin main
```

4. **As Dev1: Update feature with latest main**
```bash
cd ../dev1
git fetch origin
git rebase origin/main  # Keep feature on top of latest main
```

5. **As Dev1: Realize you made a mistake in feature**
```bash
# Use interactive rebase to fix
git rebase -i origin/main
# Fix the commit message or squash
```

6. **As Dev1: Push feature and create "PR"**
```bash
git push origin feature-login
# In real workflow, create pull request here
```

7. **As Dev2: Review and merge**
```bash
cd ../dev2
git fetch origin  # Updates all remote-tracking branches, including feature-login
git merge origin/main
git merge origin/feature-login
git push origin main
```

8. **As Dev1: Clean up**
```bash
cd ../dev1
git switch main
git pull origin main
git branch -d feature-login
git push origin --delete feature-login
```

### Challenges:
- Add a conflict in step 4 and resolve it
- Simulate accidentally pushing to main instead of feature branch
- Practice recovering from a bad rebase using reflog

---

## Bonus Exercise: Git Hooks

Create a pre-commit hook to prevent committing sensitive data.

```bash
# Create pre-commit hook
cat > .git/hooks/pre-commit << 'EOF'
#!/bin/bash

# Inspect added lines only, so that removing a secret is not blocked.
# -i ignores case, so PASSWORD is caught as well as password.
if git diff --cached -U0 | grep '^+' | grep -v '^+++' \
    | grep -qiE "(password|api[_-]?key|secret)"; then
  echo "Error: Sensitive data detected in commit!"
  echo "Please remove passwords, API keys, or secrets."
  exit 1
fi

exit 0
EOF

chmod +x .git/hooks/pre-commit

# Test it
echo "password=secret123" > test.txt
git add test.txt
git commit -m "Test commit"
# Should fail!

# Remove sensitive data
echo "api_endpoint=https://api.example.com" > test.txt
git add test.txt
git commit -m "Test commit"
# Should succeed
```

**Limitations:** Simple pattern matching gives false positives and misses many secrets. Hooks are also local and can be skipped with `git commit --no-verify`. Real projects should add a dedicated scanner and server-side checks.

---

## Answers

Try each exercise before you open its answer. Where a command needs an ID, read it from `git log --oneline` or `git reflog`.

<details>
<summary>Exercise 1: Stashing</summary>

```bash
git stash push -m "WIP: New feature"
git stash list

# After the bug fix:
git stash pop
# CONFLICT in app.js. Edit the file to contain:
#   Production code v1.0 - FIXED BUG
#   Work in progress feature
git add app.js feature.js
git commit -m "Add new feature"
git stash drop
```

- **Which command stashes staged and unstaged changes?** `git stash push`, or simply `git stash`. New files are included only if they are staged or if you add `--include-untracked`.
- **How do you list stashes?** `git stash list`. Use `git stash show -p stash@{0}` to see the content.
- **`pop` or `apply`?** `pop` removes the entry after applying it successfully. `apply` always keeps it, which is useful for applying the same changes to several branches.
- **Why is the entry kept after a conflict?** So that you can try again if the resolution goes wrong. Drop it yourself once you are satisfied.

</details>

<details>
<summary>Exercise 2: Reset vs Revert</summary>

```bash
# Part A
git reset --mixed HEAD~2

# Part B
git revert --no-edit HEAD
```

- **When is `git reset --hard` safe?** When the commits are not shared and you have no uncommitted changes you need. Run `git status` first.
- **Why is revert safer for shared branches?** It adds a commit instead of removing one, so nobody's history diverges.
- **How do you revert several commits?** `git revert <oldest>^..<newest>`, for example `git revert HEAD~3..HEAD` for the last three. Add `--no-commit` to combine them into one commit.

</details>

<details>
<summary>Exercise 3: Reflog Recovery</summary>

```bash
git reflog
git reset --hard HEAD@{1}      # The state just before the accidental reset

# Challenge: use the hash of the last commit made ON the branch. The entry
# "checkout: moving from experimental to main" shows main's hash instead.
git reflog | grep "commit: Experimental feature"
git switch -c experimental <commit-hash>
```

The recovery works because `reset` and `branch -D` only move or delete names. The commits remain until garbage collection.

</details>

<details>
<summary>Exercise 4: Diverged Branches</summary>

- **How do the graphs differ?** After the merge, both lines of work are visible and joined by a merge commit. After the rebase, the history is one line, and your "Local commit" has a new ID because its parent changed.
- **When would you choose a merge?** When others already use the commits, when the branch is shared, or when the history should show that work happened in parallel.
- **What does `git pull --ff-only` do?** It updates your branch only if no merge or rebase is needed, and stops otherwise. This makes it a careful default.

</details>

<details>
<summary>Exercise 5: Accidental Push</summary>

**How would you remove the file from all history?** Work in a fresh clone:

```bash
git clone --no-local remote-repo repo-clean
cd repo-clean
git filter-repo --invert-paths --path config.env
git log --all --oneline -- config.env     # Prints nothing
git remote add origin <repository-url>
git push --force --all origin
git push --force --tags origin
```

`--no-local` is needed only for a clone from the same computer.

**What do you tell your team?** Which data was exposed and since when, that all commit IDs after the affected commit change, at what time you will push, and that everyone must re-clone. Someone who merges an old clone would bring the secret back.

**What else is necessary?** Revoke the password **first**, check the logs for misuse, and add prevention. Once a credential is revoked, consider whether rewriting is still worth the disruption. See [section 44](7-GUIDE-SECURITY-BEST-PRACTICES.md#44-responding-to-a-leak).

</details>

<details>
<summary>Exercise 6: Interactive Rebase</summary>

In the editor, keep the first line and change the others:

```
pick   <id> Start feature
fixup  <id> WIP
fixup  <id> Fix typo
fixup  <id> Actually finish feature
fixup  <id> Forgot something
```

Use `reword` instead of `pick` on the first line to write a better message. The result is one commit containing all five lines.

- **`squash` or `fixup`?** Both combine a commit with the previous one. `squash` lets you edit the combined message. `fixup` discards the message of the commit being combined.
- **When should you do it?** Before sharing a branch, to turn a working record into understandable steps.
- **Why is it dangerous on pushed commits?** It replaces them with new ones. Anyone who has the old commits then has a diverged history.

</details>

<details>
<summary>Exercise 7: Conflicts</summary>

- **How do you abort?** `git merge --abort` or `git rebase --abort`.
- **What differs?** A merge resolves everything once and records it in the merge commit. A rebase applies your commits one by one, and you continue with `git rebase --continue`. The sides are also exchanged: during a rebase, `HEAD` is the branch you rebase onto, and the other side is your own commit.
- **When do several conflicts occur in a rebase?** When more than one of your commits touches lines that also changed on the target branch. Combining your commits first can reduce the effort.

</details>

<details>
<summary>Exercise 8: Cherry-Pick</summary>

```bash
git log --oneline cherry-source
git switch main
git cherry-pick <id-of-important-fix>
```

**Challenge:** list the IDs, oldest first: `git cherry-pick <id-of-experiment-1> <id-of-experiment-3>`.

The commit on `main` has a new ID, because its parent differs. The same change now exists twice in the repository. If a change is needed on several branches regularly, merging is usually better.

</details>

<details>
<summary>Exercise 9: Bisect</summary>

Git identifies "Version 4". With five candidates, two or three tests are enough.

**Challenge:** the script must exit with 0 for good and 1 for bad. Exit code 125 means "cannot be tested", for example if the version does not compile. `git bisect run` then finds the same commit without manual work. Finish with `git bisect reset`.

</details>

<details>
<summary>Exercise 10: Complex Workflow</summary>

**Add a conflict in step 4.** Let Dev1 and Dev2 both change the first line of `README.md`. `git rebase origin/main` then stops. Edit the file, run `git add README.md` and `git rebase --continue`.

**Accidental commit on `main`, already pushed.** If someone may have fetched it, protect the work and revert:

```bash
git branch feature-rescued
git revert --no-edit HEAD
git push origin main
```

If you later merge `feature-rescued`, revert the revert first. Otherwise Git considers the change already included.

**Recover from a bad rebase.** Find the state before the entry `rebase (start)`:

```bash
git reflog
git reset --hard HEAD@{N}
```

Directly after the rebase, `git reset --hard ORIG_HEAD` usually has the same effect. The reflog is more reliable, because other commands also set `ORIG_HEAD`.

</details>

<details>
<summary>Bonus: Hooks</summary>

- **Why does the hook check added lines only?** Otherwise it would block the commit that removes a secret.
- **Is the hook shared with your team?** No, `.git/hooks` is not part of the repository. [Section 43](7-GUIDE-SECURITY-BEST-PRACTICES.md#43-finding-secrets-with-tools) shows how to share hooks and use a dedicated scanner.

</details>

---

## Additional Practice Ideas

1. **Real branches and pull requests:** complete [PRACTICE-PULL-REQUESTS.md](PRACTICE-PULL-REQUESTS.md)
2. **Fork workflow:** [Part 5](5-GUIDE-GITHUB-STEP-BY-STEP.md), Lab 5D
3. **Tags, worktrees and submodules:** [Part 6](6-GUIDE-GIT-INTERNALS.md), sections 37, 38 and 40
4. **Security:** [Part 7](7-GUIDE-SECURITY-BEST-PRACTICES.md), Lab 7
5. **Aliases:** create useful Git aliases for common operations

---

## Tips for Success

**Do:**
- Work through exercises in order
- Experiment freely - this is a practice repo
- Use `git log --oneline --graph --all` frequently to visualize
- Check `git status` before and after operations

**Don't:**
- Skip exercises - each builds on previous knowledge
- Rush - take time to understand what's happening
- Use these commands on production repos without understanding them

---

## Next Steps

After completing these exercises, you should be comfortable with:
- Complex merge and rebase scenarios
- Recovery using reflog
- Handling diverged branches
- Cleaning up commit history
- Resolving conflicts
- Using advanced Git commands

**Continue learning:**
- Study Git internals (objects, refs, index) in [Part 6](6-GUIDE-GIT-INTERNALS.md)
- Learn Git workflows (Git Flow, GitHub Flow, etc.)
- Practice with real projects
- Teach others what you've learned

---

*Good luck with your Git mastery journey!*
