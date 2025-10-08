# Complete Git Guide for Students - PART 2
## Branching, Merging, and Advanced Operations

---

# PART 2: BRANCHING AND ADVANCED OPERATIONS

---

# 7. Branching Fundamentals

## What Are Branches?

A **branch** in Git is an independent line of development. It allows you to:
- Develop features in isolation
- Experiment without affecting main code
- Work on multiple features simultaneously
- Maintain different versions of your project

### Why Use Branches?

**Without branches:**
```
main: A → B → C → D → E (one line of development)
```

**With branches:**
```
main:    A → B → E (stable code)
              ↓
feature: C → D (new feature development)
```

**Benefits:**
- ✅ Isolate features/experiments
- ✅ Multiple parallel development streams
- ✅ Protect stable code
- ✅ Easy code review
- ✅ Safe experimentation

## Creating Branches

### Create New Branch
```bash
# Create branch
git branch branch-name

# Create and switch to branch
git checkout -b branch-name
# or (Git 2.23+)
git switch -c branch-name
```

### List Branches
```bash
# List local branches
git branch

# List all branches (including remote)
git branch -a

# List with last commit
git branch -v

# List merged branches
git branch --merged

# List unmerged branches
git branch --no-merged
```

## Switching Branches

### Switch to Existing Branch
```bash
# Switch to branch
git checkout branch-name

# Newer syntax (Git 2.23+)
git switch branch-name
```

### Switch with Uncommitted Changes
```bash
# If you have uncommitted changes:
# Option 1: Commit them
git add .
git commit -m "WIP: work in progress"

# Option 2: Stash them (covered later)
git stash
git checkout other-branch
git stash pop

# Option 3: Create new branch with changes
git checkout -b new-branch-name
```

## Deleting Branches

### Delete Merged Branch
```bash
# Delete local branch (safe - only if merged)
git branch -d branch-name
```

### Force Delete Branch
```bash
# Force delete (even if not merged)
git branch -D branch-name
```

⚠️ **Warning:** Force delete will lose unmerged changes!

### Delete Remote Branch
```bash
# Delete branch on remote
git push origin --delete branch-name
```

## Renaming Branches

```bash
# Rename current branch
git branch -m new-branch-name

# Rename another branch
git branch -m old-name new-name
```

## Complete Branch Workflow Example

```bash
# Check current branch
git branch

# Create new feature branch
git checkout -b feature-login

# Make changes
echo "login code" > login.js

# Commit changes
git add login.js
git commit -m "Add login functionality"

# Switch back to main
git checkout main

# Merge feature
git merge feature-login

# Delete feature branch
git branch -d feature-login

# Verify
git log --oneline --graph
```

## Best Practices for Branching

### Branch Naming Conventions

```bash
# Feature branches
feature/user-authentication
feature/payment-integration

# Bug fix branches
bugfix/login-error
fix/memory-leak

# Hotfix branches
hotfix/critical-security-patch

# Release branches
release/v1.2.0

# Experiment branches
experiment/new-algorithm
```

### Keep Branches Short-Lived
- Create branch for specific task
- Merge when task complete
- Delete after merge
- Don't let branches get stale

### One Branch, One Purpose
- Each branch should have one clear purpose
- Don't mix features in same branch
- Makes code review easier

---

# 8. Understanding HEAD

## What is HEAD?

**HEAD** is a pointer that represents your current location in the repository. It tells Git which snapshot of the project you're working on.

### Key Concepts

1. **HEAD usually points to a branch**
   ```
   HEAD → main → Commit C
   ```

2. **HEAD moves when you commit**
   ```
   Before: HEAD → main → Commit C
   After:  HEAD → main → Commit D (new commit)
   ```

3. **HEAD moves when you switch branches**
   ```
   Before: HEAD → main → Commit C
   After:  HEAD → feature → Commit E
   ```

## Visual Representation

```
main branch:
A → B → C ← main ← HEAD
          ↓
feature branch:
      D → E ← feature
```

When on main: `HEAD → main → C`
When on feature: `HEAD → feature → E`

## HEAD in Commands

### Referring to HEAD
```bash
# Current commit
HEAD

# One commit before HEAD
HEAD~1
# or
HEAD~

# Two commits before HEAD
HEAD~2

# Three commits before HEAD
HEAD~3

# Parent of HEAD (same as HEAD~1)
HEAD^
```

