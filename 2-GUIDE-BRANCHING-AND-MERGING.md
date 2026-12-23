# Complete Git Guide for Students - PART 2
## Branching and Merging

---

# PART 2: BRANCHING AND MERGING

**Before you start:** complete Part 1, including Lab 1.

## Learning Outcomes

After completing this part you will be able to:

- **LO2.1** Create, switch, rename and delete branches.
- **LO2.2** Explain what `HEAD` refers to, and work safely in detached `HEAD` state.
- **LO2.3** Predict whether a merge will be a fast-forward or create a merge commit.
- **LO2.4** Resolve a merge conflict and justify the result.
- **LO2.5** Compare merging, squashing and rebasing, and select one for a given situation.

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
- Isolate features/experiments
- Multiple parallel development streams
- Protect stable code
- Easy code review
- Safe experimentation

## Creating Branches

### Create New Branch
```bash
# Create branch
git branch branch-name

# Create and switch to branch (Git 2.23+)
git switch -c branch-name
# Older equivalent
git checkout -b branch-name
```

**Note on `git checkout`:** Git 2.23 split the overloaded `git checkout` command into `git switch` (branches and commits) and `git restore` (files). This guide uses the newer commands. `git checkout` still works, and you will meet it often in existing documentation.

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
# Switch to branch (Git 2.23+)
git switch branch-name

# Older equivalent
git checkout branch-name
```

### Switch with Uncommitted Changes
```bash
# If you have uncommitted changes:
# Option 1: Commit them
git add .
git commit -m "WIP: work in progress"

# Option 2: Stash them (covered later)
git stash
git switch other-branch
git stash pop

# Option 3: Create new branch with changes
git switch -c new-branch-name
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
git switch -c feature-login

# Make changes
echo "login code" > login.js

# Commit changes
git add login.js
git commit -m "Add login functionality"

# Switch back to main
git switch main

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
git switch --detach HEAD~1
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
# Switch to a specific commit
git switch --detach abc1234
# Older equivalent
git checkout abc1234

# Output of git switch:
# HEAD is now at abc1234 Commit message
# (git checkout also prints: You are in 'detached HEAD' state...)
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
git switch --detach abc1234

# You can:
# - View files
# - Run code
# - Make changes (but be careful!)

# Return to branch
git switch main
```

### Making Commits in Detached HEAD

⚠️ **WARNING:** Commits made in detached HEAD can be lost!

**Safe Approach:**
```bash
# 1. Checkout old commit
git switch --detach abc1234

# 2. Create new branch
git switch -c experiment-branch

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
A → B → C ← main
    ↑
    HEAD (detached)
```

**Make changes and commit:**
```
A → B → C ← main
     ↘
      D ← HEAD (detached, not on any branch)
```

**Create branch to save:**
```
A → B → C ← main
     ↘
      D ← experiment ← HEAD (saved!)
```

## Moving HEAD

### Safe Ways to Move HEAD

```bash
# Switch to branch
git switch branch-name

# Go to specific commit (detached HEAD)
git switch --detach commit-hash

# Go back N commits (detached HEAD)
git switch --detach HEAD~3
```

### Resetting HEAD

```bash
# Move HEAD and keep changes staged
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
git switch --detach abc1234

# Look at the code
cat old-file.js

# Return to present
git switch main
```

### Example 2: Create Branch from Old Commit
```bash
# Find old commit
git log --oneline

# Create branch from that commit
git switch -c bugfix abc1234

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
git switch save-my-work

# Merge into main if needed
git switch main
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
git switch main

# Merge feature branch
git merge feature-branch

# Output: "Fast-forward"
```

### Example

```bash
# Create and switch to feature branch
git switch -c feature-navbar
echo "navbar code" > navbar.js
git add navbar.js
git commit -m "Add navbar"

# Switch to main
git switch main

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
git switch main
echo "main work" > main.txt
git add main.txt
git commit -m "Work on main"

# Create feature branch from old commit
git switch -c feature HEAD~1
echo "feature work" > feature.txt
git add feature.txt
git commit -m "Work on feature"

# Merge into main (three-way merge)
git switch main
git merge feature

