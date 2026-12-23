# Git Quick Start Guide
## Get Started with Git in 15 Minutes

---

## What is Git?

Git is a version control system that:
- Tracks changes to your files
- Lets you save snapshots (commits) of your work
- Enables collaboration with others
- Allows you to experiment safely

Think of it as "Track Changes" for your entire project!

---

## Installation

For all course tools, follow [SETUP.md](SETUP.md). For Git alone:

### Windows
1. Download from [git-scm.com](https://git-scm.com)
2. Run installer with default settings
3. Open **Git Bash** (not Command Prompt or PowerShell)

### Mac
```bash
# Option 1: Install Xcode Command Line Tools
xcode-select --install

# Option 2: Using Homebrew
brew install git
```

### Linux
```bash
# Ubuntu/Debian
sudo apt-get install git

# Fedora
sudo dnf install git
```

### Verify Installation
```bash
git --version
```

---

## First-Time Setup

Set your identity (only needed once):

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

---

## The Essential 5 Commands

You can do 80% of Git work with just 5 commands:

1. **`git init`** - Start tracking a project
2. **`git add`** - Select files to save
3. **`git commit`** - Save a snapshot
4. **`git status`** - See what's changed
5. **`git log`** - View history

---

## Your First Git Repository

### Step 1: Create a Project

```bash
# Create a folder for the course, and a project in it
mkdir -p ~/git-course
cd ~/git-course
mkdir my-first-project
cd my-first-project

# Initialize Git
git init -b main
```

You now have a Git repository!

### Step 2: Create a File

```bash
# Create a file
echo "# My First Project" > README.md
```

### Step 3: Check Status

```bash
git status
```

Output shows:
```
Untracked files:
  README.md
```

### Step 4: Add File to Staging

```bash
git add README.md
```

**Windows:** the message "LF will be replaced by CRLF" is information about line endings, not an error. [SETUP.md](SETUP.md#step-4-configure-git) explains it.

### Step 5: Commit (Save Snapshot)

```bash
git commit -m "Add README file"
```

You made your first commit!

### Step 6: View History

```bash
git log --oneline
```

---

## The Git Workflow

```
1. Work on files
   ↓
2. git add (stage changes)
   ↓
3. git commit (save snapshot)
   ↓
4. Repeat!
```

### Example Workflow

```bash
# 1. Make changes
echo "More content" >> README.md

# 2. Check what changed
git status

# 3. Stage changes
git add README.md

# 4. Commit
git commit -m "Update README"

# 5. View history
git log --oneline
```

---

## Working with Branches

Branches let you work on features without affecting your main code.

### Create and Switch to Branch

```bash
# Create new branch
git switch -c my-feature

# Make changes
echo "New feature" > feature.txt
git add feature.txt
git commit -m "Add new feature"
```

### Switch Between Branches

```bash
# Switch to main
git switch main

# Switch back to feature
git switch my-feature
```

### Merge Branch

```bash
# Go to main
git switch main

# Merge feature
git merge my-feature
```

---

## Working with GitHub

### Setup (First Time)

1. Create account on [github.com](https://github.com)
2. Create new repository
3. Copy the repository URL
4. Sign in from the command line: see [section 28](5-GUIDE-GITHUB-STEP-BY-STEP.md#28-account-and-authentication). GitHub does not accept your account password for `git push`

### Connect Local to GitHub

```bash
# Add remote
git remote add origin https://github.com/yourname/yourrepo.git

# Push to GitHub
git push -u origin main
```

### Daily GitHub Workflow

```bash
# Morning: Get latest changes
git pull

# Work on feature
git switch -c new-feature
# ... make changes ...
git add .
git commit -m "Add feature"

# Push to GitHub
git push origin new-feature

# Create Pull Request on GitHub website
```

---

## Common Commands Cheat Sheet

### Starting
```bash
git init -b main        # Start new repository
git clone <url>         # Copy remote repository
```

### Daily Use
```bash
git status              # Check status
git add <file>          # Stage file
git add .               # Stage all files
git commit -m "msg"     # Save snapshot
git log --oneline       # View history
```

### Branching
```bash
git branch              # List branches
git switch -c <name>    # Create & switch branch
git switch <name>       # Switch branch
git merge <branch>      # Merge branch
```

### Remote (GitHub)
```bash
git push                # Upload changes
git pull                # Download changes
git clone <url>         # Copy repository
```

### Undoing
```bash
git restore <file>      # Discard changes
git reset HEAD~1        # Undo last commit
```

---

## Common Scenarios

### Scenario 1: Starting New Project

```bash
mkdir my-project && cd my-project
git init -b main
echo "# My Project" > README.md
git add README.md
git commit -m "Initial commit"
```

### Scenario 2: Experimenting with Feature

```bash
# Create feature branch
git switch -c experiment

# Try something
echo "test" > test.txt
git add test.txt
git commit -m "Experimental feature"

# If it works, merge it
git switch main
git merge experiment

# If it doesn't, switch to main and delete the unmerged branch
git switch main
git branch -D experiment
```

### Scenario 3: Syncing with GitHub

```bash
# Morning
git pull

# After work
git add .
git commit -m "Completed task X"
git push
```

---

## Troubleshooting

### Problem: "Nothing to commit"
**Solution:** You need to modify files first, then `git add` them.

### Problem: "Cannot switch branches"
**Solution:** Commit or stash your changes first.
```bash
git add .
git commit -m "Save work"
# Now you can switch branches
```

### Problem: "Merge conflict"
**Solution:** 
1. Open conflicted file
2. Look for `<<<<<<<` markers
3. Choose which version to keep
4. Remove markers
5. `git add` the file
6. `git commit`

### Problem: "Accidentally committed wrong file"
**Solution:**
```bash
# Only if you have not pushed yet
git reset --soft HEAD~1         # Undo commit, keep changes staged
git restore --staged <file>     # Unstage the wrong file
git commit -m "Correct commit"  # Commit the rest
```

---

## Important Tips

### DO
- Commit often (small, focused commits)
- Write clear commit messages
- Use branches for features
- Pull before starting work
- Push regularly

### DON'T
- Commit broken code
- Write vague messages ("fixed stuff")
- Work directly on main branch
- Force push to shared branches
- Panic! Git has safety nets

---

## Visual Guide

### Git Areas

```
Working Directory → Staging Area → Repository
     (edit)      →   (git add)   → (git commit)

Example:
README.md (edited) → git add README.md → git commit -m "msg"
```

### Branch Workflow

```
main:    A → B → D
              ↓   ↗
feature:  C ----
```

---

## What's Next?

### You've learned the basics! Next steps:

1. **Practice**: Create a project and make 10 commits
2. **Explore**: Try creating and merging branches
3. **Collaborate**: Push to GitHub and invite someone
4. **Learn More**: Read the complete Git guide

### Recommended Learning Path

Follow the [12-week plan](README.md#suggested-12-week-plan), which starts with [Part 1](1-GUIDE-FUNDAMENTALS.md).

---

## Quick Reference Card

```
┌─────────────────────────────────────────────┐
│         ESSENTIAL GIT COMMANDS               │
├─────────────────────────────────────────────┤
│                                              │
│ Start:      git init -b main                 │
│ Status:     git status                       │
│ Stage:      git add <file>                   │
│ Commit:     git commit -m "message"          │
│ History:    git log --oneline                │
│                                              │
│ Branch:     git switch -c <name>             │
│ Switch:     git switch <name>                │
│ Merge:      git merge <branch>               │
│                                              │
│ Remote:     git remote add origin <url>      │
│ Push:       git push origin main             │
│ Pull:       git pull origin main             │
│                                              │
└─────────────────────────────────────────────┘
```

---

## Practice Exercise

Try this 10-minute exercise:

```bash
# 1. Create project (outside your first one)
mkdir -p ~/git-course
cd ~/git-course
mkdir git-practice
cd git-practice
git init -b main

# 2. Create files
echo "Hello" > hello.txt
echo "World" > world.txt

# 3. Make commits
git add hello.txt
git commit -m "Add hello"

git add world.txt
git commit -m "Add world"

# 4. Create branch
git switch -c feature

# 5. Make change on branch
echo "Feature" > feature.txt
git add feature.txt
git commit -m "Add feature"

# 6. Merge to main
git switch main
git merge feature

# 7. View history
git log --oneline --graph --all
```

---

## Resources

**Need More Help?**
- Read the complete guide (start with [Part 1: Fundamentals](1-GUIDE-FUNDAMENTALS.md))
- Check the [cheat sheet](GIT-CHEAT-SHEET.md)
- Visit [git-scm.com](https://git-scm.com/doc)

**Interactive Learning:**
- [Learn Git Branching](https://learngitbranching.js.org)

**Video Tutorials:**
- Search "Git Tutorial for Beginners" on YouTube

---

## Congratulations!

You now know enough Git to:
- Track your project's history
- Work with branches
- Collaborate on GitHub
- Recover from mistakes

**Keep practicing, and Git will become second nature!**

---

*Want to dive deeper? Check out the complete Git guide for advanced topics like rebasing, stashing, reflog, and more!*
