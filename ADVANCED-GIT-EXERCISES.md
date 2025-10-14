# Advanced Git Exercises

These hands-on exercises will help you practice advanced Git scenarios. Work through them in order, as they build on each other.

**Prerequisites:**
- Complete the basic Git guide (Parts 1-2)
- Understand branching, merging, and basic Git operations
- Have Git installed and configured

**Setup:**
Create a practice repository for these exercises:
```bash
mkdir git-advanced-practice
cd git-advanced-practice
git init
git config user.name "Your Name"
git config user.email "your.email@example.com"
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
# Continue working on feature
# Commit the feature
```

### Questions:
- What command stashes both staged and unstaged changes?
- How do you list all stashes?
- What's the difference between `git stash pop` and `git stash apply`?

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
git log --oneline  # Should show only commit 1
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
git checkout -b experimental

# Make commits
echo "Experiment" > experiment.txt
git add experiment.txt
git commit -m "Experimental feature"

# Switch back and delete branch
git checkout main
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
git init --bare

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
cd ../remote-repo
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
# Error: non-fast-forward!
```

2. Fetch and inspect:
```bash
git fetch origin
# Compare branches
git log --oneline --graph --all
```

3. **Option A:** Resolve with merge:
```bash
git pull origin main
# Or: git merge origin/main
```

4. **Option B:** Alternatively, resolve with rebase:
```bash
git pull --rebase origin main
# Or: git rebase origin/main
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
git checkout -b feature-branch
echo "Line 1 from feature" > conflict.txt
git commit -am "Modify conflict.txt on feature"

# Back to main, modify again
git checkout main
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
git checkout -b another-feature
echo "Feature change" >> conflict.txt
git commit -am "Feature change"

git checkout main
echo "Main change" >> conflict.txt
git commit -am "Main change"
```

2. Rebase feature onto main:
```bash
git checkout another-feature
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

1. Create experimental branch with multiple commits:
```bash
git checkout -b experimental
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
git checkout main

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
git checkout main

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
git init --bare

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
git checkout -b feature-login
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
git pull origin main
git merge origin/feature-login
git push origin main
```

8. **As Dev1: Clean up**
```bash
cd ../dev1
git checkout main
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

# Check for patterns that shouldn't be committed
if git diff --cached | grep -qE "(password|api[_-]?key|secret)"; then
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

---

## Exercise Answers and Solutions

### Exercise 1 - Stashing:
```bash
# Stash with message
git stash push -m "WIP: New feature"

# List stashes
git stash list

# Apply stash
git stash pop  # Applies and removes from stash
# or
git stash apply  # Applies but keeps in stash
```

### Exercise 2 - Reset vs Revert:
```bash
# Reset to keep changes
git reset --mixed HEAD~2

# Or reset completely
git reset --hard HEAD~2

# Revert a commit
git revert <commit-hash>
```

### Exercise 3 - Reflog:
```bash
# View reflog
git reflog

# Reset to lost commit
git reset --hard HEAD@{N}
# or
git reset --hard <commit-hash>

# Recover deleted branch
git reflog | grep "checkout: moving from experimental"
git checkout -b experimental <commit-hash>
```

---

## Additional Practice Ideas

1. **Fork Workflow:** Simulate forking a repo, making changes, and creating a pull request
2. **Submodules:** Practice adding and updating Git submodules
3. **Tags:** Create and manage version tags
4. **Aliases:** Create useful Git aliases for common operations
5. **Worktrees:** Use git worktrees to work on multiple branches simultaneously

---

## Tips for Success

✅ **Do:**
- Work through exercises in order
- Experiment freely - this is a practice repo
- Use `git log --oneline --graph --all` frequently to visualize
- Check `git status` before and after operations

❌ **Don't:**
- Skip exercises - each builds on previous knowledge
- Rush - take time to understand what's happening
- Use these commands on production repos without understanding them

---

## Next Steps

After completing these exercises, you should be comfortable with:
- ✅ Complex merge and rebase scenarios
- ✅ Recovery using reflog
- ✅ Handling diverged branches
- ✅ Cleaning up commit history
- ✅ Resolving conflicts
- ✅ Using advanced Git commands

**Continue learning:**
- Study Git internals (objects, refs, index)
- Learn Git workflows (Git Flow, GitHub Flow, etc.)
- Practice with real projects
- Teach others what you've learned

---

*Good luck with your Git mastery journey!*
