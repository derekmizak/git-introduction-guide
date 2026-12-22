# Complete Git Guide for Students - PART 3
## Undoing Changes and Recovery

---

# PART 3: UNDOING CHANGES AND RECOVERY

**Before you start:** complete Parts 1 and 2. Sections 15 and 16 use remotes, so read sections 17 to 19 of [Part 4](4-GUIDE-REMOTES-AND-COLLABORATION.md) first.

## Learning Outcomes

After completing this part you will be able to:

- **LO3.1** Set work aside with `git stash` and restore it safely.
- **LO3.2** Choose between `restore`, `reset` and `revert`, and justify the choice.
- **LO3.3** Recover commits and branches with the reflog, and state what cannot be recovered.
- **LO3.4** Address any commit with relative references and ranges.
- **LO3.5** Locate the commit that introduced a fault with `git bisect`.
- **LO3.6** Reconcile diverged branches and correct an accidental push.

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
git switch feature-login
echo "login code" > login.js
git add login.js

# Urgent bug needs fixing!
# Stash current work
git stash push -m "WIP: Login feature"

# Switch to main and fix bug
git switch main
echo "bug fix" > bugfix.js
git add bugfix.js
git commit -m "Fix critical bug"

# Return to feature work
git switch feature-login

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
# Stash only staged changes, keep unstaged (Git 2.35+)
git stash --staged
```

### Stash and Keep Staged Changes in Place
```bash
# Stash everything, but leave staged changes in the working directory
git stash --keep-index
```

**Note:** The stash still contains the staged changes as well as the unstaged ones. The option is useful for testing exactly what you are about to commit.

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

### Restore the Staged State
```bash
# Also restore which changes were staged
# (without --index, modified files come back unstaged)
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
git switch main

# Do work on main
# ...

# Return to feature
git switch feature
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

