# Complete Git Guide for Students
## Comprehensive Reference Based on Cloud Platform Development Week 4

---

# 📑 TABLE OF CONTENTS

## Part 1: Fundamentals
1. [Introduction to Git](#1-introduction-to-git)
2. [Getting Started](#2-getting-started)
3. [Git Basics](#3-git-basics)
4. [Understanding Git Areas](#4-understanding-git-areas)
5. [Working with Files](#5-working-with-files)
6. [Viewing History](#6-viewing-history)

## Part 2: Branching and Advanced Operations
7. [Branching Fundamentals](#7-branching-fundamentals)
8. [Understanding HEAD](#8-understanding-head)
9. [Merging Strategies](#9-merging-strategies)
10. [Resolving Conflicts](#10-resolving-conflicts)

## Part 3: Advanced Local Operations
11. [Stashing](#11-stashing)
12. [Resetting and Reverting](#12-resetting-and-reverting)
13. [Git Reflog](#13-git-reflog)
14. [Navigation Through History](#14-navigation-through-history)

## Part 4: Remote Repositories
15. [Understanding Remote Repositories](#15-understanding-remote-repositories)
16. [Working with Origin](#16-working-with-origin)
17. [Push, Pull, and Fetch](#17-push-pull-and-fetch)
18. [Pull Requests](#18-pull-requests)
19. [Collaboration Workflows](#19-collaboration-workflows)

## Part 5: Practical Application
20. [Best Practices](#20-best-practices)
21. [Common Workflows](#21-common-workflows)
22. [Troubleshooting Guide](#22-troubleshooting-guide)
23. [Exercises and Practice](#23-exercises-and-practice)
24. [Quick Reference](#24-quick-reference)

---

# PART 1: FUNDAMENTALS

---

# 1. Introduction to Git

## What is Git?

Git is a **distributed version control system** that tracks changes in files and allows multiple developers to collaborate efficiently on projects.

### Key Concepts

**Version Control System (VCS):**
- Tracks changes to files over time
- Allows you to recall specific versions later
- Enables collaboration among multiple developers
- Provides a complete history of project evolution

**Distributed:**
- Every developer has a full copy of the project history
- Work offline and sync when needed
- No single point of failure
- Fast operations (most operations are local)

## Why Use Git?

### 1. **Collaboration**
Multiple developers can work on different features simultaneously without interfering with each other's work.

### 2. **Tracking**
Git records every change made in the project, including:
- Who made the change
- When it was made
- What was changed
- Why it was changed (commit message)

### 3. **Rolling Back**
Easily revert to previous versions if something breaks or if you need to undo changes.

### 4. **Branching**
Create isolated development environments (branches) without affecting the main codebase.

### 5. **Experimentation**
Try new features safely in branches without risk to the main project.

### 6. **Backup**
Your repository serves as a backup of your entire project history.

## History of Git

### Creation Story

**Creator:** Linus Torvalds (also created Linux)

**Year:** 2005

**Why Was Git Created?**

In 2005, the Linux kernel development team needed a new version control system after they stopped using a proprietary system called BitKeeper. Linus Torvalds wanted a system that was:

- **Fast**: Could handle large projects quickly
- **Distributed**: Every developer has full history
- **Reliable**: Strong data integrity guarantees
- **Flexible**: Support for non-linear development (branching)

### Key Principles Behind Git

1. **Speed**: Designed to handle large projects efficiently
2. **Distributed Development**: Every developer has complete project history
3. **Strong Integrity**: Every commit is securely hashed (SHA-1), preventing tampering
4. **Non-linear Development**: Powerful branching and merging capabilities

### Git vs Other Version Control Systems

| Feature | Git | SVN | CVS |
|---------|-----|-----|-----|
| Type | Distributed | Centralized | Centralized |
| Speed | Very Fast | Moderate | Slow |
| Offline Work | Yes | Limited | No |
| Branching | Excellent | Poor | Poor |
| Learning Curve | Steeper | Moderate | Easy |

---

# 2. Getting Started

## Installation

### Windows
1. Download from [git-scm.com](https://git-scm.com)
2. Run installer
3. Follow installation wizard
4. Verify: Open Command Prompt and type `git --version`

### macOS
**Option 1: Homebrew**
```bash
brew install git
```

**Option 2: Xcode Command Line Tools**
```bash
xcode-select --install
```

**Option 3: Download**
Download from [git-scm.com](https://git-scm.com)

### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install git
```

### Verify Installation
```bash
git --version
```

Expected output: `git version 2.x.x`

## Initial Configuration

After installing Git, configure your identity. This information will be associated with your commits.

### Set Your Name
```bash
git config --global user.name "Your Name"
```

### Set Your Email
```bash
git config --global user.email "your.email@example.com"
```

### Set Default Branch Name (Recommended)
```bash
git config --global init.defaultBranch main
```

### Set Default Text Editor (Optional)
```bash
# For VS Code
git config --global core.editor "code --wait"

# For Nano
git config --global core.editor nano

# For Vim
git config --global core.editor vim
```

### View Your Configuration
```bash
# View all settings
git config --list

# View specific setting
git config user.name
git config user.email
```

### Configuration Levels

Git has three configuration levels:

1. **System** (`--system`): Applies to all users on the system
2. **Global** (`--global`): Applies to all repositories for current user
3. **Local** (no flag): Applies only to current repository

### Useful Configuration Options

```bash
# Enable color output
git config --global color.ui auto

# Set default push behavior
git config --global push.default simple

# Set line ending handling (Windows)
git config --global core.autocrlf true

# Set line ending handling (Mac/Linux)
git config --global core.autocrlf input
```

## Creating a Repository

### Method 1: Initialize a New Repository

Create a Git repository in an existing directory:

```bash
# Navigate to your project directory
cd my-project

# Initialize Git repository
git init
```

**What happens:**
- Creates a hidden `.git` directory
- This directory contains all Git metadata
- Your directory is now a Git repository!

**Verify:**
```bash
ls -la
# You should see a .git directory
```

### Method 2: Clone an Existing Repository

Copy a repository from a remote location (like GitHub):

```bash
# Clone a repository
git clone <repository_url>

# Example
git clone https://github.com/username/repository.git
```

**What happens:**
- Downloads the entire repository
- Creates a directory with the repository name
- Automatically sets up remote tracking

**Clone into a specific directory:**
```bash
git clone <repository_url> my-directory-name
```

**Clone a specific branch:**
```bash
git clone -b branch-name <repository_url>
```

### Practical Example: Starting a New Project

```bash
# Create project directory
mkdir my-awesome-project
cd my-awesome-project

# Initialize Git
git init

# Create a README file
echo "# My Awesome Project" > README.md

# Check status
git status

# Add the file
git add README.md

# Make first commit
git commit -m "Initial commit: Add README"

# Verify
git log
```

---

# 3. Git Basics

## The Basic Git Workflow

The fundamental Git workflow consists of three main steps:

1. **Modify** files in your working directory
2. **Stage** changes you want to include in the next commit
3. **Commit** the staged changes to your repository

### Visual Representation

```
Working Directory  →  Staging Area  →  Repository
    (edit)         →    (git add)    →  (git commit)
```

## Essential Git Commands

### 1. Check Repository Status

```bash
git status
```

**What it shows:**
- Current branch
- Files that have been modified
- Files that are staged for commit
- Files that are untracked

**Example output:**
```
On branch main
Changes not staged for commit:
  modified:   README.md

Untracked files:
  new-file.txt
```

### 2. Stage Changes

```bash
# Stage a specific file
git add filename.txt

# Stage all files in current directory
git add .

# Stage all modified files
git add -A

# Stage all files with specific extension
git add *.js

# Stage interactively
git add -p
```

**Best Practice:** Review changes before staging
```bash
git status
git diff        # See unstaged changes
git add file.txt
git status      # Verify what's staged
```

### 3. Commit Changes

```bash
# Commit with inline message
git commit -m "Your commit message"

# Commit with detailed message (opens editor)
git commit

# Commit all modified tracked files (skip staging)
git commit -a -m "Your commit message"

# Amend the last commit
git commit --amend
```

**Commit Message Best Practices:**

✅ **Good commit messages:**
```
Add user authentication feature
Fix login bug when password contains special characters
Update README with installation instructions
Refactor database connection logic
```

❌ **Bad commit messages:**
```
Update
Fixed stuff
Changes
WIP
asdf
```

**Format for detailed messages:**
```
Short summary (50 chars or less)

More detailed explanation if needed. Wrap at 72 characters.
Explain what and why, not how.

- Bullet points are okay
- Use present tense: "Fix bug" not "Fixed bug"
```

### 4. View Commit History

```bash
# Full detailed log
git log

# Compact one-line per commit
git log --oneline

# Visual graph of branches
git log --graph --oneline --all

# Show last N commits
git log -5

# Show commits by author
git log --author="Your Name"

# Show commits since date
git log --since="2024-01-01"

# Show commits with file changes
git log --stat

# Show commits affecting specific file
git log -- filename.txt
```

### 5. View Changes

```bash
# Show unstaged changes
git diff

# Show staged changes
git diff --staged
# or
git diff --cached

# Show changes in specific file
git diff filename.txt

# Show changes between commits
git diff commit1 commit2

# Show changes between branches
git diff branch1 branch2
```

## Complete Workflow Example

```bash
# 1. Check current status
git status

# 2. Create/modify files
echo "Hello World" > hello.txt
echo "# My Project" > README.md

# 3. Check status again
git status
# Shows: hello.txt and README.md as untracked

# 4. Stage files
git add hello.txt README.md

# 5. Check status
git status
# Shows: files staged for commit

# 6. Commit
git commit -m "Add hello.txt and README.md"

# 7. Verify
git log --oneline

# 8. Make changes
echo "New content" >> hello.txt

# 9. Check what changed
git diff

# 10. Stage and commit
git add hello.txt
git commit -m "Update hello.txt with new content"

# 11. View history
git log --oneline
```

---

# 4. Understanding Git Areas

Git operates with three main areas that files move through:

## The Three Areas

### 1. Working Directory
- Your actual project files
- Where you edit and create files
- Untracked or modified files live here

### 2. Staging Area (Index)
- Temporary area between working directory and repository
- Files staged for next commit
- Allows selective commits
- Also called "Index"

### 3. Repository (.git directory)
- Permanent storage of commits
- Complete project history
- All committed snapshots

## Visual Representation

```
┌─────────────────────┐
│  Working Directory  │ ← You edit files here
│                     │
│  - index.html      │
│  - style.css       │
│  - script.js       │
└─────────────────────┘
         │
         │ git add
         ↓
┌─────────────────────┐
│   Staging Area      │ ← Files ready to commit
│    (Index)          │
│                     │
│  + index.html      │
│  + style.css       │
└─────────────────────┘
         │
         │ git commit
         ↓
┌─────────────────────┐
│   Repository        │ ← Permanent history
│   (.git directory)  │
│                     │
│  Commit 1          │
│  Commit 2          │
│  Commit 3          │
└─────────────────────┘
```

## File States in Git

Files in your repository can be in one of four states:

### 1. Untracked
- New files Git doesn't know about
- Not in any commits yet
- Won't be included in commits unless staged

```bash
# Create new file
echo "test" > newfile.txt

# Status shows untracked
git status
# Untracked files:
#   newfile.txt
```

### 2. Unmodified
- File is tracked and hasn't changed since last commit
- In sync with repository

### 3. Modified
- File has changed but not staged
- Changes in working directory only

```bash
# Modify file
echo "more content" >> README.md

# Status shows modified
git status
# Changes not staged for commit:
#   modified: README.md
```

### 4. Staged
- File is marked for next commit
- In staging area

```bash
# Stage the file
git add README.md

# Status shows staged
git status
# Changes to be committed:
#   modified: README.md
```

## Moving Files Between Areas

### Working Directory → Staging Area
```bash
git add <file>          # Stage specific file
git add .               # Stage all files
git add -A              # Stage all files (including deletions)
git add -u              # Stage modified and deleted files only
```

### Staging Area → Repository
```bash
git commit -m "message"  # Commit staged changes
```

### Unstage Files (Staging → Working)
```bash
git restore --staged <file>   # Git 2.23+
# or
git reset HEAD <file>          # Older Git versions
```

### Discard Changes (Working Directory)
```bash
git restore <file>             # Git 2.23+
# or
git checkout -- <file>         # Older Git versions
```

⚠️ **WARNING:** Discarding changes is permanent - they cannot be recovered!

## Practical Examples

### Example 1: Selective Staging

```bash
# Modify multiple files
echo "changes" >> file1.txt
echo "changes" >> file2.txt
echo "changes" >> file3.txt

# Stage only some files
git add file1.txt file2.txt

# Commit only staged files
git commit -m "Update file1 and file2"

# file3.txt remains modified but uncommitted
```

### Example 2: Staging Parts of a File

```bash
# Interactively stage parts of a file
git add -p filename.txt

# Git will show each change and ask:
# Stage this hunk [y,n,q,a,d,e,?]?
# y - stage this hunk
# n - don't stage this hunk
# s - split into smaller hunks
# e - manually edit the hunk
```

### Example 3: Checking What's Where

```bash
# See what's in working directory
git status

# See what's staged
git diff --staged

# See what's not staged
git diff

# See what's committed
git log
```

---

# 5. Working with Files

## The .gitignore File

### What is .gitignore?

A `.gitignore` file tells Git which files or directories to ignore and not track in version control.

### Why Use .gitignore?

**Prevent committing:**
- Temporary files
- Build outputs
- System files
- Dependency folders
- Sensitive information (API keys, passwords)
- IDE/editor specific files
- Log files

### Creating .gitignore

```bash
# Create .gitignore file
touch .gitignore

# Edit with your preferred editor
nano .gitignore
```

### Common .gitignore Patterns

```bash
# Ignore specific file
config.txt

# Ignore all files with extension
*.log
*.tmp
*.class

# Ignore entire directory
node_modules/
build/
dist/

# Ignore files in specific directory
logs/*.log

# Ignore all .txt files in current directory only
/*.txt

# Ignore all .txt files in any directory
**/*.txt

# Exception: Don't ignore this file
!important.log

# Ignore files matching pattern
*~
.DS_Store
Thumbs.db
```

### Example .gitignore for Different Projects

**Python Project:**
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
*.egg-info/
.pytest_cache/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
```

**Node.js Project:**
```
# Dependencies
node_modules/
npm-debug.log
yarn-error.log

# Environment
.env
.env.local

# Build
build/
dist/
.next/

# IDE
.vscode/
.idea/

# OS
.DS_Store
```

**Java Project:**
```
# Compiled
*.class
*.jar
*.war

# Build
target/
build/
out/

# IDE
.idea/
*.iml
.eclipse/

# OS
.DS_Store
```

### Using gitignore.io

**Website:** [gitignore.io](https://gitignore.io)

**Steps:**
1. Visit gitignore.io
2. Enter your technologies (e.g., "Python, VisualStudioCode, macOS")
3. Click "Create"
4. Copy the generated content
5. Paste into your `.gitignore` file

**Command Line (using API):**
```bash
# Generate .gitignore for Python
curl -L https://www.toptal.com/developers/gitignore/api/python > .gitignore

# Multiple technologies
curl -L https://www.toptal.com/developers/gitignore/api/python,node,vscode > .gitignore
```

### Adding .gitignore to Repository

```bash
# Create .gitignore
touch .gitignore

# Edit it (add patterns)
nano .gitignore

# Stage it
git add .gitignore

# Commit it
git commit -m "Add .gitignore file"
```

### Ignoring Already Tracked Files

If you've already committed files that should be ignored:

```bash
# Remove from Git but keep in working directory
git rm --cached filename.txt

# Remove directory
git rm --cached -r directory/

# Commit the removal
git commit -m "Remove tracked files now in .gitignore"
```

### Global .gitignore

Create a global `.gitignore` for files you never want to commit:

```bash
# Create global .gitignore
touch ~/.gitignore_global

# Configure Git to use it
git config --global core.excludesfile ~/.gitignore_global

# Add common patterns
echo ".DS_Store" >> ~/.gitignore_global
echo "Thumbs.db" >> ~/.gitignore_global
echo "*.swp" >> ~/.gitignore_global
```

### Checking if Files Are Ignored

```bash
# Check if specific file is ignored
git check-ignore -v filename.txt

# Check multiple files
git check-ignore -v file1.txt file2.txt file3.txt

# List all ignored files
git status --ignored
```

---

# 6. Viewing History

## Basic Log Commands

### Simple Log
```bash
# Full commit history
git log

# Output shows:
# - Commit hash
# - Author
# - Date
# - Commit message
```

### One-line Log
```bash
# Compact view
git log --oneline

# Shows:
# - Short commit hash (7 chars)
# - Commit message
```

### Graphical Log
```bash
# Visual branch structure
git log --graph --oneline --all

# Shows:
# - Branch structure
# - Merge points
# - All branches
```

## Filtering Log Output

### By Number of Commits
```bash
# Last 5 commits
git log -5

# Last 10 commits
git log -10 --oneline
```

### By Author
```bash
# Commits by specific author
git log --author="John Doe"

# Multiple authors
git log --author="John\|Jane"
```

### By Date
```bash
# Since specific date
git log --since="2024-01-01"

# Until specific date
git log --until="2024-12-31"

# Date range
git log --since="2 weeks ago" --until="today"

# Relative dates
git log --since="1 week ago"
git log --since="3 days ago"
git log --after="2024-01-01" --before="2024-02-01"
```

### By Commit Message
```bash
# Search commit messages
git log --grep="bug fix"

# Case insensitive
git log --grep="feature" -i

# Multiple search terms
git log --grep="bug" --grep="fix"
```

### By File
```bash
# Commits affecting specific file
git log -- filename.txt

# Multiple files
git log -- file1.txt file2.txt

# Files in directory
git log -- src/
```

### By Content Changes
```bash
# Find commits that added/removed specific text
git log -S "function_name"

# Find commits that changed text matching regex
git log -G "regex_pattern"
```

## Formatting Log Output

### Custom Format
```bash
# Custom format
git log --pretty=format:"%h - %an, %ar : %s"

# Common placeholders:
# %h - Short commit hash
# %H - Full commit hash
# %an - Author name
# %ae - Author email
# %ad - Author date
# %ar - Author date, relative
# %s - Subject (commit message)
```

### With File Statistics
```bash
# Show files changed in each commit
git log --stat

# Show file names only
git log --name-only

# Show file names with status
git log --name-status
```

### With Patch
```bash
# Show actual changes in each commit
git log -p

# Show changes for specific file
git log -p -- filename.txt

# Show changes for last 3 commits
git log -p -3
```

## Advanced Log Queries

### Commits Not in Another Branch
```bash
# Commits in branch-A but not in branch-B
git log branch-B..branch-A

# Commits in current branch not in main
git log main..HEAD
```

### Merge Commits Only
```bash
# Show only merge commits
git log --merges

# Show only non-merge commits
git log --no-merges
```

### First Parent Only
```bash
# Follow only first parent (useful for merge-heavy histories)
git log --first-parent
```

## Viewing Specific Commits

### Show Commit Details
```bash
# Full details of specific commit
git show commit-hash

# Short hash works too
git show abc1234

# Show specific file in specific commit
git show commit-hash:path/to/file.txt

# Show commit with stat
git show --stat commit-hash
```

### Compare Commits
```bash
# Difference between two commits
git diff commit1 commit2

# Difference between commit and current
git diff commit-hash

# Difference in specific file
git diff commit1 commit2 -- filename.txt
```

## Practical Examples

### Example 1: Find When Feature Was Added
```bash
# Search for feature-related commits
git log --all --grep="feature" --oneline

# Check commits affecting feature files
git log --all -- src/features/
```

### Example 2: Review Last Week's Work
```bash
# All commits from last week
git log --since="1 week ago" --oneline

# Your commits from last week
git log --since="1 week ago" --author="Your Name"

# With details
git log --since="1 week ago" --stat
```

### Example 3: Track File History
```bash
# See all changes to a file
git log -p -- important-file.txt

# See who last modified each line
git blame important-file.txt

# Follow file renames
git log --follow -- renamed-file.txt
```

### Example 4: Find Bug Introduction
```bash
# Search for when text was added
git log -S "buggy_function"

# Show commits with that text
git log -p -S "buggy_function"
```

---

*End of Part 1*
*Continue to Part 2 for Branching, Merging, and Advanced Topics*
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

# Or with message
git stash save "Work in progress on feature X"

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

| Command | What it does | Safe for shared branches? |
|---------|--------------|---------------------------|
| `git reset` | Moves HEAD, rewrites history | ❌ No |
| `git revert` | Creates new commit that undoes changes | ✅ Yes |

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

## Why Reflog is Important

- Records ALL HEAD movements
- Survives resets and rebases
- Can recover "lost" commits
- Local to your repository (not pushed)
- Your safety net for mistakes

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

Each entry shows:
- **Commit hash**: abc1234
- **HEAD position**: HEAD@{0}
- **Action**: What happened (commit, reset, checkout, etc.)
- **Message**: Description of the action

## Using Reflog for Recovery

### Scenario 1: Recover Reset Commit

```bash
# You did this:
git reset --hard HEAD~3

# Oh no! Lost 3 commits!
git log --oneline
# Commits are gone from log

# But reflog remembers!
git reflog
# Find lost commit hash

# Recover it
git reset --hard abc1234

# Commits are back!
git log --oneline
```

### Scenario 2: Recover Deleted Branch

```bash
# You did this:
git branch -D feature-branch

# Oh no! Branch deleted!

# Find last commit of branch
git reflog
# Look for: "checkout: moving from feature-branch"

# Recreate branch
git branch feature-branch abc1234

# Or checkout directly
git checkout -b feature-branch abc1234
```

### Scenario 3: Recover After Bad Rebase

```bash
# Bad rebase happened
git rebase main
# Something went wrong!

# Find pre-rebase state
git reflog
# Look for: "rebase: starting"

# Go back to before rebase
git reset --hard HEAD@{5}  # or commit hash

# Everything restored!
```

## Complete Recovery Example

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

```bash
# Go back to where HEAD was:
# - 5 minutes ago
git reset --hard HEAD@{5.minutes.ago}

# - 1 hour ago
git reset --hard HEAD@{1.hour.ago}

# - Yesterday
git reset --hard HEAD@{yesterday}

# - 1 week ago
git reset --hard HEAD@{1.week.ago}
```

## Reflog Expiration

Reflog entries expire after a certain time:

- **Default**: 90 days for reachable commits
- **Default**: 30 days for unreachable commits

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

Reflog cannot recover:
- Uncommitted changes that were discarded
- Stashes that were cleared
- Changes made before Git tracked them
- Files deleted outside Git

**Solution:** Commit often!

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
# Complete Git Guide for Students - PART 4
## Remote Repositories, Collaboration, Best Practices, and Reference

---

# PART 4: REMOTE REPOSITORIES AND COLLABORATION

---

# 15. Understanding Remote Repositories

## What is a Remote Repository?

A **remote repository** is a version of your project hosted on a server (like GitHub, GitLab, Bitbucket) that allows:
- Collaboration with others
- Backup of your code
- Access from multiple machines
- Sharing code publicly or privately

### Local vs Remote

```
Local Repository (Your Computer)
    ↓ push
Remote Repository (GitHub/GitLab)
    ↓ pull
Other Developer's Computer
```

## Common Remote Hosting Services

### GitHub
- **URL**: github.com
- Most popular
- Great for open source
- Free public and private repos
- Excellent collaboration features

### GitLab
- **URL**: gitlab.com
- Open source platform
- Built-in CI/CD
- Free unlimited private repos

### Bitbucket
- **URL**: bitbucket.org
- Owned by Atlassian
- Integrates with Jira
- Free for small teams

### Self-Hosted
- GitLab CE (Community Edition)
- Gitea
- Gogs
- Your own Git server

## Remote Repository Basics

### Viewing Remotes
```bash
# List remotes
git remote

# List with URLs
git remote -v

# Output:
# origin  https://github.com/user/repo.git (fetch)
# origin  https://github.com/user/repo.git (push)
```

### Adding a Remote
```bash
# Add remote
git remote add <name> <url>

# Example
git remote add origin https://github.com/username/repo.git
```

### Removing a Remote
```bash
# Remove remote
git remote remove <name>

# Example
git remote remove origin
```

### Renaming a Remote
```bash
# Rename remote
git remote rename <old-name> <new-name>

# Example
git remote rename origin upstream
```

### Changing Remote URL
```bash
# Change URL
git remote set-url <name> <new-url>

# Example
git remote set-url origin https://github.com/newuser/newrepo.git
```

### Inspect Remote
```bash
# Show remote details
git remote show origin

# Output shows:
# - Remote URL
# - Branch tracking
# - Push/pull configuration
```

---

# 16. Working with Origin

## What is Origin?

**Origin** is the default name given to a remote repository when you:
- Clone a repository
- First add a remote

**Think of it as:** An alias for the full repository URL.

### Why "Origin"?

- **Convenience**: Shorter than typing full URL
- **Convention**: Standard practice in Git
- **Default**: Used automatically by many commands

## Setting Up Origin

### When Cloning
```bash
# Clone automatically creates 'origin'
git clone https://github.com/user/repo.git

# Check it
cd repo
git remote -v
# origin  https://github.com/user/repo.git (fetch)
# origin  https://github.com/user/repo.git (push)
```

### When Creating New Repo
```bash
# Initialize local repo
git init
git add .
git commit -m "Initial commit"

# Add origin
git remote add origin https://github.com/user/repo.git

# Push to origin
git push -u origin main
```

## Using Origin

### Push to Origin
```bash
# Push to origin's main branch
git push origin main

# First push with tracking
git push -u origin main
# or
git push --set-upstream origin main
```

### Pull from Origin
```bash
# Pull from origin's main branch
git pull origin main

# If tracking is set up
git pull
```

### Fetch from Origin
```bash
# Fetch all branches from origin
git fetch origin

# Fetch specific branch
git fetch origin feature-branch
```

## Multiple Remotes

You can have multiple remotes with different names!

### Common Setup: Origin + Upstream

Used when working with forks:

```bash
# Your fork (origin)
git remote add origin https://github.com/yourname/repo.git

# Original repository (upstream)
git remote add upstream https://github.com/original/repo.git

# List remotes
git remote -v
# origin    https://github.com/yourname/repo.git (fetch)
# origin    https://github.com/yourname/repo.git (push)
# upstream  https://github.com/original/repo.git (fetch)
# upstream  https://github.com/original/repo.git (push)
```

### Working with Multiple Remotes

```bash
# Fetch from upstream
git fetch upstream

# Merge upstream changes
git merge upstream/main

# Push to origin
git push origin main

# Push to specific remote
git push upstream main
```

### Common Remote Names

- **origin**: Your main remote (default)
- **upstream**: Original repository (for forks)
- **backup**: Backup location
- **production**: Production server
- **staging**: Staging environment

### Example: Fork Workflow

```bash
# Clone your fork
git clone https://github.com/yourname/repo.git
cd repo

# Add upstream
git remote add upstream https://github.com/original/repo.git

# Create feature branch
git checkout -b new-feature

# Make changes and commit
git add .
git commit -m "Add new feature"

# Update from upstream
git fetch upstream
git merge upstream/main

# Push to your fork
git push origin new-feature

# Now create pull request on GitHub
```

---

# 17. Push, Pull, and Fetch

## Understanding the Commands

### Fetch
- Downloads commits, files, refs from remote
- Does NOT merge anything
- Safe operation

### Pull
- Fetches from remote
- Merges into current branch
- Equivalent to: `fetch` + `merge`

### Push
- Uploads local commits to remote
- Updates remote branch
- Requires write access

## Git Fetch

### Basic Fetch
```bash
# Fetch from origin
git fetch origin

# Fetch all remotes
git fetch --all

# Fetch specific branch
git fetch origin main

# Fetch with tags
git fetch --tags
```

### What Fetch Does

```
Before fetch:
Local:  A → B → C
Remote: A → B → C → D → E

After fetch:
Local:  A → B → C
        origin/main → D → E
```

### After Fetching

```bash
# View what was fetched
git log origin/main

# Compare with local
git log main..origin/main

# Merge if desired
git merge origin/main
```

## Git Pull

### Basic Pull
```bash
# Pull from tracking branch
git pull

# Pull from specific remote/branch
git pull origin main

# Pull with rebase instead of merge
git pull --rebase origin main
```

### What Pull Does

**Pull = Fetch + Merge**

```
Before pull:
Local:  A → B → C
Remote: A → B → C → D → E

After pull:
Local:  A → B → C → D → E
Remote: A → B → C → D → E
```

### Pull with Merge Commit

If local has commits not on remote:

```
Before pull:
Local:  A → B → C → X
Remote: A → B → C → D

After pull:
Local:  A → B → C → X → M
                  ↓     ↗
                  D ----
```

### Pull with Rebase

```bash
# Pull and rebase
git pull --rebase

# Make it default
git config pull.rebase true
```

```
Before pull:
Local:  A → B → C → X
Remote: A → B → C → D

After pull --rebase:
Local:  A → B → C → D → X'
```

## Git Push

### Basic Push
```bash
# Push to tracking branch
git push

# Push to specific remote/branch
git push origin main

# Push new branch and set tracking
git push -u origin feature-branch
# or
git push --set-upstream origin feature-branch
```

### First Push

```bash
# After first commit
git push -u origin main

# -u sets upstream tracking
# Future pushes just need: git push
```

### Force Push

⚠️ **WARNING: Dangerous! Rewrites remote history**

```bash
# Force push (dangerous!)
git push --force origin main

# Safer force push (checks remote)
git push --force-with-lease origin main
```

**When to force push:**
- ✅ On your own feature branch
- ✅ After rebasing your branch
- ❌ NEVER on main/master
- ❌ NEVER on shared branches

### Push All Branches
```bash
# Push all branches
git push --all origin

# Push all tags
git push --tags origin
```

### Delete Remote Branch
```bash
# Delete remote branch
git push origin --delete branch-name

# Or using colon syntax
git push origin :branch-name
```

## Complete Remote Workflow

### Setup
```bash
# Clone repository
git clone https://github.com/user/repo.git
cd repo
```

### Daily Workflow
```bash
# 1. Start day - get latest changes
git pull origin main

# 2. Create feature branch
git checkout -b feature-awesome

# 3. Make changes
echo "code" > feature.js
git add feature.js
git commit -m "Add awesome feature"

# 4. Push feature branch
git push -u origin feature-awesome

# 5. Get updates from main
git checkout main
git pull origin main

# 6. Update feature branch
git checkout feature-awesome
git merge main

# 7. Push updates
git push

# 8. Create pull request (on GitHub)

# 9. After merge, cleanup
git checkout main
git pull
git branch -d feature-awesome
git push origin --delete feature-awesome
```

## Handling Conflicts on Pull

```bash
# Try to pull
git pull origin main

# If conflicts:
# 1. Git marks conflicts in files
# 2. Resolve conflicts
nano conflicted-file.txt

# 3. Stage resolved files
git add conflicted-file.txt

# 4. Complete merge
git commit

# 5. Push
git push origin main
```

## Tracking Branches

### Set Upstream
```bash
# Set tracking for current branch
git branch --set-upstream-to=origin/main

# Or during push
git push -u origin main
```

### View Tracking
```bash
# View tracking information
git branch -vv

# Output:
# * main abc1234 [origin/main] Latest commit
#   feature def5678 [origin/feature: ahead 2] Feature work
```

### Unset Tracking
```bash
# Remove upstream
git branch --unset-upstream
```

## Comparing Local and Remote

```bash
# Fetch first
git fetch origin

# Compare branches
git diff main origin/main

# Show commits not pushed
git log origin/main..main

# Show commits not pulled
git log main..origin/main
```

---

# 18. Pull Requests

## What is a Pull Request?

A **pull request** (PR) is a request to merge your changes into another branch (usually main). It enables:
- Code review before merging
- Discussion of changes
- Automated testing
- Team collaboration

### GitHub Terminology
- **Pull Request** (GitHub, Gitea)
- **Merge Request** (GitLab, Gitea)

Same concept, different names!

## Pull Request Workflow

### Step 1: Create Feature Branch
```bash
# Create and switch to feature branch
git checkout -b feature-new-login

# Make changes
echo "login code" > login.js

# Commit changes
git add login.js
git commit -m "Add new login functionality"
```

### Step 2: Push Branch
```bash
# Push feature branch to remote
git push -u origin feature-new-login
```

### Step 3: Create Pull Request
On GitHub/GitLab:
1. Go to repository page
2. Click "New Pull Request" or "New Merge Request"
3. Select branches:
   - Base: main
   - Compare: feature-new-login
4. Add title and description
5. Click "Create Pull Request"

### Step 4: Code Review
- Reviewers comment on code
- You make requested changes:
```bash
# Make changes
vim login.js

# Commit and push
git add login.js
git commit -m "Address review comments"
git push
```

### Step 5: Merge Pull Request
Once approved:
1. Click "Merge Pull Request"
2. Choose merge method:
   - Create merge commit
   - Squash and merge
   - Rebase and merge
3. Confirm merge
4. Delete branch (optional)

### Step 6: Update Local Repository
```bash
# Switch to main
git checkout main

# Pull merged changes
git pull origin main

# Delete local feature branch
git branch -d feature-new-login
```

## Pull Request Best Practices

### Writing Good PRs

✅ **DO:**
- Small, focused changes
- Clear, descriptive title
- Detailed description
- Link to issue/ticket
- Include screenshots for UI changes
- Test before creating PR
- Respond to feedback promptly

❌ **DON'T:**
- Massive changes
- Vague descriptions
- Mix unrelated changes
- Leave merge conflicts
- Ignore reviewer comments

### Good PR Description Template
```markdown
## What does this PR do?
Brief description of changes

## Why is this needed?
Explain the problem being solved

## How to test?
1. Step 1
2. Step 2
3. Expected result

## Screenshots (if applicable)
[Add screenshots]

## Related Issues
Closes #123
```

### Reviewing Pull Requests

**As Reviewer:**
- Test the code
- Check for bugs
- Verify tests pass
- Review code style
- Suggest improvements
- Be constructive

**Comments:**
```
✅ Good: "Consider using Array.map() here for better readability"
❌ Bad: "This code is terrible"
```

## Draft Pull Requests

Create PR early for feedback:

```bash
# Create draft PR on GitHub
# Mark as "Draft" or add "WIP:" to title

# Continue working
git add .
git commit -m "More work"
git push

# Mark as ready when done
# Remove "WIP:" or mark as "Ready for review"
```

## Handling PR Conflicts

If main branch changes while your PR is open:

```bash
# Update your branch
git checkout feature-branch

# Option 1: Merge main
git merge main
git push

# Option 2: Rebase on main (cleaner)
git fetch origin
git rebase origin/main
git push --force-with-lease
```

---

# 19. Collaboration Workflows

## Common Git Workflows

### 1. Centralized Workflow

**Best for:** Small teams, simple projects

**How it works:**
- Everyone works on main branch
- Linear history
- Simple but limited

```
main: A → B → C → D → E
```

```bash
# Daily workflow
git pull
# Make changes
git add .
git commit -m "Changes"
git push
```

### 2. Feature Branch Workflow

**Best for:** Most teams

**How it works:**
- Create branch for each feature
- Merge when complete
- Keep main stable

```
main:    A → B → D → F
              ↓     ↗
feature:  C -----

              ↓     ↗
bugfix:   E -----
```

```bash
# Feature workflow
git checkout -b feature/login
# Work on feature
git commit -am "Add login"
git push origin feature/login
# Create PR
# After merge:
git checkout main
git pull
```

### 3. Gitflow Workflow

**Best for:** Scheduled releases

**Branches:**
- **main**: Production code
- **develop**: Development branch
- **feature/***: New features
- **release/***: Release preparation
- **hotfix/***: Emergency fixes

```
main:     v1.0 ------→ v1.1 ------→ v2.0
             ↓           ↑            ↑
develop:  → D1 → D2 → D3 → D4 → D5 → D6
               ↓     ↗        ↓     ↗
feature/a: → F1 → F2        F3 → F4
```

```bash
# Feature
git checkout -b feature/new-feature develop
git commit -am "Work"
git checkout develop
git merge --no-ff feature/new-feature

# Release
git checkout -b release/1.1 develop
# Prepare release
git checkout main
git merge --no-ff release/1.1
git tag -a v1.1
git checkout develop
git merge --no-ff release/1.1

# Hotfix
git checkout -b hotfix/1.1.1 main
# Fix bug
git checkout main
git merge --no-ff hotfix/1.1.1
git tag -a v1.1.1
git checkout develop
git merge --no-ff hotfix/1.1.1
```

### 4. Forking Workflow

**Best for:** Open source projects

**How it works:**
- Fork repository
- Work in your fork
- Submit PR to original

```
Original Repo (upstream)
    ↓ fork
Your Fork (origin)
    ↓ clone
Your Computer
```

```bash
# Fork repo on GitHub

# Clone your fork
git clone https://github.com/you/repo.git

# Add upstream
git remote add upstream https://github.com/original/repo.git

# Create feature branch
git checkout -b feature

# Work and push to your fork
git push origin feature

# Create PR to upstream

# Keep fork updated
git fetch upstream
git checkout main
git merge upstream/main
git push origin main
```

## Team Collaboration Best Practices

### Communication

✅ **DO:**
- Communicate before big changes
- Use clear commit messages
- Document decisions
- Share knowledge

❌ **DON'T:**
- Surprise team with huge changes
- Work in isolation
- Assume others know context

### Branch Management

✅ **DO:**
- Use descriptive branch names
- Delete merged branches
- Keep branches short-lived
- Pull main regularly

❌ **DON'T:**
- Reuse branch names
- Let branches get stale
- Work on main directly

### Code Review

✅ **DO:**
- Review promptly
- Be respectful
- Test changes
- Ask questions

❌ **DON'T:**
- Delay reviews
- Be dismissive
- Approve without checking

### Conflict Prevention

✅ **DO:**
- Pull frequently
- Commit often
- Communicate
- Keep changes small

❌ **DON'T:**
- Go long without pulling
- Make huge changes
- Work in isolation

---

# 20. Best Practices

## Commit Best Practices

### Commit Often
```bash
# Good - small, focused commits
git commit -m "Add user validation"
git commit -m "Update error messages"
git commit -m "Add tests for validation"

# Bad - one huge commit
git commit -m "Added everything"
```

### Write Good Commit Messages

**Format:**
```
Short summary (50 chars max)

More detailed explanation if needed (wrap at 72 chars).
Explain what and why, not how.

- Can use bullet points
- Reference issues: Fixes #123
- Use imperative mood: "Add feature" not "Added feature"
```

**Examples:**

✅ **Good:**
```
Add user authentication feature

Implement login and registration pages with JWT tokens.
Add password hashing with bcrypt.
Include email verification.

Fixes #42
```

❌ **Bad:**
```
Update
```

### Commit Message Conventions

**Conventional Commits:**
```
type(scope): subject

Types:
- feat: New feature
- fix: Bug fix
- docs: Documentation
- style: Formatting
- refactor: Code restructuring
- test: Adding tests
- chore: Maintenance

Examples:
feat(auth): add JWT authentication
fix(api): correct user endpoint response
docs(readme): update installation instructions
```

## Branching Best Practices

### Branch Naming

```
# Feature branches
feature/user-auth
feature/payment-integration
feat/new-dashboard

# Bug fixes
bugfix/login-error
fix/memory-leak
hotfix/critical-security

# Other conventions
{type}/{ticket-number}-{description}
feature/JIRA-123-user-profile
```

### Branch Lifecycle

```bash
# 1. Create from updated main
git checkout main
git pull
git checkout -b feature/new-feature

# 2. Work and commit
git add .
git commit -m "Work on feature"

# 3. Keep updated
git fetch origin
git merge origin/main

# 4. Push and create PR
git push -u origin feature/new-feature

# 5. After merge, delete
git checkout main
git pull
git branch -d feature/new-feature
git push origin --delete feature/new-feature
```

## Repository Management

### .gitignore Best Practices

```
# Be specific
node_modules/
*.log
.env

# Use templates (gitignore.io)

# Commit .gitignore early

# Never commit:
# - Passwords/secrets
# - API keys
# - Build artifacts
# - Dependencies
# - IDE files (use global .gitignore)
```

### README Best Practices

Every project should have README.md:

```markdown
# Project Name

Brief description

## Features
- Feature 1
- Feature 2

## Installation
```bash
npm install
```

## Usage
```bash
npm start
```

## Contributing
Guidelines for contributors

## License
MIT
```

## Git Configuration

### Useful Aliases
```bash
# Add to ~/.gitconfig or use git config --global

git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.st status
git config --global alias.unstage 'reset HEAD --'
git config --global alias.last 'log -1 HEAD'
git config --global alias.visual 'log --graph --oneline --all'
git config --global alias.amend 'commit --amend --no-edit'
```

### User Configuration
```bash
# Identity (required)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Editor
git config --global core.editor "code --wait"

# Default branch
git config --global init.defaultBranch main

# Auto-correct typos
git config --global help.autocorrect 1

# Color output
git config --global color.ui auto
```

---

# 21. Common Workflows

## Starting a New Project

```bash
# 1. Create directory
mkdir my-project
cd my-project

# 2. Initialize Git
git init

# 3. Create .gitignore
curl -L https://www.toptal.com/developers/gitignore/api/python > .gitignore

# 4. Create README
echo "# My Project" > README.md

# 5. Initial commit
git add .
git commit -m "Initial commit"

# 6. Create repo on GitHub

# 7. Add remote and push
git remote add origin https://github.com/user/my-project.git
git push -u origin main
```

## Contributing to Open Source

```bash
# 1. Fork repository on GitHub

# 2. Clone your fork
git clone https://github.com/yourname/project.git
cd project

# 3. Add upstream
git remote add upstream https://github.com/original/project.git

# 4. Create feature branch
git checkout -b fix-bug

# 5. Make changes
# ... edit files ...
git add .
git commit -m "Fix: resolve bug in module X"

# 6. Update from upstream
git fetch upstream
git rebase upstream/main

# 7. Push to your fork
git push origin fix-bug

# 8. Create pull request on GitHub

# 9. Address feedback
# ... make changes ...
git add .
git commit -m "Address review feedback"
git push

# 10. After merge, cleanup
git checkout main
git pull upstream main
git push origin main
git branch -d fix-bug
```

## Maintaining a Fork

```bash
# Keep fork synchronized with upstream

# 1. Fetch upstream
git fetch upstream

# 2. Checkout main
git checkout main

# 3. Merge upstream
git merge upstream/main

# 4. Push to your fork
git push origin main
```

## Hotfix Workflow

```bash
# Emergency fix needed!

# 1. Create hotfix from main
git checkout main
git pull
git checkout -b hotfix/critical-bug

# 2. Fix the bug
# ... fix code ...
git add .
git commit -m "Hotfix: resolve critical security issue"

# 3. Push and create PR
git push -u origin hotfix/critical-bug

# 4. After expedited review, merge to main
git checkout main
git merge hotfix/critical-bug
git push

# 5. Tag the release
git tag -a v1.2.1 -m "Hotfix release 1.2.1"
git push --tags

# 6. Merge back to develop
git checkout develop
git merge hotfix/critical-bug
git push
```

---

# 22. Troubleshooting Guide

## Common Problems and Solutions

### Problem: Committed to Wrong Branch

```bash
# Solution: Move commit to correct branch

# 1. Note commit hash
git log --oneline -1

# 2. Create/switch to correct branch
git checkout -b correct-branch

# 3. Cherry-pick the commit
git cherry-pick abc1234

# 4. Go back and remove from wrong branch
git checkout wrong-branch
git reset --hard HEAD~1
```

### Problem: Need to Undo Last Commit

```bash
# Keep changes (uncommit)
git reset --soft HEAD~1

# Unstage changes
git reset HEAD~1

# Discard changes completely
git reset --hard HEAD~1
```

### Problem: Accidentally Deleted Branch

```bash
# Find commit hash
git reflog

# Recreate branch
git branch branch-name abc1234
```

### Problem: Merge Conflicts

```bash
# 1. See conflicted files
git status

# 2. Open and resolve conflicts
nano file.txt

# 3. Stage resolved files
git add file.txt

# 4. Complete merge
git commit

# OR abort merge
git merge --abort
```

### Problem: Wrong File Committed

```bash
# Remove from last commit
git rm --cached unwanted-file.txt
git commit --amend --no-edit

# Remove from history (dangerous!)
git filter-branch --tree-filter 'rm -f passwords.txt' HEAD
```

### Problem: Need to Change Remote URL

```bash
# View current
git remote -v

# Change URL
git remote set-url origin new-url

# Verify
git remote -v
```

### Problem: Can't Push - Rejected

```bash
# Error: Updates were rejected

# Solution: Pull first
git pull origin main

# If still fails, may need force push
# (only if you're sure!)
git push --force-with-lease
```

### Problem: Detached HEAD State

```bash
# Create branch to save work
git checkout -b new-branch

# Or return to branch
git checkout main
```

### Problem: Large File Error

```bash
# Error: File too large

# Remove from last commit
git rm --cached large-file.bin
git commit --amend

# Add to .gitignore
echo "large-file.bin" >> .gitignore
```

## Recovery Commands

### Undo Working Directory Changes
```bash
# Single file
git restore file.txt

# All files
git restore .

# Older syntax
git checkout -- file.txt
```

### Undo Staged Changes
```bash
# Unstage file
git restore --staged file.txt

# Unstage all
git restore --staged .

# Older syntax
git reset HEAD file.txt
```

### Recover Deleted File
```bash
# If not committed yet
git restore file.txt

# If committed then deleted
git checkout HEAD~1 -- file.txt
```

### Find Lost Commits
```bash
# Use reflog
git reflog

# Recover commit
git checkout abc1234
# or
git cherry-pick abc1234
```

---

# 23. Exercises and Practice

## Exercise 1: Basic Workflow (15 min)

**Goal:** Practice basic Git operations

```bash
# 1. Create repository
mkdir git-practice && cd git-practice
git init

# 2. Create and commit file
echo "Hello Git" > hello.txt
git add hello.txt
git commit -m "Add hello.txt"

# 3. Modify and commit
echo "More content" >> hello.txt
git add hello.txt
git commit -m "Update hello.txt"

# 4. View history
git log --oneline

# 5. Create .gitignore
echo "*.tmp" > .gitignore
git add .gitignore
git commit -m "Add .gitignore"
```

## Exercise 2: Branching (20 min)

**Goal:** Practice branch operations

```bash
# 1. Create feature branch
git checkout -b feature-greeting

# 2. Add feature
echo "def greet(): print('Hello')" > greeting.py
git add greeting.py
git commit -m "Add greeting function"

# 3. Switch to main
git checkout main

# 4. Create another branch
git checkout -b feature-farewell
echo "def goodbye(): print('Bye')" > farewell.py
git add farewell.py
git commit -m "Add farewell function"

# 5. Merge both features
git checkout main
git merge feature-greeting
git merge feature-farewell

# 6. View history
git log --graph --oneline --all
```

## Exercise 3: Conflict Resolution (30 min)

**Goal:** Practice resolving conflicts

```bash
# 1. Setup
git checkout -b branch-a main
echo "Version A" > file.txt
git add file.txt
git commit -m "Add file from branch A"

# 2. Create conflicting change
git checkout -b branch-b main
echo "Version B" > file.txt
git add file.txt
git commit -m "Add file from branch B"

# 3. Merge and resolve
git checkout main
git merge branch-a  # Success
git merge branch-b  # Conflict!

# 4. Resolve conflict
cat file.txt  # View conflict markers
echo "Version Combined" > file.txt
git add file.txt
git commit -m "Resolve merge conflict"
```

## Exercise 4: Remote Operations (30 min)

**Goal:** Practice with remotes

```bash
# 1. Create repo on GitHub

# 2. Add remote
git remote add origin <your-repo-url>

# 3. Push to remote
git push -u origin main

# 4. Create feature branch
git checkout -b feature-remote
echo "remote content" > remote.txt
git add remote.txt
git commit -m "Add remote feature"

# 5. Push feature
git push -u origin feature-remote

# 6. Simulate collaborator changes
# (Use GitHub web interface or clone in different directory)

# 7. Pull changes
git checkout main
git pull origin main
```

## Challenge Projects

### Project 1: Personal Website
```bash
# Create portfolio site with Git
# - Use branches for different sections
# - Practice merging
# - Push to GitHub
# - Use GitHub Pages for hosting
```

### Project 2: Collaboration Simulation
```bash
# With a partner:
# 1. One person creates repo
# 2. Both clone it
# 3. Create features in different branches
# 4. Practice pull requests
# 5. Resolve conflicts together
```

### Project 3: Open Source Contribution
```bash
# Find project on GitHub with "good first issue"
# 1. Fork the repository
# 2. Create feature branch
# 3. Make small improvement
# 4. Create pull request
```

---

# 24. Quick Reference

## Essential Commands

### Repository
```bash
git init                    # Initialize repository
git clone <url>            # Clone repository
git status                 # Check status
```

### Basic Operations
```bash
git add <file>             # Stage file
git add .                  # Stage all files
git commit -m "message"    # Commit changes
git log                    # View history
git diff                   # Show changes
```

### Branching
```bash
git branch                 # List branches
git branch <name>          # Create branch
git checkout <name>        # Switch branch
git checkout -b <name>     # Create and switch
git merge <branch>         # Merge branch
git branch -d <name>       # Delete branch
```

### Remote Operations
```bash
git remote add origin <url>  # Add remote
git push origin <branch>     # Push to remote
git pull origin <branch>     # Pull from remote
git fetch origin             # Fetch updates
git clone <url>              # Clone repository
```

### Undoing Changes
```bash
git restore <file>         # Discard changes
git restore --staged <file> # Unstage file
git reset --soft HEAD~1    # Undo commit (keep changes)
git reset HEAD~1           # Undo commit (unstage)
git reset --hard HEAD~1    # Undo commit (discard)
git revert <commit>        # Revert commit (safe)
```

### Stashing
```bash
git stash                  # Stash changes
git stash list             # List stashes
git stash apply            # Apply latest stash
git stash pop              # Apply and remove stash
git stash drop             # Remove stash
```

### History & Navigation
```bash
git log --oneline          # Compact log
git log --graph --all      # Visual log
git show <commit>          # Show commit
git reflog                 # Show reflog
git checkout <commit>      # View old commit
```

### Configuration
```bash
git config --global user.name "Name"     # Set name
git config --global user.email "email"   # Set email
git config --list                        # List config
```

## Git Cheat Sheet

```
┌─────────────────────────────────────────────────┐
│              GIT WORKFLOW                        │
├─────────────────────────────────────────────────┤
│                                                  │
│  Working Directory → Staging Area → Repository  │
│        (edit)      →   (git add)  → (git commit)│
│                                                  │
└─────────────────────────────────────────────────┘

Common Scenarios:

1. Starting New Project
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <url>
   git push -u origin main

2. Daily Work
   git pull
   git checkout -b feature
   <make changes>
   git add .
   git commit -m "message"
   git push origin feature

3. Before Merge
   git checkout main
   git pull
   git checkout feature
   git merge main
   <resolve conflicts if any>
   git push

4. Emergency Fix
   git stash
   git checkout main
   <fix bug>
   git commit -am "Fix"
   git push
   git checkout -
   git stash pop
```

## Visual Git Reference

```
Branch Structure:
════════════════

main:    A ─── B ─── E ─── F
              │           ╱
feature:      └─ C ─ D ─╯


Merge Types:
═══════════

Fast-Forward:
main:    A ─ B
            └─ C ─ D  → A ─ B ─ C ─ D

Three-Way:
main:    A ─ B ─ C ─ M
            │       ╱
feature:    └─ D ─╯

Rebase:
Before:  A ─ B ─ C
            └─ D ─ E
After:   A ─ B ─ C ─ D' ─ E'
```

---

# FINAL NOTES

## Learning Path

1. **Week 1**: Basics (init, add, commit, status)
2. **Week 2**: Branching (branch, checkout, merge)
3. **Week 3**: Conflicts and stashing
4. **Week 4**: Remote operations (push, pull, PRs)
5. **Week 5**: Advanced (rebase, reflog, bisect)

## Resources

### Official Documentation
- [Git Documentation](https://git-scm.com/doc)
- [Pro Git Book](https://git-scm.com/book/en/v2)

### Practice
- [Learn Git Branching](https://learngitbranching.js.org/)
- [Git Exercises](https://gitexercises.fracz.com/)

### Visualization
- [Git Visualizer](https://git-school.github.io/visualizing-git/)

### Community
- [Stack Overflow](https://stackoverflow.com/questions/tagged/git)
- [Git Discussions](https://github.com/git/git/discussions)

## Key Takeaways

1. **Commit often** - Small, focused commits
2. **Use branches** - Isolate features
3. **Write good messages** - Future you will thank you
4. **Pull before push** - Stay synchronized
5. **Don't panic** - Git has safety nets (reflog!)
6. **Practice** - The more you use Git, the better
7. **Ask for help** - Everyone struggled at first

---

**Remember:** Git is a tool to help you, not hinder you. Master these basics, and you'll be a Git pro in no time!

Good luck with your Git journey! 🚀

---

*End of Complete Git Guide*
*Version 1.0 - Based on Cloud Platform Development Week 4*