# Git creates merge commit
# Result: Both changes are combined
```

### Merge Commit Message

Git automatically generates:
```
Merge branch 'feature'
```

When the target branch is not `main` or `master`, Git appends its name, for example `Merge branch 'feature' into develop`.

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
git switch main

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
git switch -c feature-auth
echo "step1" > auth.js && git add auth.js && git commit -m "Auth step 1"
echo "step2" >> auth.js && git add auth.js && git commit -m "Auth step 2"
echo "step3" >> auth.js && git add auth.js && git commit -m "Auth step 3"

# History shows 3 commits
git log --oneline

# Switch to main
git switch main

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

- Clean, concise history
- Easier to understand
- Easy to revert (one commit)
- Better for code review

### Disadvantages

- Loses detailed history
- Can't see individual steps
- Contributor information lost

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
git switch feature-branch

# Rebase onto main
git rebase main

# If conflicts, resolve them:
# 1. Fix conflicts
# 2. git add <files>
# 3. git rebase --continue

# Switch to main and merge (fast-forward)
git switch main
git merge feature-branch
```

### Example

```bash
# Create feature branch
git switch -c feature-rebase
echo "feature" > rebase-demo.txt
git add rebase-demo.txt
git commit -m "Add feature"

# Main branch moves ahead
git switch main
echo "main update" > main-update.txt
git add main-update.txt
git commit -m "Update main"

# Rebase feature onto main
git switch feature-rebase
git rebase main

# Now merge (will be fast-forward)
git switch main
git merge feature-rebase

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

- Linear, clean history
- Easier to follow
- No merge commits
- Clear chronological order

### Disadvantages

- Rewrites history (dangerous on shared branches)
- More complex conflicts
- Can confuse team members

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
git switch main
git rebase feature  # BAD if main is shared
```

---

## When to Use Each Merge Strategy

### Use Fast-Forward When:
- Main branch hasn't changed
- Simple linear history desired
- No need to preserve branch context

### Use Three-Way Merge When:
- Both branches have new commits
- Want to preserve branch history
- Working in team environment
- Default, safest option

### Use Squash Merge When:
- Feature has many small commits
- Want clean main branch history
- Individual commit history not important
- Final result more important than steps

### Use Rebase When:
- Working alone on feature branch
- Want linear history
- Before merging to clean up
- Keeping feature branch updated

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
git switch main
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
# "Merge branch 'feature'"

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
git init -b main conflict-demo
cd conflict-demo

# Create file on main
echo "Line 1" > file.txt
git add file.txt
git commit -m "Initial commit"

# Create feature branch
git switch -c feature

# Modify file in feature
echo "Line 2 from feature" >> file.txt
git add file.txt
git commit -m "Add line in feature"

# Switch to main and modify same file
git switch main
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
git config --global merge.tool vscode  # VS Code (check: git mergetool --tool-help)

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

# Lab 2: Four Ways to Integrate (75 min)

**Outcomes:** LO2.1 to LO2.5. For each task, **draw the commit graph first**, then compare it with `git log --oneline --graph --all`.

### Setup

```bash
git init -b main lab2
cd lab2
printf 'Soup\nPasta\n' > menu.txt
git add menu.txt
git commit -m "Add menu"
```

### Task 1: Fast-Forward

Create the branch `drinks`, add and commit `drinks.txt`, and merge it into `main`. How many commits does `main` have?

### Task 2: Three-Way Merge

Create `desserts` and commit `desserts.txt` there. Switch to `main` and commit `prices.txt`. Merge `desserts`. How many commits does `main` have now?

### Task 3: Conflict

Create `vegan` and change `Pasta` to `Vegan pasta`. On `main`, change `Pasta` to `Fresh pasta`. Merge `vegan`, so that the menu offers `Fresh vegan pasta`.

### Task 4: Rebase

Create `hours` and commit `hours.txt`. On `main`, commit `address.txt`. Rebase `hours` onto `main`, then merge it. Compare the ID of the `hours` commit before and after the rebase.

### Task 5: Decide

Which strategy would you choose, and why?

- a) A branch with 14 commits such as "wip" and "fix typo", implementing one feature.
- b) A long-lived branch that three colleagues share, which must receive the latest `main`.
- c) Your own unpublished branch with two clean commits, in a project that wants linear history.

<details>
<summary>Solutions</summary>

**Task 1**

```bash
git switch -c drinks
echo "Water" > drinks.txt
git add drinks.txt
git commit -m "Add drinks"
git switch main
git merge drinks                # Fast-forward
git rev-list --count main       # 2
```

