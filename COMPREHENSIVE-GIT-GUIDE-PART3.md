# Complete Git Guide for Students - PART 3
## Advanced Local Operations and Remote Collaboration

---

# PART 3: ADVANCED OPERATIONS

---

# 11. Stashing

## What is Git Stash?

`git stash` temporarily saves your uncommitted changes (both staged and unstaged) and reverts your working directory to match the HEAD commit. You can then apply these changes later.

**Think of it as:** A clipboard for your changes.

## Why Use Stash?

**Common scenarios:**
- Need to switch branches but have uncommitted work
- Want to pull latest changes but have local modifications
- Need to work on urgent fix while in middle of feature
- Want to test something without current changes

## Basic Stashing

### Save Changes
```bash
# Stash all changes (staged and unstaged)
git stash


# Newer syntax (Git 2.16+)
git stash push -m "Work in progress on feature X"
```

### View Stashes
```bash
# List all stashes
git stash list

# Output:
# stash@{0}: WIP on main: abc1234 Commit message
# stash@{1}: On feature: def5678 Another message
```

### Apply Stash
```bash
# Apply most recent stash
git stash apply

# Apply specific stash
git stash apply stash@{1}

# Apply and remove from stash list
git stash pop

# Apply specific stash and remove
git stash pop stash@{1}
```

### Remove Stash
```bash
# Remove most recent stash
git stash drop

# Remove specific stash
git stash drop stash@{1}

# Remove all stashes
git stash clear
```

## Complete Stash Workflow Example

```bash
# Working on feature
git checkout feature-login
echo "login code" > login.js
git add login.js

# Urgent bug needs fixing!
# Stash current work
git stash save "WIP: Login feature"

# Switch to main and fix bug
git checkout main
echo "bug fix" > bugfix.js
git add bugfix.js
git commit -m "Fix critical bug"

# Return to feature work
git checkout feature-login

# Restore stashed changes
git stash pop

# Continue working
echo "more code" >> login.js
git add login.js
git commit -m "Complete login feature"
```

## Advanced Stashing

### Stash Specific Files
```bash
# Stash only specific files
git stash push -m "Stashing specific files" file1.txt file2.txt
```

### Stash Untracked Files
```bash
# Include untracked files
git stash -u
# or
git stash --include-untracked
```

### Stash Everything (Including Ignored)
```bash
# Include ignored files too
git stash -a
# or
git stash --all
```

### Stash Only Staged Changes
```bash
# Stash only staged changes, keep unstaged
git stash --staged
```

### Stash Only Unstaged Changes
```bash
# Stash unstaged, keep staged
git stash --keep-index
```

### Create Branch from Stash
```bash
# Create new branch with stashed changes
git stash branch new-branch-name

# Useful when stash has conflicts with current branch
```

## Viewing Stash Contents

### Show Stash Changes
```bash
# Show latest stash contents
git stash show

# Show with diff
git stash show -p

# Show specific stash
git stash show stash@{1} -p
```

### Interactive Stash Application
```bash
# Apply parts of stash interactively
git stash apply --index
```

## Handling Stash Conflicts

If applying stash causes conflicts:

```bash
# Try to apply stash
git stash pop

# If conflicts:
# 1. Resolve conflicts in files
nano conflicted-file.txt

# 2. Stage resolved files
git add conflicted-file.txt

# 3. Stash is not automatically dropped on conflict
# Drop it manually after resolving
git stash drop
```

## Practical Stash Examples

### Example 1: Quick Branch Switch
```bash
# Working on feature
vim code.js  # Make changes

# Need to switch to main
git stash

# Switch branch
git checkout main

# Do work on main
# ...

# Return to feature
git checkout feature
git stash pop
```

### Example 2: Test Without Changes
```bash
# Have local changes
git stash

# Test clean code
./run-tests.sh

# Restore changes
git stash pop
```

### Example 3: Pull Latest Changes
```bash
# Have local uncommitted changes
git stash

# Pull latest from remote
git pull origin main

# Restore changes on top of updates
git stash pop
```

## Best Practices