### Using HEAD in Commands

```bash
# Show current commit
git show HEAD

# Show previous commit
git show HEAD~1

# Difference from 2 commits ago
git diff HEAD~2 HEAD

# Reset to previous commit
git reset HEAD~1

# Checkout previous commit
git checkout HEAD~1
```

## Detached HEAD State

### What is Detached HEAD?

A **detached HEAD** occurs when HEAD points directly to a commit instead of a branch.

**Normal State:**
```
HEAD → main → Commit C
```

**Detached HEAD:**
```
HEAD → Commit B (not on any branch)
```

### How to Enter Detached HEAD State

```bash
# Checkout specific commit
git checkout abc1234

# Output:
# You are in 'detached HEAD' state...
```

### Why Detached HEAD?

**Use Cases:**
- Viewing old code
- Testing historical versions
- Exploring project history
- Creating branches from old commits

### Working in Detached HEAD

```bash
# Enter detached HEAD
git checkout abc1234

# You can:
# - View files
# - Run code
# - Make changes (but be careful!)

# Return to branch
git checkout main
```

### Making Commits in Detached HEAD

⚠️ **WARNING:** Commits made in detached HEAD can be lost!

**Safe Approach:**
```bash
# 1. Checkout old commit
git checkout abc1234

# 2. Create new branch
git checkout -b experiment-branch

# 3. Now you can commit safely
git add .
git commit -m "Experimental changes"
```

### Visual Example

**Before:**
```
main: A → B → C ← HEAD
```

**Checkout B:**
```
main: A → B ← HEAD (detached)
           ↓
           C ← main
```

**Make changes and commit:**
```
main: A → B ← main
           ↓
           C

           B → D ← HEAD (detached, will be lost!)
```

**Create branch to save:**
```
main: A → B ← main
           ↓
           C

           B → D ← experiment ← HEAD (saved!)
```

## Moving HEAD

### Safe Ways to Move HEAD

```bash
# Switch to branch
git checkout branch-name

# Go to specific commit (detached HEAD)
git checkout commit-hash

# Go back N commits (detached HEAD)
git checkout HEAD~3
```

### Resetting HEAD

```bash
# Move HEAD and keep changes in working directory
git reset --soft HEAD~1

# Move HEAD and unstage changes
git reset --mixed HEAD~1
# or simply
git reset HEAD~1

# Move HEAD and discard all changes
git reset --hard HEAD~1
```

⚠️ **WARNING:** `--hard` destroys changes permanently!

## Practical Examples

### Example 1: View Old Code
```bash
# See list of commits
git log --oneline

# Checkout old commit
git checkout abc1234

# Look at the code
cat old-file.js

# Return to present
git checkout main
```

### Example 2: Create Branch from Old Commit
```bash
# Find old commit
git log --oneline

# Create branch from that commit
git checkout -b bugfix abc1234

# Now you can work on this branch
```

### Example 3: Recover from Detached HEAD
```bash
# You're in detached HEAD and made commits
git log --oneline
# Shows your commits

# Create branch to save work
git branch save-my-work

# Switch to that branch
git checkout save-my-work

# Merge into main if needed
git checkout main
git merge save-my-work
```

---

# 9. Merging Strategies

Git provides several ways to merge branches. Understanding when to use each strategy is crucial.

## Types of Merges

1. **Fast-Forward Merge**
2. **Three-Way Merge**
3. **Squash Merge**
4. **Rebase Merge**

---

## 1. Fast-Forward Merge

### What is Fast-Forward Merge?

A fast-forward merge happens when the target branch has no new commits since the feature branch was created. Git simply moves the branch pointer forward.

### When It Happens

```
Before merge:
main:    A → B
              ↓
feature:  C → D
```

The main branch hasn't moved since feature was created.

```
After merge:
main:    A → B → C → D
```

No merge commit needed!

### How to Do It

```bash
# On main branch
git checkout main

# Merge feature branch
git merge feature-branch

# Output: "Fast-forward"
```

### Example

```bash
# Create and switch to feature branch
git checkout -b feature-navbar
echo "navbar code" > navbar.js
git add navbar.js
git commit -m "Add navbar"

# Switch to main
git checkout main

# Merge (fast-forward)
git merge feature-navbar

# Result: main now includes navbar commit
git log --oneline
```