**DO:**
- Use descriptive messages
- Apply stash soon (don't accumulate many)
- Use `pop` to apply and remove
- Review stash contents before applying

**DON'T:**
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
| `git reset` | Moves HEAD pointer backward, rewrites history | No | No | Local commits only |
| `git revert` | Creates new commit that undoes changes | Yes | Yes | Pushed/shared commits |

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
5. Team's history is now broken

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

**Bad:**
```bash
git push
# Later...
git reset --hard HEAD~1  # Removes pushed commit
git push # Will fail!
```

**Good:**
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
# Revert last 3 commits (the start of the range is excluded)
git revert HEAD~3..HEAD

# Or list them, newest first, in ONE command
git revert HEAD HEAD~1 HEAD~2
```

**Note:** Do not run `git revert HEAD`, then `git revert HEAD~1`, as separate commands. Each revert adds a commit, so `HEAD~1` no longer means the commit you intended.

**Example 4: Revert Merge Commit**
```bash
# Revert a merge
git revert -m 1 merge-commit-hash

# -m 1 specifies which parent to revert to
```

## Reset vs Revert: When to Use What

### Use Reset When:
- Working on local commits
- Commits not pushed yet
- Want to clean up local history
- Need to uncommit changes

### Use Revert When:
- Commits already pushed
- Working on shared branch
- Want to preserve history
- Need audit trail of changes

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
| **Pushed to remote?** | Yes (commits are shared) | No (local only) |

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
- Viewing project history
- Finding who made what changes
- Reviewing all commits in a branch
- Understanding the project timeline

**Use `git reflog` when:**
- You made a mistake (reset too far, deleted branch, etc.)
- Need to recover "lost" commits
- Want to see your recent actions
- Debugging what you did locally

### Complete Comparison Example

```bash
# View project history (everyone's work)
git log --oneline
# Shows: All commits ever made on this branch

# View your actions (just you)
git reflog
# Shows: Only HEAD movements you performed

# Example: After you checkout an old commit
git switch --detach 1188833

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
git switch -c feature-login abc1234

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
# abc1234 HEAD@{0}: rebase (finish): returning to refs/heads/feature
# abc1234 HEAD@{1}: rebase (pick): Your last commit
# ...
# def5678 HEAD@{5}: rebase (start): checkout main
# fed9012 HEAD@{6}: commit: Last commit before rebase ← Go back here!

# Reset to before rebase started
git reset --hard HEAD@{6}
# or
git reset --hard fed9012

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
Git looks through your reflog timestamps and finds where HEAD pointed at the time you specified. If the reflog does not go back that far, Git warns you and uses the oldest entry. `git reset --hard` also discards uncommitted changes, so inspect the target with `git show` first. This is incredibly useful when you remember "when" but not "which commit."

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

**DO:**
- Check reflog before panicking
- Use for recovery operations
- Reference by time when appropriate
- Keep reflog for safety

**DON'T:**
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
git restore myfile.txt  # Changes are GONE forever

# Reflog can't help because there was no commit
git reflog  # Won't show uncommitted work
```

**2. Stashes that were dropped or cleared**
```bash
git stash  # Save changes
git stash clear  # Delete all stashes

# The stash list is itself a reflog (of refs/stash), and clearing deletes it.
# The commits remain until garbage collection, so you may still find them:
git fsck --no-reflogs --unreachable | grep commit

# Inspect a candidate, then restore it
git stash apply <commit-hash>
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
git restore important-file.txt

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
- After accidentally resetting too far
- After deleting a branch by mistake
- After a rebase or merge goes wrong
- When you need to undo any Git operation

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

# With git diff, three dots mean something different:
# changes on feature since its common ancestor with main
git diff main...feature
```

## Navigation Commands

### Checkout Specific Commit
```bash
# Go to specific commit
git switch --detach abc1234

# Go back 3 commits
git switch --detach HEAD~3

# Return to branch
git switch main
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
# (Git 2.55 and later print: first 'bad' commit)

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

# Only lines 10 to 20
git blame -L 10,20 file.txt

# Ignore whitespace changes
git blame -w file.txt

# Detect lines moved or copied from other files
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
git switch --detach v2.0
./test.sh  # Passes

# Use bisect
git switch main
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

# 15. Handling Diverged Branches

## What Are Diverged Branches?

Branches diverge when both your local branch and the remote branch have new commits that the other doesn't have. This commonly happens when:
- You make local commits while someone else pushes to the remote
- Multiple people work on the same branch
- You continue working without pulling latest changes

**Visual representation:**
```
Remote (origin/main):  A → B → C → D
                                    ↑ (teammate's commit)
Local (main):          A → B → C → E
                                    ↑ (your commit)
```

Both branches have moved forward from commit C, but in different directions. This is called **divergence**.

## Understanding Fetch vs Pull

Before we solve divergence, let's understand two key commands:

### Git Fetch

`git fetch` downloads commits from remote but **doesn't** change your working directory or current branch.

```bash
# Download latest from remote
git fetch origin

# Now you can inspect what changed
git log origin/main

# Your local branch is unchanged
git log main
```

**Think of it as:** "Check what's new on the remote without touching my work."

### Git Pull

`git pull` is actually two commands in one:
```
git pull = git fetch + git merge
```

It downloads remote changes AND merges them into your current branch.

**Note:** If the branches have diverged, Git 2.33+ refuses to guess. A plain `git pull` stops with "Need to specify how to reconcile divergent branches" until you pass `--no-rebase`, `--rebase` or `--ff-only`, or configure a default (see Setting Default Pull Strategy below).

```bash
# Pull latest changes
git pull origin main

# Equivalent to:
git fetch origin
git merge origin/main
```

## Scenario: Your Branch Has Diverged

**The Situation:**
You've been working on `main` locally, making commits. Meanwhile, your teammate pushed their commits to the remote. Now you want to push, but Git says:

```bash
$ git push
To https://github.com/user/repo.git
 ! [rejected]        main -> main (non-fast-forward)
error: failed to push some refs
hint: Updates were rejected because the tip of your current branch is behind
hint: its remote counterpart. Integrate the remote changes before pushing again.
```

**What happened:** Your branches have diverged!

## Solution 1: Git Pull (Merge Strategy)

The safest approach creates a merge commit.

```bash
# Pull with merge
git pull --no-rebase origin main
```

**What happens:**
```
Before pull:
Remote: A → B → C → D
Local:  A → B → C → E

After pull:
Local:  A → B → C → E → M (merge commit)
                 ↘     ↗
                    D
```

**Complete example:**
```bash
# You're working on main
git switch main

# Make some commits
echo "feature code" > feature.js
git add feature.js
git commit -m "Add feature"

# Try to push
git push origin main
# ERROR: rejected! (branch diverged)

# Solution: Pull with merge
git pull --no-rebase origin main

# Git opens editor for merge commit message
# Default: "Merge branch 'main' of https://github.com/..."
# Save and close

# Now you can push
git push origin main
# Success!
```

**Pros:**
- Preserves exact history
- Shows when integration happened
- Safe - easy to understand what happened

**Cons:**
- Creates extra merge commits
- History can get cluttered with merges
- Graph looks more complex

## Solution 2: Git Pull --rebase (Rebase Strategy)

Rebase rewrites your commits on top of the remote commits, creating a linear history.

```bash
# Pull with rebase
git pull --rebase origin main
```

**What happens:**
```
Before pull:
Remote: A → B → C → D
Local:  A → B → C → E

After pull --rebase:
Both:   A → B → C → D → E'
                        ↑ (your commit, replayed on top)
```

**Complete example:**
```bash
# You're working on main
git switch main

# Make commits
echo "new feature" > file.js
git add file.js
git commit -m "Add new feature"

# Try to push
git push origin main
# ERROR: rejected! (branch diverged)

# Solution: Pull with rebase
git pull --rebase origin main

# Your commits are replayed on top
# If conflicts occur, resolve them:
# 1. Fix conflicts in files
# 2. git add conflicted-files
# 3. git rebase --continue

# Now push
git push origin main
# Success! Linear history maintained
```

**Pros:**
- Clean, linear history
- No merge commits
- Easier to read history

**Cons:**
- Rewrites commit history
- Can be confusing for beginners
- Conflict resolution can be trickier

## Git Fetch + Manual Integration

For more control, fetch first and then decide what to do.

```bash
# Fetch changes without merging
git fetch origin

# Check what changed
git log origin/main

# See the divergence
git log --oneline --graph --all

# Option 1: Merge
git merge origin/main

# Option 2: Rebase
git rebase origin/main
```

**This workflow is best when:**
- You want to inspect changes before integrating
- You need to decide between merge and rebase
- You're working on complex features

**Complete example:**
```bash
# Fetch latest
git fetch origin

# Compare your branch with remote
git log main..origin/main
# Shows commits on remote you don't have

git log origin/main..main
# Shows commits you have that remote doesn't

# Visualize the divergence
git log --oneline --graph main origin/main

# Output might show:
# * e1f2g3h (origin/main) Teammate's commit
# | * a4b5c6d (HEAD -> main) Your commit
# |/
# * abc1234 Common ancestor

# Decide: merge or rebase?

# If merge:
git merge origin/main

# If rebase:
git rebase origin/main

# Then push
git push origin main
```

## Handling Conflicts During Pull

Whether you use merge or rebase, conflicts can occur.

### Conflicts During Pull (Merge)

```bash
# Pull with merge
git pull --no-rebase origin main

# Conflict occurs!
# Auto-merging file.txt
# CONFLICT (content): Merge conflict in file.txt

# Check status
git status
# both modified: file.txt

# Open file and resolve conflicts
# Look for conflict markers:
# <<<<<<< HEAD
# your changes
# =======
# their changes
# >>>>>>> origin/main

# Edit file to resolve
vim file.txt

# Stage resolved file
git add file.txt

# Complete the merge
git commit -m "Merge remote changes, resolved conflicts"

# Push
git push origin main
```

### Conflicts During Pull (Rebase)

```bash
# Pull with rebase
git pull --rebase origin main

# Conflict occurs!
# CONFLICT (content): Merge conflict in file.txt
# error: could not apply abc1234... Your commit message

# Check status
git status
# rebase in progress

# Resolve conflicts
vim file.txt

# Stage resolved file
git add file.txt

# Continue rebase
git rebase --continue

# If more conflicts, repeat the process
# If you want to abort:
# git rebase --abort

# After successful rebase, push
git push origin main
```

## When to Use Merge vs Rebase

### Use Merge When:
- Working on shared/public branches
- You want to preserve exact history
- Multiple people collaborate on same branch
- You want to see when integration happened
- You're less experienced with Git

### Use Rebase When:
- Working on feature branches
- You want clean, linear history
- Commits haven't been pushed yet (local only)
- You're comfortable with rebase concepts
- You want to maintain a tidy history

### Best Practice Workflow

**For main/shared branches: Use merge**
```bash
git pull --no-rebase origin main
```

**For feature branches: Use rebase**
```bash
git pull --rebase origin main  # Keep feature commits on top
```

## Setting Default Pull Strategy

You can configure Git to always use your preferred strategy:

```bash
# Set merge as default
git config pull.rebase false

# Set rebase as default
git config pull.rebase true

# Set fast-forward only (fails if branches diverged)
git config pull.ff only
```

**Fast-forward only example:**
```bash
# Set ff-only
git config pull.ff only

# Try to pull when diverged
git pull origin main
# fatal: Not possible to fast-forward, aborting.

# This forces you to explicitly choose merge or rebase
git pull --rebase origin main  # Choose one
# or
git pull --no-rebase origin main
```

## Complete Real-World Workflow Examples

### Example 1: Daily Development Workflow

```bash
# Start your day - get latest changes
git switch main
git pull origin main

# Create feature branch
git switch -c feature-new-login

# Work on feature
echo "login code" > login.js
git add login.js
git commit -m "Implement login feature"

# Before finishing, update with latest main
git fetch origin

# Rebase your feature on latest main
git rebase origin/main

# If conflicts, resolve them
# git add .
# git rebase --continue

# Push your feature branch
git push origin feature-new-login

# Create pull request on GitHub/GitLab
```

### Example 2: Collaborative Branch Workflow

```bash
# You and teammate both work on 'feature' branch

# You make changes
git switch feature
echo "code" > file1.js
git add file1.js  # commit -a does not include new files
git commit -m "Add feature part 1"

# Teammate pushes their changes first
# You try to push
git push origin feature
# ERROR: rejected!

# Fetch to see what changed
git fetch origin

# Check the divergence
git log --oneline --graph feature origin/feature

# Since you're collaborating, use merge
git merge origin/feature

# Resolve any conflicts
git add .
git commit -m "Merge teammate's changes"

# Now push
git push origin feature
```

### Example 3: Recovering from Divergence

```bash
# You accidentally created divergence
git status
# Your branch and 'origin/main' have diverged

# Check what's different
git fetch origin
git log --oneline main..origin/main  # What they have
git log --oneline origin/main..main  # What you have

# Option 1: Keep both histories (merge)
git merge origin/main
git push origin main

# Option 2: Put your commits on top (rebase)
git rebase origin/main
git push origin main

# Option 3: Discard your commits (if they're wrong)
git reset --hard origin/main
# Your commits are gone! (but in reflog)

# Option 4: Save your work and start fresh
git branch backup-my-work  # Save current state
git reset --hard origin/main  # Match remote
# Now you can cherry-pick from backup-my-work if needed
```

## Quick Reference: Diverged Branches

**Check if branches diverged:**
```bash
git fetch origin
git status
# Shows: "Your branch and 'origin/main' have diverged"
```

**Resolve with merge:**
```bash
git pull --no-rebase origin main
# or
git merge origin/main
```

**Resolve with rebase:**
```bash
git pull --rebase origin main
# or
git rebase origin/main
```

**Inspect before deciding:**
```bash
git fetch origin
git log --graph --oneline main origin/main
```

**Abort if things go wrong:**
```bash
# Abort merge
git merge --abort

# Abort rebase
git rebase --abort
```

---

# 16. Recovering from Accidental Pushes

## The Problem: "I Pushed Something I Shouldn't Have!"

Common scenarios where you accidentally push something:
- Sensitive data (passwords, API keys, credentials)
- Large files that shouldn't be in repo
- Wrong commits or broken code
- Commits with mistakes that need fixing

**Important warning:**
> Once something is pushed to a public repository, assume it's compromised forever. Even if you remove it, it may exist in clones, backups, or Git history.

## Scenario 1: "I Just Pushed - Nobody Pulled Yet"

**The Situation:**
You just pushed a commit and immediately realized it contains a mistake. No one has pulled your changes yet.

**The Solution:**
You can safely rewrite history if you're quick!

```bash
# Option 1: Remove the last commit
git reset --hard HEAD~1

# Option 2: Amend it instead
echo "fixed" > file.txt
git add file.txt
git commit --amend -m "Fixed commit"

# Then force push (overwrites remote, but only if nobody else has pushed)
git push --force-with-lease origin main

# ⚠️ Warning: Only do this if no one pulled your changes!
```

**Complete example:**
```bash
# You committed with wrong message
git commit -m "Added featrue"  # Typo!

# Push it
git push origin main

# Immediately realize the typo
# Fix it locally
git commit --amend -m "Added feature"  # Fixed!

# Force push
git push --force-with-lease origin main

# Success - history rewritten
```

**When this is safe:**
- You just pushed (within seconds/minutes)
- No one else is working on this branch
- It's your personal branch/fork
- You're certain no one pulled yet

**When this is dangerous:**
- Others are collaborating on the branch
- It's a shared branch like main
- Time has passed since push
- In a team environment

## Scenario 2: "I Pushed Broken Code"

**The Situation:**
You pushed commits but they break the build or have bugs. Others may have already pulled.

**The Solution:**
Use `git revert` to create new commits that undo the changes.

```bash
# Revert the problematic commit
git revert abc1234

# Or revert multiple commits
git revert HEAD~3..HEAD

# Push the revert
git push origin main
```

**Complete example:**
```bash
# You pushed broken code
git push origin main

# Build is broken! Tests are failing!

# Find the bad commit
git log --oneline
# abc1234 Add new feature (broken!)

# Revert it
git revert abc1234

# Git opens editor for revert message
# Save: "Revert 'Add new feature' - caused test failures"

# Push the revert
git push origin main

# Build is fixed! Your broken code is undone
# But history shows what happened (good for tracking)
```

**Why revert is better than reset here:**
- Doesn't rewrite history
- Safe for shared branches
- Others can pull without problems
- Audit trail preserved

## Scenario 3: "I Pushed Sensitive Data!"

**The Situation:**
You accidentally committed and pushed files containing:
- Passwords or API keys
- Private keys or certificates
- Sensitive user data
- Credentials

**The Solution:**
This is serious! You need to:
1. **Immediately** invalidate the exposed credentials
2. Remove the data from Git history
3. Prevent it from happening again

### Step 1: Invalidate Credentials FIRST

```bash
# Before anything else:
# - Rotate API keys
# - Change passwords
# - Revoke certificates
# - Notify security team if needed

# Assume the data is compromised!
```

### Step 2: Remove from Git History

**Is this step necessary?** GitHub's guidance is that once a secret has been revoked or rotated, you generally do not need to rewrite history, because rewriting disrupts everyone who uses the repository. Rewrite when the data cannot be revoked, such as personal data. See also [section 44](7-GUIDE-SECURITY-BEST-PRACTICES.md#44-responding-to-a-leak).

**Option A: Using git filter-repo (recommended)**

```bash
# Install git-filter-repo in a virtual environment.
# Run only the "source" line for your system.
python3 -m venv ~/git-course-tools
source ~/git-course-tools/bin/activate        # macOS
source ~/git-course-tools/Scripts/activate    # Windows (Git Bash)
python -m pip install git-filter-repo

# Work in a fresh clone (git filter-repo refuses to run elsewhere).
# If you clone from a local path, add --no-local.
git clone <repository_url> repo-clean
cd repo-clean

# Either: remove a specific file from all history
git filter-repo --invert-paths --path secrets.txt

# Or: replace a string in all files
echo "PASSWORD=secret123==>PASSWORD=REMOVED" > ../replacements.txt
git filter-repo --replace-text ../replacements.txt

# git filter-repo removes the 'origin' remote as a safety measure, so add it back
git remote add origin <repository_url>

# Force push all branches and tags
git push --force --all origin
git push --force --tags origin
```

**Note:** The hosting service may still hold the old commits, for example in pull requests, forks and cached pages. Ask its support team to purge them.

**Option B: Using BFG Repo-Cleaner**

```bash
# Requires Java. Download BFG: https://rtyley.github.io/bfg-repo-cleaner/

# Remove file from history
java -jar bfg.jar --delete-files secrets.txt

# Clean up
git reflog expire --expire=now --all
git gc --prune=now --aggressive

# Force push
git push --force --all origin
```

**Option C: Manual approach (not recommended, but shows concept)**

```bash
# Create new branch without sensitive commit
git switch -c clean-history <commit-before-sensitive-data>

# Cherry-pick good commits
git cherry-pick <commit-hash>

# Replace main on the remote with the new history
git push --force origin clean-history:main

# Tell team to re-clone repository
```

### Step 3: Prevent Future Accidents

```bash
# Add to .gitignore
echo "secrets.txt" >> .gitignore
echo ".env" >> .gitignore
echo "*.key" >> .gitignore
echo "credentials.json" >> .gitignore

# Commit gitignore
git add .gitignore
git commit -m "Add sensitive files to gitignore"

```

Then install the shared Gitleaks hook from [section 43](7-GUIDE-SECURITY-BEST-PRACTICES.md#43-finding-secrets-with-tools). It works on Windows and macOS.

**Complete example:**
```bash
# You accidentally committed .env file
git add .env
git commit -m "Update environment"
git push origin main

# Realize it contains API keys!

# STEP 1: Immediately rotate API keys
# (Do this in your API dashboard)

# STEP 2: Remove from Git history, in a fresh clone
cd ..
git clone <repository_url> repo-clean
cd repo-clean
git filter-repo --invert-paths --path .env
git remote add origin <repository_url>

# STEP 3: Add to gitignore
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Add .env to gitignore"

# STEP 4: Force push all branches and tags
git push --force --all origin
git push --force --tags origin

# STEP 5: Notify team
# "I rewrote history - please re-clone the repository"

# STEP 6: Set up prevention: the Gitleaks hook from Part 7, section 43
```

## Scenario 4: "I Pushed to Wrong Branch"

**The Situation:**
You meant to push to a feature branch but accidentally pushed to main.

**The Solution:**
Move commits to correct branch and clean up main.

```bash
# You're on main with commits meant for feature
git log --oneline
# abc1234 Feature commit 3
# def5678 Feature commit 2
# fed9012 Feature commit 1

# Save the commits on a new branch (you stay on main)
git branch feature-new

# Move main back by the number of misplaced commits (here 3).
# Do NOT reset to origin/main: after your push it contains them too.
git reset --hard HEAD~3

# Update the remote (only if nobody has pulled)
git push --force-with-lease origin main

# Push feature branch
git switch feature-new
git push origin feature-new
```

**If others may have pulled, or main is protected:** do not rewrite `main`. After creating the feature branch, undo the commits with `git revert HEAD~3..HEAD` and push normally. Before merging the feature branch later, revert those revert commits; otherwise Git considers the work already merged and leaves it out.

**Complete example:**
```bash
# You're working, thinking you're on feature branch
git switch main    # Oops, you're actually on main!

# Make commits
git commit -m "Feature work 1"
git commit -m "Feature work 2"

# Push
git push origin main  # Wrong branch!

# Fix it:
# Save commits to new branch
git branch feature-actual-name

# Move main back by the 2 misplaced commits
git reset --hard HEAD~2

# Update the remote (only if nobody has pulled)
git push --force-with-lease origin main

# Switch to feature branch
git switch feature-actual-name

# Push feature
git push origin feature-actual-name

# Now create PR from feature branch
```

## Using git push --force Safely

`git push --force` is powerful but dangerous. Here are safer alternatives:

### Use --force-with-lease

```bash
# Safer than --force
git push --force-with-lease origin main

# What it does:
# - Only force pushes if remote hasn't changed
# - Protects against overwriting others' work
# - Fails if someone pushed since your last fetch
```

**Example:**
```bash
# You fetch
git fetch origin

# You rewrite history
git rebase -i HEAD~3

# You try to push
git push --force-with-lease origin main

# If someone else pushed in meantime:
# ! [rejected] main -> main (stale info)
# error: failed to push some refs

# If no one pushed:
# + abc1234...def5678 main -> main (forced update)
```

### Protected Branches

Configure repository to protect important branches:

```bash
# On GitHub/GitLab, protect main branch:
# Settings → Rules → Rulesets (see Part 5, section 33)
# - Require pull request reviews
# - Require status checks
# - Prohibit force push
# - Restrict who can push
```

## Recovery Checklist for Accidental Pushes

### For Wrong Commits (Non-sensitive)

- [ ] Determine if anyone pulled your changes
- [ ] If no: `git reset` + `git push --force-with-lease`
- [ ] If yes: Use `git revert` instead
- [ ] Push fix
- [ ] Verify with `git log`

### For Sensitive Data

- [ ] **IMMEDIATELY** invalidate/rotate credentials
- [ ] Notify security team if needed
- [ ] Use `git filter-repo` or BFG to remove from history
- [ ] Force push to remote
- [ ] Add to `.gitignore`
- [ ] Set up a secret-scanning hook (Part 7, section 43)
- [ ] Notify team to re-clone if history rewritten
- [ ] Document incident

### For Wrong Branch

- [ ] Create correct branch from current state
- [ ] Reset wrong branch to previous state
- [ ] Force push wrong branch
- [ ] Push correct branch
- [ ] Create PR from correct branch

## Prevention Strategies

### 1. Use Pre-commit Hooks

```bash
# Install pre-commit framework in a virtual environment.
# Run only the "source" line for your system.
python3 -m venv ~/git-course-tools
source ~/git-course-tools/bin/activate        # macOS
source ~/git-course-tools/Scripts/activate    # Windows (Git Bash)
python -m pip install pre-commit

# Create .pre-commit-config.yaml
cat > .pre-commit-config.yaml << 'EOF'
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v6.0.0  # Check for newer releases: pre-commit autoupdate
    hooks:
      - id: check-added-large-files
      - id: detect-private-key
      - id: check-merge-conflict
EOF

# Install hooks
pre-commit install
```

### 2. Use .gitignore Properly

```bash
# Create comprehensive .gitignore
cat > .gitignore << 'EOF'
# Credentials
.env
.env.*
!.env.example
*.key
*.pem
credentials.json
secrets.yaml

# IDE files
.vscode/
.idea/
*.swp

# OS files
.DS_Store
Thumbs.db
EOF
```

### 3. Review Before Pushing

```bash
# Always check what you're about to push
git log origin/main..HEAD

# See the actual changes
git diff origin/main..HEAD

# Verify branch
git branch --show-current
```

### 4. Use Branch Protection

- Require pull requests for main branch
- Require code reviews
- Require status checks to pass
- Disable force push to main

## Quick Reference: Accidental Pushes

**Just pushed, no one pulled yet:**
```bash
git reset --hard HEAD~1
git push --force-with-lease origin main
```

**Pushed broken code (others pulled):**
```bash
git revert <commit-hash>
git push origin main
```

**Pushed sensitive data:**
```bash
# 1. Rotate credentials FIRST!
# 2. Remove from history, in a fresh clone
git clone <repository_url> repo-clean
cd repo-clean
git filter-repo --invert-paths --path sensitive-file
git remote add origin <repository_url>
git push --force --all origin
git push --force --tags origin
# 3. Add to .gitignore
```

**Pushed to wrong branch:**
```bash
git branch correct-branch-name
git reset --hard HEAD~N  # N = number of misplaced commits
git push --force-with-lease origin main
git switch correct-branch-name
git push origin correct-branch-name
```

---

# Lab 3: Undo Clinic (60 min)

**Outcomes:** LO3.1 to LO3.3. Each task describes a mistake. Decide which command fits **before** you type anything.

### Setup

```bash
git init -b main lab3
cd lab3
echo "one" > app.txt
git add app.txt
git commit -m "Add app"
echo "two" >> app.txt
git commit -am "Add second line"
git tag published               # Everything up to here has been shared
```

### Task 1

```bash
echo "secret plan" > plan.txt
echo "three" >> app.txt
git add .
```

You wanted to stage only `app.txt`. Correct the staging area without losing either file, then commit `app.txt`.

### Task 2

You notice that the commit from Task 1 belongs together with another line, `four`. Undo the commit but keep its change, add the line, and commit both together.

### Task 3

The **published** commit "Add second line" was wrong. Undo it in a way that is safe for your colleagues. Expect a conflict, because later work touches neighbouring lines.

### Task 4

```bash
git switch -c idea
echo "brilliant" > idea.txt
git add idea.txt
git commit -m "Record brilliant idea"
git switch main
git branch -D idea
```

Restore the branch without using the ID printed by the last command.

### Task 5

```bash
echo "half-finished" >> app.txt
```

You must return to a clean state for five minutes. Put the change aside, including the untracked `plan.txt`, and bring both back.

<details>
<summary>Solutions</summary>

**Task 1**

```bash
git restore --staged plan.txt
git status --short              # M  app.txt and ?? plan.txt
git commit -m "Add third line"
```

`git restore --staged` changes only the index. `git restore plan.txt` or `git reset --hard` would be wrong, because they affect your files.

**Task 2**

```bash
git reset --soft HEAD~1
echo "four" >> app.txt
git add app.txt
git commit -m "Add third and fourth line"
```

Rewriting is acceptable because this commit comes after `published` and nobody else has it. `git commit --amend` is a good alternative.

**Task 3**

```bash
git revert --no-edit published  # CONFLICT in app.txt
printf 'one\nthree\nfour\n' > app.txt
git add app.txt
git revert --continue --no-edit
git log --oneline
```

The published commit stays in history, and a new commit removes its effect. `git reset` would remove a commit that others have. The conflict arises because Git cannot separate line `two` from the lines added directly below it.

**Task 4**

```bash
git reflog
git branch idea "$(git log -g --format=%h --grep='Record brilliant idea' -1)"
git log --oneline -1 idea
```

`git log -g` searches the reflog. Reading the ID from `git reflog` and running `git branch idea <id>` is equally good.

**Task 5**

```bash
git stash push --include-untracked -m "Half-finished work"
git status --short              # Prints nothing
git stash pop
git status --short              #  M app.txt and ?? plan.txt
```

Without `--include-untracked`, `plan.txt` would have stayed in the working directory.

</details>

---

# Self-Assessment for Part 3

1. Complete the comparison: `--soft`, `--mixed` and `--hard` all move the branch. What does each do to the index and the working directory?
2. A faulty commit is on the shared `main`. Reset or revert? Why?
3. Name two kinds of work that the reflog cannot recover.
4. A teammate asks you to send them your reflog entry `HEAD@{3}`, so that they can use it. Why will that not work, and what would?
5. What is the difference between `main..feature` and `main...feature` with `git log`? And with `git diff`?
6. A bug appeared somewhere in the last 1,000 commits. About how many tests does `git bisect` need?
7. Why does a plain `git pull` sometimes stop and ask you to choose?
8. Why is `--force-with-lease` safer than `--force`, and when can it still fail to protect you?
9. You pushed a customer's personal data. Why is rotating credentials not a solution here, unlike for an API key?

<details>
<summary>Show answers</summary>

1. `--soft` changes neither, so the undone changes appear staged. `--mixed` resets the index, so they appear as unstaged changes. `--hard` resets both, and uncommitted changes are lost.
2. Revert. It adds a commit, so everyone can pull normally. Reset removes a commit that others have, which makes their history diverge from yours.
3. Changes that were never committed, for example discarded with `git restore`, and commits whose entries have expired and been removed by garbage collection. Work in another clone is a further example.
4. The reflog is local, so their `HEAD@{3}` is something else. Push a branch that points to the commit, so that they can fetch it.
5. With `git log`, two dots show commits in `feature` but not in `main`, and three dots show commits in either one but not both. With `git diff`, two dots compare the two tips, and three dots show the changes in `feature` since the common ancestor.
6. About 10, because each test halves the candidates and 2 to the power of 10 is 1,024.
7. The branches have diverged. Git can merge or rebase, and since version 2.33 it does not choose for you. Pass an option or set `pull.rebase` or `pull.ff`.
8. It refuses to overwrite the remote branch if it is not where your remote-tracking branch says it is, so you do not remove unseen commits. If you, or your editor in the background, have fetched without looking at the new commits, the check passes and those commits can still be overwritten.
9. A key can be replaced, so the leaked value becomes useless. Personal data stays true. The history must therefore be rewritten, the hosting service contacted, and the breach reported according to your organisation's rules.

</details>

## Sources and Further Reading

- Chacon and Straub (2014), [section 7.7, "Reset Demystified"](https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified)
- Git project, [gitrevisions](https://git-scm.com/docs/gitrevisions) and [git-bisect](https://git-scm.com/docs/git-bisect)
- GitHub, [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

Full details are in [REFERENCES.md](REFERENCES.md).

---

*Continue to [Part 4: Remotes and Collaboration](4-GUIDE-REMOTES-AND-COLLABORATION.md)*