✅ **DO:**
- Use descriptive messages
- Apply stash soon (don't accumulate many)
- Use `pop` to apply and remove
- Review stash contents before applying

❌ **DON'T:**
- Let stashes accumulate
- Forget what's in stashes
- Use as alternative to committing
- Stash for long-term storage

---

# 12. Resetting and Reverting

## Understanding Reset vs Revert

Both `git reset` and `git revert` help you undo changes in Git, but they work in fundamentally different ways. Choosing the right one is crucial to avoid problems in collaborative projects.

### Quick Comparison Table

| Command | What it does | Safe for shared branches? | Preserves history? | When to use |
|---------|--------------|---------------------------|-------------------|-------------|
| `git reset` | Moves HEAD pointer backward, rewrites history | ❌ No | ❌ No | Local commits only |
| `git revert` | Creates new commit that undoes changes | ✅ Yes | ✅ Yes | Pushed/shared commits |

### The Key Difference

**Think of it this way:**
- **`git reset`** is like using an eraser - it removes commits from history as if they never happened
- **`git revert`** is like using correction fluid - it keeps the mistake visible but adds a fix on top

### Visual Comparison

**Original State:**
```
A → B → C → D ← HEAD (main)
```

**After `git reset --hard B`:**
```
A → B ← HEAD (main)
    (C and D are gone from history!)
```

**After `git revert D` then `git revert C`:**
```
A → B → C → D → D' → C' ← HEAD (main)
    (C' undoes C, D' undoes D, history preserved)
```

### Why the Distinction Matters

**The Golden Rule:**
> Never rewrite history that has been pushed to a shared repository!

When you push commits, other developers may have based their work on them. Using `git reset` removes those commits, creating conflicts and confusion for your team.

**Scenario:**
1. You push commits A → B → C
2. Teammate pulls and creates commit D based on C
3. You reset to B (removing C)
4. Teammate tries to push - Git shows confusing conflicts
5. Team's history is now broken 😱

**Solution:** Use `git revert` instead, which safely adds new commits without breaking anyone's work.

## Git Reset

`git reset` moves HEAD to a different commit and optionally changes staging area and working directory.

### Three Types of Reset

```bash
# Soft: Move HEAD only, keep changes staged
git reset --soft commit-hash

# Mixed (default): Move HEAD, unstage changes
git reset commit-hash
# or
git reset --mixed commit-hash

# Hard: Move HEAD, discard all changes
git reset --hard commit-hash
```

### Visual Representation

**Starting point:**
```
A → B → C ← HEAD
```

**After `git reset --soft B`:**
```
A → B ← HEAD
    C (changes staged)
```

**After `git reset --mixed B`:**
```
A → B ← HEAD
    C (changes unstaged)
```

**After `git reset --hard B`:**
```
A → B ← HEAD
    C (changes discarded!)
```

### Common Reset Scenarios

#### Undo Last Commit (Keep Changes)
```bash
# Keep changes staged
git reset --soft HEAD~1

# Keep changes unstaged
git reset HEAD~1
```

#### Undo Multiple Commits
```bash
# Undo last 3 commits
git reset HEAD~3
```

#### Discard All Changes
```bash
# ⚠️ Warning: This is permanent!
git reset --hard HEAD
```

#### Reset to Specific Commit
```bash
# Reset to specific commit
git reset --hard abc1234
```

### Reset Examples

**Example 1: Fix Commit Message**
```bash
# Made commit with typo
git commit -m "Add faeture"  # Oops!

# Reset keeping changes
git reset --soft HEAD~1

# Commit again with correct message
git commit -m "Add feature"
```

**Example 2: Uncommit Multiple Changes**
```bash
# Accidentally committed too much
git log --oneline
# Shows last 3 commits should be one

# Reset but keep changes
git reset HEAD~3

# Review changes
git diff

# Commit properly
git add relevant-files.txt
git commit -m "Proper commit"
```

**Example 3: Start Over**
```bash
# Current work is a mess
git status

# Discard everything and start fresh
git reset --hard HEAD

# Working directory is clean
```

### ⚠️ Dangers of Reset

**Never reset commits that have been pushed to shared branches!**

❌ **Bad:**
```bash
git push
# Later...
git reset --hard HEAD~1  # Removes pushed commit
git push # Will fail!
```

✅ **Good:**
```bash
git reset --hard HEAD~1  # Only on local commits
```

## Git Revert

`git revert` creates a new commit that undoes changes from a previous commit. It's the safe way to undo pushed commits.

### Basic Revert

```bash
# Revert last commit
git revert HEAD

# Revert specific commit
git revert abc1234

# Revert without committing (for editing)
git revert -n commit-hash
# or
git revert --no-commit commit-hash
```

### Visual Representation

**Starting point:**
```
A → B → C ← HEAD
```

**After `git revert B`:**
```
A → B → C → D ← HEAD
```

Commit D contains the opposite of changes in B.

### Revert Examples

**Example 1: Undo Last Commit**
```bash
# Last commit broke something
git log --oneline
# abc1234 Broken commit

# Revert it
git revert HEAD

# Git opens editor for commit message
# Default: "Revert 'Broken commit'"

# Push the revert
git push
```

**Example 2: Revert Specific Commit**
```bash
# Find problematic commit
git log --oneline
# def5678 Bad commit

# Revert it
git revert def5678

# Commit created automatically
git log --oneline
# Now shows revert commit
```

**Example 3: Revert Multiple Commits**
```bash
# Revert last 3 commits
git revert HEAD~2..HEAD

# Or one at a time
git revert HEAD
git revert HEAD~1
git revert HEAD~2
```

**Example 4: Revert Merge Commit**
```bash
# Revert a merge
git revert -m 1 merge-commit-hash

# -m 1 specifies which parent to revert to
```

## Reset vs Revert: When to Use What

### Use Reset When:
- ✅ Working on local commits
- ✅ Commits not pushed yet
- ✅ Want to clean up local history
- ✅ Need to uncommit changes

### Use Revert When:
- ✅ Commits already pushed
- ✅ Working on shared branch
- ✅ Want to preserve history
- ✅ Need audit trail of changes

## Recovering from Mistakes

### Undoing Reset
```bash
# Reset too far?
# Use reflog to find lost commit
git reflog

# Find the commit you want
# Reset to it
git reset --hard abc1234
```

### Undoing Revert
```bash
# Reverted by mistake?
# Revert the revert!
git revert <revert-commit-hash>
```

---

# 13. Git Reflog

## What is Reflog?

`git reflog` (reference log) is a record of all movements of HEAD in your repository. It's like a safety net that tracks every commit, reset, checkout, and rebase.

**Think of it as:** Your Git time machine.

## Why Reflog is Your Safety Net

Imagine this scenario: You're working on a feature, you run `git reset --hard HEAD~5` to undo some commits, and suddenly realize you just deleted important work. You panic. Your commits are gone from `git log`. Are they lost forever?

**This is where reflog saves you.**

Even though those commits disappeared from your branch history, reflog still has a record of them because it tracked when you created those commits. You can use reflog to find the commit hashes and restore your work.

Reflog is particularly valuable because it:

- **Records ALL HEAD movements** - Every time you commit, checkout, reset, rebase, or merge, reflog logs it
- **Survives dangerous operations** - Even if you reset or rebase, reflog remembers where you were
- **Helps recover "lost" commits** - Commits that disappear from `git log` are still in reflog
- **Acts as your personal undo history** - Like a browser's back button for Git operations

**⚠️ CRITICAL:** Reflog is **local only** - not pushed to remote repositories! Each developer has their own reflog tracking their own actions.

## Reflog vs Git Log: Understanding the Difference

Many students confuse `git reflog` with `git log`. While both show commit information, they serve very different purposes.

### Key Differences

| Feature | `git log` | `git reflog` |
|---------|-----------|--------------|
| **Shows** | All commits in branch history | Your local HEAD movements |
| **Purpose** | View project history | Track your actions |
| **Scope** | Everyone's commits | Only your actions |
| **Includes** | Every commit in the branch | Only commits you interacted with |
| **Pushed to remote?** | ✅ Yes (commits are shared) | ❌ No (local only) |

### Real Example

Let's look at a real scenario where you cloned a repository and made some commits:

**Git Log Output:**
```bash
$ git log --oneline
27a9e88 (HEAD -> main) Clarified difference between reset and revert
4f5886c Clarified stash syntax for git stash push
b13ef5f Initial commit - added exercise files
1188833 Initial commit
```
**What it shows:** All 4 commits in the branch history, including commits created by others before you cloned.

**Git Reflog Output:**
```bash
$ git reflog
27a9e88 HEAD@{0}: commit: Clarified difference between reset and revert
4f5886c HEAD@{1}: commit: Clarified stash syntax for git stash push
b13ef5f HEAD@{2}: clone: from https://github.com/derekmizak/git-introduction-guide.git
```
**What it shows:** Only 3 entries - the actions YOU performed:
1. Cloned the repo (HEAD moved to b13ef5f)
2. Made your first commit (HEAD moved to 4f5886c)
3. Made your second commit (HEAD moved to 27a9e88)

### Why Isn't Commit `1188833` in Reflog?

Commit `1188833` exists in `git log` but NOT in your reflog because:
- It was created by someone else before you cloned
- When you cloned, your HEAD jumped directly to `b13ef5f`
- You never personally moved HEAD to commit `1188833`
- Reflog only tracks **your** HEAD movements

### When to Use Each

**Use `git log` when:**
- ✅ Viewing project history
- ✅ Finding who made what changes
- ✅ Reviewing all commits in a branch
- ✅ Understanding the project timeline

**Use `git reflog` when:**
- ✅ You made a mistake (reset too far, deleted branch, etc.)
- ✅ Need to recover "lost" commits
- ✅ Want to see your recent actions
- ✅ Debugging what you did locally

### Complete Comparison Example

```bash
# View project history (everyone's work)
git log --oneline
# Shows: All commits ever made on this branch

# View your actions (just you)
git reflog
# Shows: Only HEAD movements you performed

# Example: After you checkout an old commit
git checkout 1188833

# Now reflog updates!
git reflog
# 1188833 HEAD@{0}: checkout: moving from main to 1188833
# 27a9e88 HEAD@{1}: commit: Clarified difference...
# ... rest of your history

# But git log stays the same
git log --oneline
# Still shows all commits in order
```

### Think of It This Way

- **`git log`** = The complete history book of the project (everyone's story)
- **`git reflog`** = Your personal diary of actions (your story)

Both are important, but they serve different purposes. You use `git log` to understand the project, and `git reflog` to recover from your mistakes.

## Viewing Reflog

```bash
# View reflog
git reflog

# Output:
# abc1234 HEAD@{0}: commit: Latest commit
# def5678 HEAD@{1}: commit: Previous commit
# ghi9012 HEAD@{2}: reset: moving to HEAD~1
# jkl3456 HEAD@{3}: commit: Even older commit
```

### Detailed Reflog
```bash
# Show with more details
git reflog show

# Reflog for specific branch
git reflog show branch-name

# Show last N entries
git reflog -10
```

## Understanding Reflog Entries

Each line in reflog tells a story about what you did. Let's decode what each part means:

```bash
abc1234 HEAD@{0}: commit: Latest commit
```

Breaking this down:
- **`abc1234`** - The commit hash (where HEAD ended up after this action)
- **`HEAD@{0}`** - Position in reflog history (0 is most recent, numbers increase going back in time)
- **`commit:`** - The action that happened (commit, reset, checkout, rebase, merge, etc.)
- **`Latest commit`** - Description of what happened

**Reading reflog like a timeline:**
- `HEAD@{0}` = What you just did
- `HEAD@{1}` = What you did before that
- `HEAD@{2}` = What you did before that
- And so on...

This chronological record is what makes reflog so powerful for recovery - you can always "rewind" to any previous state.

## Using Reflog for Recovery

Now let's see reflog in action. These are real-world scenarios where reflog saves the day.

### Scenario 1: "I Accidentally Reset Too Far!"

**The Situation:**
You meant to undo one commit with `git reset --hard HEAD~1`, but you accidentally typed `HEAD~3` and lost three commits worth of work. Panic sets in - that was hours of coding!

**The Solution:**
Reflog to the rescue! Even though the commits are gone from your branch, reflog tracked when you created them.

```bash
# The mistake - you reset too far
git reset --hard HEAD~3

# Oh no! Check what's in the log now
git log --oneline
# The 3 commits are GONE!

# Don't panic - check reflog
git reflog

# You'll see something like:
# ghi9012 HEAD@{0}: reset: moving to HEAD~3
# abc1234 HEAD@{1}: commit: Add user authentication  ← Your lost commit!
# def5678 HEAD@{2}: commit: Update login UI
# jkl3456 HEAD@{3}: commit: Fix validation bug

# Recover by resetting to where you were
git reset --hard HEAD@{1}
# or use the specific hash
git reset --hard abc1234

# Verify - commits are back!
git log --oneline
# All three commits restored!
```

**What happened:**
- The reset operation was recorded in reflog at `HEAD@{0}`
- Your previous commit (before the reset) was at `HEAD@{1}`
- By resetting to `HEAD@{1}`, you "undid the undo"

### Scenario 2: "I Deleted the Wrong Branch!"

**The Situation:**
You were cleaning up old branches and ran `git branch -D feature-login`, but then realized that branch wasn't merged yet! All your work is gone... or is it?

**The Solution:**
The branch name is gone, but reflog still knows where that branch was pointing.

```bash
# The mistake - deleted unmerged branch
git branch -D feature-login
# Deleted branch feature-login (was abc1234).

# Panic! That wasn't merged!
git branch
# Branch is gone from the list

# Check reflog for recent activity
git reflog

# Look for the last time you were on that branch:
# abc1234 HEAD@{2}: commit: Complete login feature
# def5678 HEAD@{3}: checkout: moving from main to feature-login

# Recreate the branch at that commit
git branch feature-login abc1234

# Or checkout and recreate in one step
git checkout -b feature-login abc1234

# Your branch is back with all commits intact!
git log feature-login --oneline
```

**Pro tip:** The commit hash shown when you deleted the branch (`was abc1234`) is also a clue for recovery!

### Scenario 3: "My Rebase Went Horribly Wrong!"

**The Situation:**
You tried to rebase your feature branch onto main, but merge conflicts got messy, you made mistakes resolving them, and now your branch is in a broken state. You wish you could just go back to before the rebase started.

**The Solution:**
Reflog tracks the state before rebase started. You can "time travel" back to that point.

```bash
# Attempted rebase that went wrong
git rebase main
# Lots of conflicts... resolved incorrectly... now everything is broken

# You want to abort and start over
# But you already ran 'git rebase --continue' so you can't abort

# Check reflog to find pre-rebase state
git reflog

# Look for the rebase entry:
# abc1234 HEAD@{0}: rebase finished: refs/heads/feature onto main
# def5678 HEAD@{5}: rebase: starting
# ghi9012 HEAD@{6}: commit: Last commit before rebase ← Go back here!

# Reset to before rebase started
git reset --hard HEAD@{6}
# or
git reset --hard ghi9012

# Branch is now exactly as it was before the rebase
# You can try again or take a different approach
```

**What this teaches:**
Every major operation (rebase, merge, reset) creates reflog entries showing the before and after states. You can always go back to "before."

## Complete Step-by-Step Recovery Example

Let's walk through a complete example from start to finish. This shows the entire workflow of making a mistake and using reflog to recover.

```bash
# ===== Setup =====
# Create some commits
echo "file1" > file1.txt
git add file1.txt
git commit -m "Commit 1"

echo "file2" > file2.txt
git add file2.txt
git commit -m "Commit 2"

echo "file3" > file3.txt
git add file3.txt
git commit -m "Commit 3"

# ===== Mistake =====
# Accidentally reset hard
git reset --hard HEAD~3

# ===== Recovery =====
# Check reflog
git reflog

# Output might show:
# ghi9012 HEAD@{0}: reset: moving to HEAD~3
# abc1234 HEAD@{1}: commit: Commit 3  ← Want this back!
# def5678 HEAD@{2}: commit: Commit 2
# jkl3456 HEAD@{3}: commit: Commit 1

# Recover
git reset --hard HEAD@{1}
# or
git reset --hard abc1234

# Verify recovery
git log --oneline
# All commits back!
```

## Reflog Time-Based References

Sometimes you don't remember the exact reflog position number, but you do remember roughly *when* things went wrong. Git reflog supports time-based references that let you go back to specific points in time.

**Real-world scenario:** "I know my code was working fine when I left for lunch an hour ago. What changed since then?"

```bash
# Go back to where HEAD was 1 hour ago
git reset --hard HEAD@{1.hour.ago}

# Other time-based references:
# - 5 minutes ago
git reset --hard HEAD@{5.minutes.ago}

# - Yesterday
git reset --hard HEAD@{yesterday}

# - Last week
git reset --hard HEAD@{1.week.ago}

# - Specific date and time
git reset --hard HEAD@{"2024-01-15 14:30:00"}
```

**How it works:**
Git looks through your reflog timestamps and finds the entry closest to the time you specified. This is incredibly useful when you remember "when" but not "which commit."

**Example use case:**
```bash
# Check what you did in the last hour
git reflog --since="1.hour.ago"

# See where you were this morning
git diff HEAD@{8.hours.ago} HEAD

# Recover to yesterday's state
git reset --hard HEAD@{yesterday}
```

## Reflog Expiration

While reflog is a powerful safety net, it doesn't keep records forever. Git automatically cleans up old reflog entries to prevent your repository from growing indefinitely.

**Why entries expire:**
Reflog is meant as a short-term safety net for recent mistakes, not a permanent backup system. If you need long-term history, use commits and branches.

**Default expiration times:**
- **90 days** for reachable commits (commits still in your branch history)
- **30 days** for unreachable commits (commits deleted by reset, rebase, etc.)

**What this means for you:**
If you accidentally delete commits with `git reset --hard`, you have about 30 days to recover them using reflog. After that, Git's garbage collection may permanently remove them.

### Configure Expiration
```bash
# Set expiration time
git config gc.reflogExpire 120.days
git config gc.reflogExpireUnreachable 60.days

# Never expire
git config gc.reflogExpire never
```

### Manual Cleanup
```bash
# Clean up old reflog entries
git reflog expire --expire=30.days --all

# Force garbage collection
git gc
```

## Practical Reflog Commands

### Find Specific Action
```bash
# Find all resets
git reflog | grep reset

# Find all checkouts
git reflog | grep checkout

# Find all commits
git reflog | grep commit
```

### Compare Reflog States
```bash
# See what changed between two reflog states
git diff HEAD@{5} HEAD@{0}
```

## Reflog Best Practices

✅ **DO:**
- Check reflog before panicking
- Use for recovery operations
- Reference by time when appropriate
- Keep reflog for safety

❌ **DON'T:**
- Rely on it forever (it expires)
- Use as replacement for backups
- Expect it to be pushed to remote
- Manually edit reflog

## When Reflog Can't Help

As powerful as reflog is, it has limitations. Understanding what reflog *cannot* recover is just as important as knowing what it can.

### What Reflog Cannot Save

**1. Uncommitted changes that were discarded**
```bash
# You made changes but didn't commit
vim myfile.txt  # Added new code

# Then discarded them
git checkout -- myfile.txt  # Changes are GONE forever

# Reflog can't help because there was no commit
git reflog  # Won't show uncommitted work
```

**2. Stashes that were cleared**
```bash
git stash  # Save changes
git stash clear  # Delete all stashes

# Reflog doesn't track stash operations
# Those changes are lost
```

**3. Changes never tracked by Git**
```bash
# Created new file but never added it
echo "code" > newfile.txt

# Then deleted it outside Git
rm newfile.txt

# Git never knew about it, reflog can't help
```

**4. Files deleted using OS commands (not Git)**
```bash
# Delete file using system command
rm important-file.txt

# If it was committed, you can recover from commit history
git checkout HEAD -- important-file.txt

# But if it wasn't committed, it's gone
```

### The Golden Rule

> **Commit early, commit often!**

Reflog can only recover what Git knows about. Once you `git commit`, your work is in Git's database and recoverable through reflog (for at least 30 days). Before you commit, your work is vulnerable.

**Best practice workflow:**
```bash
# Made progress? Commit it!
git add .
git commit -m "WIP: Working on feature"

# Even if it's not perfect, it's now in reflog
# You can always amend or reset later
```

**Think of commits as save points in a video game.** You can't go back to a save point you never created!

## Reflog Quick Reference Summary

**What is reflog?**
- Your local record of all HEAD movements
- A safety net for recovering from mistakes
- Local only (not pushed to remotes)

**When to use it:**
- ✅ After accidentally resetting too far
- ✅ After deleting a branch by mistake
- ✅ After a rebase or merge goes wrong
- ✅ When you need to undo any Git operation

**How to use it:**
```bash
# View your reflog
git reflog

# Recover by resetting to a previous state
git reset --hard HEAD@{N}  # N = reflog position
git reset --hard abc1234   # or use commit hash

# Time-based recovery
git reset --hard HEAD@{1.hour.ago}
```

**Remember:**
- Reflog tracks YOUR actions, not everyone's commits
- Entries expire after 30-90 days
- Only committed work can be recovered
- When in doubt, commit first!

---

# 14. Navigation Through History

## Relative Commit References

Git provides several ways to reference commits relative to each other.

### Using ~ (Tilde)

```bash
# One commit before HEAD
HEAD~1
# or simply
HEAD~

# Two commits before HEAD
HEAD~2

# Three commits before HEAD
HEAD~3

# N commits before HEAD
HEAD~N
```

### Using ^ (Caret)

```bash
# First parent of HEAD
HEAD^
# Same as HEAD~1

# First parent's first parent
HEAD^^
# Same as HEAD~2

# For merge commits (multiple parents):
# First parent
HEAD^1

# Second parent
HEAD^2
```

### Combining ~ and ^

```bash
# Second parent of HEAD's parent
HEAD~1^2

# Complex navigation
HEAD~3^2~2
```

## Commit Ranges

### Two-Dot Range
```bash
# Commits in branch-B but not in branch-A
git log branch-A..branch-B

# Commits in current branch not in main
git log main..HEAD

# Show differences
git diff main..feature
```

### Three-Dot Range
```bash
# Commits in either branch but not both
git log branch-A...branch-B

# Symmetric difference
git diff main...feature
```

## Navigation Commands

### Checkout Specific Commit
```bash
# Go to specific commit
git checkout abc1234

# Go back 3 commits
git checkout HEAD~3

# Return to branch
git checkout main
```

### Show Commit Details
```bash
# Show specific commit
git show HEAD~2

# Show file from specific commit
git show HEAD~2:file.txt

# Show commit stats
git show --stat HEAD~1
```

### Diff Between Commits
```bash
# Compare two commits
git diff HEAD~3 HEAD

# Compare commit with current
git diff HEAD~2

# Compare branches
git diff main feature
```

## Finding Commits

### By Content
```bash
# Find when text was added/removed
git log -S "function_name"

# With regex
git log -G "regex_pattern"

# Show changes
git log -S "function_name" -p
```

### By File
```bash
# Commits affecting file
git log -- file.txt

# Follow renames
git log --follow -- file.txt

# Show changes
git log -p -- file.txt
```

### By Date Range
```bash
# Specific date range
git log --since="2024-01-01" --until="2024-12-31"

# Relative dates
git log --since="2 weeks ago"
git log --after="1 month ago"
```

### By Author
```bash
# Specific author
git log --author="John Doe"

# Pattern matching
git log --author="John"
```

## Git Bisect: Finding Bugs

`git bisect` uses binary search to find which commit introduced a bug.

### Bisect Workflow

```bash
# Start bisect
git bisect start

# Mark current commit as bad
git bisect bad

# Mark known good commit
git bisect good abc1234

# Git checks out middle commit
# Test it

# If bad
git bisect bad

# If good
git bisect good

# Repeat until Git finds the culprit

# End bisect
git bisect reset
```

### Complete Bisect Example

```bash
# Bug exists now but not in v1.0
git bisect start
git bisect bad HEAD
git bisect good v1.0

# Git: "Bisecting: 15 revisions left to test"

# Test current code
./run-tests.sh

# If tests fail
git bisect bad

# Git checks out another commit
# Test again
./run-tests.sh

# If tests pass
git bisect good

# Continue until:
# "abc1234 is the first bad commit"

# Done!
git bisect reset
```

### Automated Bisect

```bash
# Let Git run tests automatically
git bisect start HEAD v1.0
git bisect run ./test-script.sh

# Script must:
# - Exit 0 for good commit
# - Exit 1-127 (except 125) for bad commit
# - Exit 125 to skip commit
```

## Viewing File History

### File Through Time
```bash
# View file at different points
git show HEAD~5:path/to/file.txt

# View file in different branch
git show feature:path/to/file.txt

# Compare file across commits
git diff HEAD~3:file.txt HEAD:file.txt
```

### Blame (Who Changed What)
```bash
# See who last modified each line
git blame file.txt

# With line numbers
git blame -L 10,20 file.txt

# Ignore whitespace changes
git blame -w file.txt

# Show original commit for each line
git blame -C file.txt
```

## Practical Navigation Examples

### Example 1: Code Archaeology
```bash
# When was this function added?
git log -S "myFunction" --oneline

# What changed?
git show abc1234

# Who wrote it?
git show abc1234 --format="%an %ae"
```

### Example 2: Find Bug Introduction
```bash
# Bug exists now
./test.sh  # Fails

# Worked at v2.0
git checkout v2.0
./test.sh  # Passes

# Use bisect
git checkout main
git bisect start
git bisect bad
git bisect good v2.0
git bisect run ./test.sh
```

### Example 3: Review Recent Changes
```bash
# What changed in last week?
git log --since="1 week ago" --oneline

# Who worked on it?
git log --since="1 week ago" --format="%an" | sort -u

# What files changed?
git log --since="1 week ago" --name-only
```

---

*Continue to Part 4 for Remote Repositories and Collaboration*