`main` had not moved, so Git only moved the branch name. No merge commit was needed.

**Task 2**

```bash
git switch -c desserts
echo "Cake" > desserts.txt
git add desserts.txt
git commit -m "Add desserts"
git switch main
echo "Soup 5.00" > prices.txt
git add prices.txt
git commit -m "Add prices"
git merge desserts -m "Merge desserts"
git rev-list --count main       # 5
```

Two earlier commits, one on each side, and the merge commit make five.

**Task 3**

```bash
git switch -c vegan
printf 'Soup\nVegan pasta\n' > menu.txt
git commit -am "Offer vegan pasta"
git switch main
printf 'Soup\nFresh pasta\n' > menu.txt
git commit -am "Offer fresh pasta"
git merge vegan                 # CONFLICT
git diff                        # Shows both sides
printf 'Soup\nFresh vegan pasta\n' > menu.txt
git add menu.txt
git commit -m "Merge vegan, combine both pasta changes"
```

Both sides changed the same line since their common ancestor, so Git needs a decision. The result here matches neither side, which is normal: a resolution must satisfy the intention of both changes.

**Task 4**

```bash
git switch -c hours
echo "10-18" > hours.txt
git add hours.txt
git commit -m "Add opening hours"
git rev-parse --short HEAD      # ID before
git switch main
echo "Main Street 1" > address.txt
git add address.txt
git commit -m "Add address"
git switch hours
git rebase main
git rev-parse --short HEAD      # Different ID
git switch main
git merge hours                 # Fast-forward
```

The ID changes because the commit has a new parent. It is a new commit with the same change, which is why published commits should not be rebased.

**Task 5.** (a) Squash merge: the intermediate commits have no value, and one commit describes the feature. (b) Merge: rebasing would replace commits that colleagues already use. (c) Rebase, then fast-forward: nobody depends on the commits, and the history stays linear. Other answers are acceptable if they consider who uses the commits and what the history should show.

</details>

---

# Self-Assessment for Part 2

1. What is a branch, technically? Why is it cheap to create one?
2. When does `git merge` create a merge commit, and when does it not?
3. Two people change different lines, far apart, in the same file. Is there a conflict?
4. Git merges two branches without conflict. Is the result guaranteed to work?
5. You are in detached `HEAD` state with two new commits. How do you keep them?
6. State the golden rule of rebasing and the reason for it.
7. During a merge, what do the parts above and below `=======` represent? How does this differ during a rebase?
8. `git branch -d feature` refuses to delete the branch. What does this tell you, and what should you check?
9. You started a merge, and the conflicts are overwhelming. How do you return to the previous state?

<details>
<summary>Show answers</summary>

1. A movable name for one commit. Creating it writes one small reference and copies no files.
2. It creates one when both branches have commits that the other lacks, or when you use `--no-ff`. If the current branch is an ancestor of the other, Git fast-forwards.
3. Normally not. Git combines changes to separate regions. Changes to the same or directly adjacent lines conflict.
4. No. Git compares text, not meaning. If one branch renames a function while the other adds a call to the old name, the merge is clean but the program breaks. Run the tests after every merge.
5. Give them a name before you leave: `git switch -c keep-this`. If you have already switched away, find the commit in the reflog and run `git branch keep-this <id>`.
6. Do not rebase commits that others may have based work on. Rebasing creates replacement commits, so their history and yours diverge.
7. In a merge, the upper part (`HEAD`) is your current branch and the lower part the branch being merged. In a rebase, your commits are applied on top of the other branch. The upper part is therefore the branch you rebase **onto**, and the lower part is **your own** commit.
8. The branch has commits that are not in its upstream or your current branch. Check with `git log main..feature`. After a squash merge this is expected. Otherwise, `-D` could discard work.
9. `git merge --abort`.

</details>

## Sources and Further Reading

- Chacon and Straub (2014), [chapter 3, "Git Branching"](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)
- Git project, [gitworkflows](https://git-scm.com/docs/gitworkflows)
- [Learn Git Branching](https://learngitbranching.js.org), interactive exercises

Full details are in [REFERENCES.md](REFERENCES.md).

---

*Continue to [Part 3: Undoing Changes and Recovery](3-GUIDE-UNDOING-AND-RECOVERY.md)*