### Preventing Fast-Forward

Sometimes you want a merge commit even when fast-forward is possible:

```bash
# Force merge commit
git merge --no-ff feature-branch
```

**Why?**
- Preserves branch history
- Shows feature was developed separately
- Makes it easier to revert entire feature

---

## 2. Three-Way Merge

### What is Three-Way Merge?

A three-way merge occurs when both branches have diverged from their common ancestor. Git compares three points:

1. Common ancestor
2. Tip of current branch
3. Tip of branch being merged

### When It Happens

```
Before merge:
main:    A → B → C
              ↓
feature:  D → E
```

Both branches have new commits.

```
After merge:
main:    A → B → C → M (merge commit)
              ↓       ↗
feature:  D → E -----
```

Git creates a merge commit (M).

### How Git Does It

1. Finds common ancestor (B)
2. Compares changes in C with B
3. Compares changes in E with B
4. Merges both sets of changes
5. Creates merge commit (M)

### Example

```bash
# Start on main
git checkout main
echo "main work" > main.txt
git add main.txt
git commit -m "Work on main"

# Create feature branch from old commit
git checkout -b feature HEAD~1
echo "feature work" > feature.txt
git add feature.txt
git commit -m "Work on feature"

# Merge into main (three-way merge)
git checkout main
git merge feature

# Git creates merge commit
# Result: Both changes are combined
```

### Merge Commit Message

Git automatically generates:
```
Merge branch 'feature' into main
```

You can customize it:
```bash
git merge feature -m "Merge feature: Add new functionality"
```

---

## 3. Squash Merge

### What is Squash Merge?

A squash merge takes all commits from a feature branch and combines them into a single commit on the target branch.

### When to Use

- Feature branch has many small commits
- Want clean history on main branch
- Don't need detailed commit history
- Code review process requires one commit

### Visual Representation

```
Before squash merge:
main:    A → B
              ↓
feature:  C → D → E → F
```

```
After squash merge:
main:    A → B → G (all changes from C, D, E, F)
```

Feature branch commits (C, D, E, F) are combined into G.

### How to Do It

```bash
# On main branch
git checkout main

# Squash merge feature
git merge --squash feature-branch

# Git stages all changes but doesn't commit
git status
# Shows: Changes to be committed

# Now commit with meaningful message
git commit -m "Add complete feature X"
```

### Example

```bash
# Create feature with multiple commits
git checkout -b feature-auth
echo "step1" > auth.js && git add auth.js && git commit -m "Auth step 1"
echo "step2" >> auth.js && git add auth.js && git commit -m "Auth step 2"
echo "step3" >> auth.js && git add auth.js && git commit -m "Auth step 3"

# History shows 3 commits
git log --oneline

# Switch to main
git checkout main

# Squash merge
git merge --squash feature-auth

# All changes are staged
git status

# Commit as one
git commit -m "Add authentication feature"

# History shows 1 commit
git log --oneline
```

### Advantages

✅ Clean, concise history
✅ Easier to understand
✅ Easy to revert (one commit)
✅ Better for code review

### Disadvantages

❌ Loses detailed history
❌ Can't see individual steps
❌ Contributor information lost

---

## 4. Rebase Merge

### What is Rebase?

Rebase moves or "replays" commits from one branch onto another branch. Instead of creating a merge commit, it rewrites history to create a linear sequence.

### When to Use

- Want linear history
- Working on feature branch alone
- Keeping feature branch up-to-date with main
- Before merging to clean up commits

### Visual Representation

```
Before rebase:
main:    A → B → C → D
              ↓
feature:  E → F
```

```
After rebase:
main:    A → B → C → D
                       ↓
feature:           E' → F'
```

Commits E and F are replayed on top of D.

### How to Do It

```bash
# On feature branch
git checkout feature-branch

# Rebase onto main
git rebase main

# If conflicts, resolve them:
# 1. Fix conflicts
# 2. git add <files>
# 3. git rebase --continue

# Switch to main and merge (fast-forward)
git checkout main
git merge feature-branch
```

### Example

```bash
# Create feature branch
git checkout -b feature
echo "feature" > feature.txt
git add feature.txt
git commit -m "Add feature"

# Main branch moves ahead
git checkout main
echo "main update" > main.txt
git add main.txt
git commit -m "Update main"

# Rebase feature onto main
git checkout feature
git rebase main

# Now merge (will be fast-forward)
git checkout main
git merge feature

# Result: Linear history
git log --oneline --graph
```

