# Complete Git Guide for Students - PART 1
## Fundamentals

---

# TABLE OF CONTENTS

## Part 1: Fundamentals
1. [Introduction to Git](#1-introduction-to-git)
2. [Getting Started](#2-getting-started)
3. [Git Basics](#3-git-basics)
4. [Understanding Git Areas](#4-understanding-git-areas)
5. [Working with Files](#5-working-with-files)
6. [Viewing History](#6-viewing-history)

## Part 2: Branching and Merging
7. [Branching Fundamentals](2-GUIDE-BRANCHING-AND-MERGING.md#7-branching-fundamentals)
8. [Understanding HEAD](2-GUIDE-BRANCHING-AND-MERGING.md#8-understanding-head)
9. [Merging Strategies](2-GUIDE-BRANCHING-AND-MERGING.md#9-merging-strategies)
10. [Resolving Conflicts](2-GUIDE-BRANCHING-AND-MERGING.md#10-resolving-conflicts)

## Part 3: Undoing Changes and Recovery
11. [Stashing](3-GUIDE-UNDOING-AND-RECOVERY.md#11-stashing)
12. [Resetting and Reverting](3-GUIDE-UNDOING-AND-RECOVERY.md#12-resetting-and-reverting)
13. [Git Reflog](3-GUIDE-UNDOING-AND-RECOVERY.md#13-git-reflog)
14. [Navigation Through History](3-GUIDE-UNDOING-AND-RECOVERY.md#14-navigation-through-history)
15. [Handling Diverged Branches](3-GUIDE-UNDOING-AND-RECOVERY.md#15-handling-diverged-branches)
16. [Recovering from Accidental Pushes](3-GUIDE-UNDOING-AND-RECOVERY.md#16-recovering-from-accidental-pushes)

## Part 4: Remotes and Collaboration
17. [Understanding Remote Repositories](4-GUIDE-REMOTES-AND-COLLABORATION.md#17-understanding-remote-repositories)
18. [Working with Origin](4-GUIDE-REMOTES-AND-COLLABORATION.md#18-working-with-origin)
19. [Push, Pull, and Fetch](4-GUIDE-REMOTES-AND-COLLABORATION.md#19-push-pull-and-fetch)
20. [Pull Requests](4-GUIDE-REMOTES-AND-COLLABORATION.md#20-pull-requests)
21. [Collaboration Workflows](4-GUIDE-REMOTES-AND-COLLABORATION.md#21-collaboration-workflows)
22. [Best Practices](4-GUIDE-REMOTES-AND-COLLABORATION.md#22-best-practices)
23. [Common Workflows](4-GUIDE-REMOTES-AND-COLLABORATION.md#23-common-workflows)
24. [Troubleshooting Guide](4-GUIDE-REMOTES-AND-COLLABORATION.md#24-troubleshooting-guide)
25. [Exercises and Practice](4-GUIDE-REMOTES-AND-COLLABORATION.md#25-exercises-and-practice)
26. [Quick Reference](4-GUIDE-REMOTES-AND-COLLABORATION.md#26-quick-reference)

## Part 5: GitHub Step by Step
27. [Git and GitHub](5-GUIDE-GITHUB-STEP-BY-STEP.md#27-git-and-github)
28. [Account and Authentication](5-GUIDE-GITHUB-STEP-BY-STEP.md#28-account-and-authentication)
29. [Publishing Your First Repository](5-GUIDE-GITHUB-STEP-BY-STEP.md#29-publishing-your-first-repository)
30. [Planning Work with Issues](5-GUIDE-GITHUB-STEP-BY-STEP.md#30-planning-work-with-issues)
31. [Pull Requests and Code Review](5-GUIDE-GITHUB-STEP-BY-STEP.md#31-pull-requests-and-code-review)
32. [Automated Checks with GitHub Actions](5-GUIDE-GITHUB-STEP-BY-STEP.md#32-automated-checks-with-github-actions)
33. [Protecting Main](5-GUIDE-GITHUB-STEP-BY-STEP.md#33-protecting-main)
34. [Forks and Open Source](5-GUIDE-GITHUB-STEP-BY-STEP.md#34-forks-and-open-source)

## Part 6: Git Internals and Further Tools
35. [The Object Model](6-GUIDE-GIT-INTERNALS.md#35-the-object-model)
36. [References, HEAD and the Index](6-GUIDE-GIT-INTERNALS.md#36-references-head-and-the-index)
37. [Tags and Releases](6-GUIDE-GIT-INTERNALS.md#37-tags-and-releases)
38. [Worktrees](6-GUIDE-GIT-INTERNALS.md#38-worktrees)
39. [Large Files](6-GUIDE-GIT-INTERNALS.md#39-large-files)
40. [Submodules](6-GUIDE-GIT-INTERNALS.md#40-submodules)

## Part 7: Security Best Practices and Tools
41. [Threats: What Can Go Wrong](7-GUIDE-SECURITY-BEST-PRACTICES.md#41-threats-what-can-go-wrong)
42. [Never Commit Secrets](7-GUIDE-SECURITY-BEST-PRACTICES.md#42-never-commit-secrets)
43. [Finding Secrets with Tools](7-GUIDE-SECURITY-BEST-PRACTICES.md#43-finding-secrets-with-tools)
44. [Responding to a Leak](7-GUIDE-SECURITY-BEST-PRACTICES.md#44-responding-to-a-leak)
45. [Testing Code and Dependencies](7-GUIDE-SECURITY-BEST-PRACTICES.md#45-testing-code-and-dependencies)
46. [Securing Your GitHub Repository](7-GUIDE-SECURITY-BEST-PRACTICES.md#46-securing-your-github-repository)
47. [Signing Commits](7-GUIDE-SECURITY-BEST-PRACTICES.md#47-signing-commits)

See the [README](README.md) for the course outcomes and the suggested weekly plan.

---

# PART 1: FUNDAMENTALS

**Before you start:** you need a terminal and a text editor. No Git knowledge is assumed.

## Learning Outcomes

After completing this part you will be able to:

- **LO1.1** Explain what a distributed version control system does and why teams use one.
- **LO1.2** Install and configure Git, and create or clone a repository.
- **LO1.3** Describe the working directory, staging area and repository, and predict how commands move changes between them.
- **LO1.4** Record focused commits with informative messages.
- **LO1.5** Exclude files with `.gitignore`.
- **LO1.6** Investigate history with `git log`, `git show` and `git diff`.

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

### 6. **Recovery**
Every clone contains the full history. Once you push to a remote or clone elsewhere, a lost computer does not mean lost work. A repository that exists only on your laptop is not a backup.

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
3. **Strong Integrity**: Every object is identified by a cryptographic hash of its content, so corruption or alteration is detectable. The default is SHA-1, which is no longer considered collision resistant; Git uses a hardened implementation and also supports SHA-256
4. **Non-linear Development**: Powerful branching and merging capabilities

### Git vs Other Version Control Systems

| Feature | Git | SVN | CVS |
|---------|-----|-----|-----|
| Type | Distributed | Centralized | Centralized |
| Speed | Very Fast | Moderate | Slow |
| Offline Work | Yes | Limited | No |
| Branches | Lightweight names for commits | Directory copies on the server | Per-file branch tags |

---

# 2. Getting Started

## Installation

[SETUP.md](SETUP.md) explains the installation of all course tools on Windows and macOS. The short version for Git alone:

### Windows
1. Download from [git-scm.com](https://git-scm.com), or run `winget install --id Git.Git -e --source winget` in PowerShell
2. Run the installer and keep the default settings
3. Open **Git Bash** from the Start menu, and use it for all commands in this course
4. Verify: type `git --version`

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

Without this setting, Git 2.x may name the first branch `master`. This guide uses `main` throughout and passes `-b main` to `git init` (Git 2.28+) so that the commands work with either configuration.

### Set Default Text Editor (Optional)
```bash
# For VS Code
git config --global core.editor "code --wait"   # macOS: see SETUP.md, step 4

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

Run only the line-ending command for your own system. On Windows, the message "LF will be replaced by CRLF" is then information, not an error.

## Creating a Repository

### Method 1: Initialize a New Repository

Create a Git repository in an existing directory:

```bash
# Navigate to your project directory
cd my-project

# Initialize Git repository
git init -b main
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
git init -b main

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

# Stage all changes in the current directory and below
git add .

# Stage all changes in the whole repository (new, modified, deleted)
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

**Good commit messages:**
```
Add user authentication feature
Fix login bug when password contains special characters
Update README with installation instructions
Refactor database connection logic
```

**Bad commit messages:**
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
- Use the imperative mood: "Fix bug" not "Fixed bug"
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
git add .               # Stage all changes in this directory and below
git add -A              # Stage all changes in the whole repository
git add -u              # Stage tracked files only (no new files)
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
curl -L https://www.toptal.com/developers/gitignore/api/python,node,visualstudiocode > .gitignore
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
echo ".DS_Store" >> ~/.gitignore_global      # macOS
echo "Thumbs.db" >> ~/.gitignore_global      # Windows
echo "desktop.ini" >> ~/.gitignore_global    # Windows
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

## Understanding git show - Inspecting Commits

### What is git show?

`git show` is your window into any commit in your repository's history. Think of it as a "magnifying glass" that lets you examine exactly what changed in a specific commit, including the full content of those changes.

**Why it's important:**
- Review what you or teammates did in specific commits
- Understand changes before applying them
- Debug when something broke
- Learn from historical code

### Basic git show Usage

```bash
# Show the most recent commit
git show

# Show a specific commit
git show abc1234

# Show a commit using full hash
git show 1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b
```

**What you see:**
```
commit abc1234567890... (the full hash)
Author: Your Name <your.email@example.com>
Date:   Mon Jan 15 10:30:00 2024 +0100

    Add user authentication feature

diff --git a/auth.js b/auth.js
new file mode 100644
index 0000000..1234567
--- /dev/null
+++ b/auth.js
@@ -0,0 +1,10 @@
+function authenticate(user, password) {
+  // authentication logic
+  return true;
+}
```

### Using HEAD References

This is where `git show` becomes really powerful for students!

#### What is HEAD?

HEAD is a pointer to your current commit. Think of it like a "you are here" marker in your commit history.

```bash
# Show current commit (where HEAD points)
git show HEAD

# Show the commit before HEAD (parent)
git show HEAD~1
# or simply
git show HEAD~

# Show 2 commits before HEAD
git show HEAD~2

# Show 3 commits before HEAD
git show HEAD~3

# Show 5 commits before HEAD
git show HEAD~5
```

**Visual explanation:**
```
Commits:  A → B → C → D → E ← HEAD (current)
          ↑   ↑   ↑   ↑   ↑
HEAD~4 ───┘   │   │   │   │
HEAD~3 ───────┘   │   │   │
HEAD~2 ───────────┘   │   │
HEAD~1 ───────────────┘   │
HEAD ─────────────────────┘
```

### Practical Examples with git show HEAD

#### Example 1: Review What You Just Committed

```bash
# You just made a commit
git commit -m "Fix login bug"

# Immediately review what you committed
git show HEAD

# This shows:
# - Commit message
# - Author and date
# - All changes (diff)
```

**Use case:** Double-check you committed the right changes before pushing.

#### Example 2: Check Previous Work

```bash
# What did I do in the commit before my last one?
git show HEAD~1

# What about 3 commits ago?
git show HEAD~3

# Compare with current
git show HEAD
```

**Use case:** Reviewing your recent work history without scrolling through logs.

#### Example 3: Review Specific Files

```bash
# Show how a specific file looked in HEAD
git show HEAD:path/to/file.js

# Show how it looked 3 commits ago
git show HEAD~3:path/to/file.js

# Show changes to specific file in last commit
git show HEAD -- filename.txt
```

**Use case:** Track how a specific file evolved over time.

#### Example 4: Debugging - When Did It Break?

**Scenario:** Your code is broken now, but it worked 5 commits ago. Let's investigate:

```bash
# Check current state
git show HEAD:app.js

# Check 2 commits ago
git show HEAD~2:app.js

# Check 5 commits ago (when it still worked)
git show HEAD~5:app.js

# If HEAD~2 is broken too, inspect the commits in between
git show HEAD~4
git show HEAD~3
git show HEAD~2
```

### Advanced git show Options

```bash
# Show only the commit message and stats
git show HEAD --stat

# Show only file names that changed
git show HEAD --name-only

# Show file names with status (Added, Modified, Deleted)
git show HEAD --name-status

# Don't show the diff, just commit info
git show HEAD --no-patch

# Show with more context lines
git show HEAD -U10  # 10 lines of context
```

### Complete Workflow Example

```bash
# Scenario: Reviewing your last 3 commits

# 1. See what you just committed
git show HEAD
# Shows: Latest commit with full diff

# 2. Check the commit before that
git show HEAD~1
# Shows: Previous commit

# 3. And the one before that
git show HEAD~2
# Shows: Commit from 2 commits ago

# 4. Compare them
git show HEAD --stat     # What files in latest?
git show HEAD~1 --stat   # What files in previous?

# 5. Look at a specific file's evolution
git show HEAD:README.md
git show HEAD~2:README.md
```

### When to Use git show

**Use git show when:**
- You want to see what's in a specific commit
- Reviewing someone else's work
- Debugging when something broke
- Learning from past changes
- Preparing to cherry-pick or revert

---

## Mastering git diff - Comparing Changes

### What is git diff?

`git diff` shows the **differences** between various states of your repository. It's like a "spot the difference" game for your code, showing exactly what lines were added, removed, or modified.

**Why it's crucial:**
- Review changes before committing
- See what teammates changed
- Understand what's different between branches
- Catch mistakes before they become commits

### Understanding git diff Output

When you run `git diff`, you see something like this:

```diff
diff --git a/app.js b/app.js
index abc1234..def5678 100644
--- a/app.js
+++ b/app.js
@@ -10,6 +10,7 @@ function calculateTotal(items) {
   let total = 0;
   for (let item of items) {
-    total += item.price;
+    total += item.price * item.quantity;
+    console.log(`Added ${item.name}`);
   }
   return total;
 }
```

**Breaking it down:**
- `---` shows the old version of the file
- `+++` shows the new version of the file
- `-` (red) = lines removed
- `+` (green) = lines added
- Lines without +/- are context (unchanged)
- `@@ -10,6 +10,7 @@` shows the start line and number of lines (old file, new file)

### Basic git diff Commands

#### 1. See Unstaged Changes

```bash
# Show all unstaged changes in working directory
git diff

# What it shows:
# Changes you made but haven't staged with 'git add'
```

**Workflow example:**
```bash
# Edit a file
echo "new feature" >> app.js

# See what changed
git diff

# Output shows exactly what you added/removed
```

#### 2. See Staged Changes

```bash
# Show changes that are staged for commit
git diff --staged
# or
git diff --cached

# What it shows:
# Changes you staged with 'git add' that will go in next commit
```

**Workflow example:**
```bash
# Edit and stage file
echo "new feature" >> app.js
git add app.js

# See what you're about to commit
git diff --staged

# This is what will be in your commit!
```

#### 3. See All Changes (Staged + Unstaged)

```bash
# See both staged and unstaged changes
git diff HEAD

# What it shows:
# Everything different from last commit
```

### Comparing Specific Things

#### Compare With Previous Commits

```bash
# Compare working directory with HEAD
git diff HEAD

# Compare with previous commit
git diff HEAD~1

# Compare with 3 commits ago
git diff HEAD~3

# Compare two specific commits
git diff abc1234 def5678
```

**Practical example:**
```bash
# "What changed since my last commit?"
git diff HEAD

# "What changed since 2 commits ago?"
git diff HEAD~2

# "Show me everything I've done today"
git diff HEAD~5  # If you made 5 commits today
```

#### Compare Specific Files

```bash
# Diff for one file (unstaged changes)
git diff app.js

# Diff for one file (staged changes)
git diff --staged app.js

# Compare file between two commits
git diff HEAD~3 HEAD -- app.js

# Compare file with specific commit
git diff abc1234 -- app.js
```

#### Compare Branches

```bash
# Difference between two branches
git diff main feature

# Same as above (two dots compare the two branch tips)
git diff main..feature

# What changed in feature since branching from main
git diff main...feature
```

### Real-World Scenarios

#### Scenario 1: Before Committing

**Best Practice:** Always check what you're committing!

```bash
# Made changes to multiple files
git status  # Shows which files changed

# Review unstaged changes
git diff

# Stage files
git add app.js config.js

# Review what you're about to commit
git diff --staged

# Looks good? Commit!
git commit -m "Add new feature"
```

#### Scenario 2: Understanding Your Changes

```bash
# You've been coding for a while...
# "What did I change again?"

# See all your changes
git diff HEAD

# Too much? Check one file at a time
git diff HEAD -- app.js
git diff HEAD -- utils.js

# Just want file names?
git diff HEAD --name-only
```

#### Scenario 3: Reviewing Teammate's Work

```bash
# Teammate pushed to feature branch
git fetch origin

# What did they change since branching from main?
# (Three dots. Two dots would also show newer changes on main.)
git diff main...origin/feature-branch

# Check specific file they changed
git diff main...origin/feature-branch -- important-file.js

# Get just the file names
git diff --name-only main...origin/feature-branch
```

#### Scenario 4: Finding When Something Broke

```bash
# Code worked 5 commits ago but is broken in HEAD
# Find what changed

# See all changes
git diff HEAD~5 HEAD

# Too much output? Check specific file
git diff HEAD~5 HEAD -- broken-file.js

# Narrow it down commit by commit
git diff HEAD~5 HEAD~4
git diff HEAD~4 HEAD~3
git diff HEAD~3 HEAD~2
# Found it!
```

### Useful git diff Options

```bash
# Show statistics (files changed, insertions, deletions)
git diff --stat

# Show only file names
git diff --name-only

# Show file names with status (M=modified, A=added, D=deleted)
git diff --name-status

# Ignore whitespace changes
git diff -w

# Show changes in a specific directory
git diff HEAD -- src/

# Colorized, word-level diff
git diff --word-diff

# More context lines
git diff -U10  # 10 lines of context instead of 3
```

### Combining git diff with git show

These commands work great together!

```bash
# See what's in the last commit
git show HEAD

# See how current state differs from last commit
git diff HEAD

# See the commit 3 before the latest one
git show HEAD~3

# See how current state differs from 3 commits ago
git diff HEAD~3
```

### Complete Student Workflow Example

**Scenario:** You're working on a feature and want to review your progress

```bash
# 1. Check current status
git status

# 2. See what you've changed (not yet staged)
git diff

# Output shows:
# - Lines you added (green +)
# - Lines you removed (red -)
# - Context around changes

# 3. Stage some changes
git add app.js

# 4. Review what you're about to commit
git diff --staged

# 5. Make more changes to another file
echo "more code" >> utils.js

# 6. See all changes (staged + unstaged)
git diff HEAD

# 7. Commit the staged changes
git commit -m "Add new feature to app.js"

# 8. Review what you just committed
git show HEAD

# 9. See how your working directory differs from your new commit
git diff HEAD

# Only utils.js shows up (not committed yet)
```

### Quick Reference: git show vs git diff

| Command | What It Shows | When to Use |
|---------|---------------|-------------|
| `git show HEAD` | Complete commit with changes | Review a finished commit |
| `git show HEAD~3` | Commit from 3 commits ago | Check old work |
| `git diff` | Unstaged changes | Before `git add` |
| `git diff --staged` | Staged changes | Before `git commit` |
| `git diff HEAD` | All changes since last commit | Overall progress |
| `git diff HEAD~3` | Changes since 3 commits ago | See recent progress |
| `git diff main feature` | Differences between branches | Compare branches |

### Pro Tips for Students

1. **Always diff before committing:**
   ```bash
   git diff --staged
   ```
   Catches mistakes before they're permanent!

2. **Use HEAD~ to review recent work:**
   ```bash
   git show HEAD    # What I just did
   git show HEAD~1  # What I did before that
   git show HEAD~2  # What I did before that
   ```

3. **Combine with other commands:**
   ```bash
   git diff HEAD --name-only    # What files changed?
   git diff HEAD --stat         # Summary of changes
   git diff HEAD -- app.js      # Check one file
   ```

4. **When debugging:**
   ```bash
   # Start broad
   git diff HEAD~5 --stat

   # Narrow down
   git diff HEAD~3 HEAD~2 -- problematic-file.js
   ```

---

# Lab 1: Build a Clean History (60 min)

**Outcomes:** LO1.2 to LO1.6

### Task 1: Setup

```bash
git init -b main lab1
cd lab1
printf '# Study Notes\n\n## Git\n' > notes.md
echo "Buy coffee" > private.txt
echo "debug output" > run.log
```

### Task 2: Ignore First

Create a `.gitignore` that excludes `private.txt` and every `.log` file. Commit only `.gitignore`. Then commit `notes.md` separately.

### Task 3: Two Changes, Two Commits

```bash
echo "- A commit is a snapshot" >> notes.md
echo "Read chapter 1" > todo.md
```

Commit these as **two** commits, each with one purpose.

### Task 4: Predict the Three Diffs

```bash
echo "- The index is the next commit" >> notes.md
git add notes.md
echo "- HEAD is the current commit" >> notes.md
```

Before running them, write down which of the two new lines each command shows: `git diff`, `git diff --staged`, `git diff HEAD`.

### Task 5: Correct a Message

Run `git commit -m "Updaet notes"`, then correct the message without creating an additional commit. Which change is still uncommitted?

### Task 6: Question the History

Using only Git commands, find: (a) the number of commits, (b) the commit that introduced the text "snapshot", (c) the files changed by the second commit.

<details>
<summary>Solutions</summary>

**Task 2**

```bash
printf 'private.txt\n*.log\n' > .gitignore
git add .gitignore
git commit -m "Ignore private notes and logs"
git add notes.md
git commit -m "Add study notes"
git status --short              # Prints nothing
```

**Task 3**

```bash
git add notes.md
git commit -m "Describe commits in notes"
git add todo.md
git commit -m "Add reading list"
```

Separate commits can be understood, reviewed and reverted independently.

**Task 4.** `git diff` shows only the HEAD line (working directory compared with index). `git diff --staged` shows only the index line (index compared with last commit). `git diff HEAD` shows both. The same file is staged *and* modified, because staging takes a copy of the content at that moment.

**Task 5**

```bash
git commit -m "Updaet notes"
git commit --amend -m "Explain the index in notes"
git status --short              #  M notes.md
```

The HEAD line is still uncommitted. Amending is acceptable here because the commit has not been shared.

**Task 6**

```bash
git rev-list --count HEAD                   # 5
git log --oneline -S "snapshot"             # Describe commits in notes
git show --name-only --format=%s HEAD~3     # Add study notes, notes.md
```

With five commits, `HEAD` is the fifth and `HEAD~3` the second.

</details>

---

# Self-Assessment for Part 1

Answer in writing before you open the answers.

1. In what sense is Git *distributed*? Name one practical advantage.
2. Why does Git have a staging area instead of committing every changed file?
3. You edit a file, run `git add`, edit it again and commit. Which version is in the commit?
4. You add `config.txt` to `.gitignore`, but `git status` still reports changes in it. Why, and what is the solution?
5. Which Git commands need a network connection, and which do not?
6. Improve this commit message: "fixed stuff".
7. Which command shows exactly what your next commit will contain?
8. Is a Git repository on your laptop a backup?
9. `git restore notes.md` removed an hour of work. Can the reflog bring it back?

<details>
<summary>Show answers</summary>

1. Every clone contains the complete history, not only the latest files. You can commit, compare and branch offline, and each clone can restore the project if the server fails.
2. It lets you choose what belongs together, so that one commit has one purpose even if you changed several things at once.
3. The version at the time of `git add`. The second edit remains unstaged until you add it.
4. The file is already tracked, and ignore rules affect only untracked files. Run `git rm --cached config.txt` and commit. The file stays on your disk but remains in older commits.
5. `git commit` works entirely on your computer. Only commands that exchange data with a remote, such as `clone`, `fetch`, `pull` and `push`, need the network.
6. A good message names the change and, if needed, the reason. Example: "Reject empty usernames at login", followed by a body such as "The form accepted an empty name and created unusable accounts."
7. `git diff --staged`.
8. Not by itself. If the disk fails, the repository is lost. It becomes part of a backup once it is pushed or copied elsewhere, and even then only committed work is included.
9. No. The reflog records commits, not uncommitted edits. If you had staged the content, `git fsck --lost-found` might find the blob. Your editor's local history is another chance.

</details>

## Sources and Further Reading

- Chacon and Straub (2014), [chapters 1 and 2](https://git-scm.com/book/en/v2)
- Spinellis (2012), a two-page overview of Git
- Perez De Rosso and Jackson (2013), on why the staging area confuses users
- Beams, [How to Write a Git Commit Message](https://cbea.ms/git-commit/)

Full details are in [REFERENCES.md](REFERENCES.md).

---

*End of Part 1*
*Continue to [Part 2: Branching and Merging](2-GUIDE-BRANCHING-AND-MERGING.md)*