### Interactive Rebase

Clean up commits before merging:

```bash
# Rebase last 3 commits interactively
git rebase -i HEAD~3

# Editor opens with:
# pick abc1234 Commit 1
# pick def5678 Commit 2
# pick ghi9012 Commit 3

# Options:
# pick - keep commit
# reword - change commit message
# edit - edit commit
# squash - combine with previous
# fixup - combine, discard message
# drop - remove commit
```

### Rebase Conflicts

```bash
# Start rebase
git rebase main

# If conflict occurs:
# 1. Fix conflicts in files
nano conflicted-file.txt

# 2. Stage resolved files
git add conflicted-file.txt

# 3. Continue rebase
git rebase --continue

# Or abort rebase
git rebase --abort
```

### Advantages

✅ Linear, clean history
✅ Easier to follow
✅ No merge commits
✅ Clear chronological order

### Disadvantages

❌ Rewrites history (dangerous on shared branches)
❌ More complex conflicts
❌ Can confuse team members

### ⚠️ Golden Rule of Rebase

**Never rebase commits that have been pushed to a shared/public branch!**

Why?
- Rewrites commit history
- Breaks other developers' work
- Causes conflicts and confusion

**Safe:**
```bash
# Rebase your local feature branch
git rebase main
```

**Dangerous:**
```bash
# Don't rebase shared branches!
git checkout main
git rebase feature  # ❌ BAD if main is shared
```

---

## When to Use Each Merge Strategy

### Use Fast-Forward When:
- ✅ Main branch hasn't changed
- ✅ Simple linear history desired
- ✅ No need to preserve branch context

### Use Three-Way Merge When:
- ✅ Both branches have new commits
- ✅ Want to preserve branch history
- ✅ Working in team environment
- ✅ Default, safest option

### Use Squash Merge When:
- ✅ Feature has many small commits
- ✅ Want clean main branch history
- ✅ Individual commit history not important
- ✅ Final result more important than steps

### Use Rebase When:
- ✅ Working alone on feature branch
- ✅ Want linear history
- ✅ Before merging to clean up
- ✅ Keeping feature branch updated

---

## Comparison Table

| Strategy | History | Commits | Use Case |
|----------|---------|---------|----------|
| Fast-Forward | Linear | Original | Simple updates |
| Three-Way | Branched | All + Merge | Team work |
| Squash | Linear | Combined | Clean history |
| Rebase | Linear | Rewritten | Solo work |

---

# 10. Resolving Conflicts

## What Are Merge Conflicts?

A merge conflict occurs when Git cannot automatically merge changes because:
- Same line was modified in both branches
- File was modified in one branch and deleted in another
- File was renamed in conflicting ways

## When Conflicts Occur

```
main:    A → B → C (modified file.txt line 5)
              ↓
feature:  D → E (also modified file.txt line 5)
```

Git doesn't know which change to keep!

## Conflict Markers

When conflict occurs, Git marks the conflicting sections in the file:

```
Normal content here

<<<<<<< HEAD
Content from current branch (main)
=======
Content from branch being merged (feature)
>>>>>>> feature

More normal content
```

**Markers:**
- `<<<<<<< HEAD` - Start of your changes
- `=======` - Separator
- `>>>>>>> branch-name` - End of incoming changes

## Step-by-Step Conflict Resolution

### Step 1: Attempt Merge

```bash
git checkout main
git merge feature-branch

# Output:
# Auto-merging file.txt
# CONFLICT (content): Merge conflict in file.txt
# Automatic merge failed; fix conflicts and then commit the result.
```

### Step 2: Check Status

```bash
git status

# Output shows:
# Unmerged paths:
#   both modified:   file.txt
```

### Step 3: View Conflicts

```bash
# Open conflicted file
cat file.txt

# You'll see conflict markers
```

### Step 4: Resolve Conflicts

Open the file and edit it:

**Option 1: Keep Your Changes**
```
<<<<<<< HEAD
Your change here
=======
Their change here
>>>>>>> feature
```
Remove markers and keep your version:
```
Your change here
```

**Option 2: Keep Their Changes**
```
Their change here
```

**Option 3: Keep Both**
```
Your change here
Their change here
```

**Option 4: Write New Solution**
```
Completely new combined solution
```

### Step 5: Stage Resolved Files

```bash
# After resolving
git add file.txt

# Check status
git status
# All conflicts fixed but you are still merging.
```

### Step 6: Complete Merge

```bash
# Commit the merge
git commit

# Git opens editor with default message:
# "Merge branch 'feature' into main"

# Save and close
```

### Step 7: Verify

```bash
# Check log
git log --oneline --graph

# Verify file contents
cat file.txt
```

## Complete Conflict Resolution Example

```bash
# ===== Setup =====
# Create repo
git init conflict-demo
cd conflict-demo

# Create file on main
echo "Line 1" > file.txt
git add file.txt
git commit -m "Initial commit"

# Create feature branch
git checkout -b feature

# Modify file in feature
echo "Line 2 from feature" >> file.txt
git add file.txt
git commit -m "Add line in feature"

# Switch to main and modify same file
git checkout main
echo "Line 2 from main" >> file.txt
git add file.txt
git commit -m "Add line in main"

# ===== Try to merge =====
git merge feature
# CONFLICT!

# ===== View conflict =====
cat file.txt
# Shows:
# Line 1
# <<<<<<< HEAD
# Line 2 from main
# =======
# Line 2 from feature
# >>>>>>> feature

# ===== Resolve =====
# Edit file to keep both lines
cat > file.txt << 'EOF'
Line 1
Line 2 from main
Line 2 from feature
EOF

# ===== Complete merge =====
git add file.txt
git commit -m "Merge feature: resolved conflicts"

# ===== Verify =====
git log --oneline --graph
cat file.txt
```

## Merge Tools

### Using Visual Merge Tools

```bash
# Configure merge tool
git config --global merge.tool vimdiff
# or
git config --global merge.tool meld
# or
git config --global merge.tool code  # VS Code

# When conflict occurs
git mergetool

# Tool opens showing:
# - Your version
# - Their version
# - Base version
# - Result
```

### Popular Merge Tools

- **VS Code** - Built-in merge conflict resolver
- **Meld** - Visual diff and merge tool
- **KDiff3** - Three-way merge tool
- **P4Merge** - Perforce visual merge tool
- **Beyond Compare** - Commercial tool

## Aborting a Merge

If conflicts are too complex or you made mistakes:

```bash
# Abort merge and return to pre-merge state
git merge --abort
```

## Preventing Conflicts

### Best Practices

1. **Communicate with team**
   - Coordinate who works on which files
   - Discuss major changes

2. **Pull frequently**
   ```bash
   git pull origin main
   ```

3. **Commit often**
   - Small, focused commits
   - Easier to resolve conflicts

4. **Use feature branches**
   - Isolate changes
   - Merge when ready

5. **Code review**
   - Catch conflicts early
   - Review before merging

## Common Conflict Scenarios

### Scenario 1: Same Line Modified

**Conflict:**
```
<<<<<<< HEAD
const API_URL = "https://api.old.com";
=======
const API_URL = "https://api.new.com";
>>>>>>> feature
```

**Resolution:**
```
const API_URL = "https://api.new.com";
```

### Scenario 2: Conflicting Features

**Conflict:**
```
<<<<<<< HEAD
function calculatePrice(item) {
    return item.price * 0.9; // 10% discount
}
=======
function calculatePrice(item, coupon) {
    return item.price * coupon.discount;
}
>>>>>>> feature
```

**Resolution:**
```
function calculatePrice(item, coupon) {
    const discount = coupon ? coupon.discount : 0.9;
    return item.price * discount;
}
```

### Scenario 3: Deleted vs Modified

**Conflict:** File deleted in one branch, modified in another

```bash
# Git will ask what to do
git status
# deleted by us:   file.txt

# Keep the file
git add file.txt

# Or confirm deletion
git rm file.txt

# Commit
git commit
```

## Checking for Conflicts Before Merge

```bash
# See what would change
git diff main..feature

# Test merge without committing
git merge --no-commit --no-ff feature

# If conflicts, resolve them
# If no conflicts:
git merge --abort  # Cancel test merge

# Then do real merge
git merge feature
```

---

*Continue to Part 3 for Stashing, Resetting, Reflog, and Remote Operations*
