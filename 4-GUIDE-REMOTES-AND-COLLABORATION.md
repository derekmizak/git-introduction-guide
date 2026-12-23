# Complete Git Guide for Students - PART 4
## Remotes and Collaboration

---

# PART 4: REMOTES AND COLLABORATION

**Before you start:** complete Parts 1 and 2. To sign in to GitHub and publish a repository step by step, continue with [Part 5](5-GUIDE-GITHUB-STEP-BY-STEP.md) after section 19.

## Learning Outcomes

After completing this part you will be able to:

- **LO4.1** Explain the relationship between local, remote and remote-tracking branches.
- **LO4.2** Use `fetch`, `pull` and `push`, and predict their effect.
- **LO4.3** Configure remotes and upstream branches.
- **LO4.4** Compare common team workflows and recommend one for a given team.
- **LO4.5** Diagnose common Git problems systematically.

---

# 17. Understanding Remote Repositories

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

# 18. Working with Origin

## What is Origin?

**Origin** is the name that `git clone` gives to the repository you cloned from. When you add your first remote yourself, you choose the name, and `origin` is the usual convention.

**Think of it as:** An alias for the full repository URL.

### Why "Origin"?

- **Convenience**: Shorter than typing full URL
- **Convention**: Standard practice in Git
- **Default**: Used by `git fetch` and others when no upstream is configured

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
git init -b main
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
git switch -c new-feature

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

# 19. Push, Pull, and Fetch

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
- On your own feature branch
- After rebasing your branch
- NEVER on main/master
- NEVER on shared branches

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
git switch -c feature-awesome

# 3. Make changes
echo "code" > feature.js
git add feature.js
git commit -m "Add awesome feature"

# 4. Push feature branch
git push -u origin feature-awesome

# 5. Get updates from main
git switch main
git pull origin main

# 6. Update feature branch
git switch feature-awesome
git merge main

# 7. Push updates
git push

# 8. Create pull request (on GitHub)

# 9. After merge, cleanup
git switch main
git pull
git branch -d feature-awesome
git push origin --delete feature-awesome
```

## Handling Conflicts on Pull

```bash
# Try to pull (--no-rebase = merge if diverged)
git pull --no-rebase origin main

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

# 20. Pull Requests

## What is a Pull Request?

A **pull request** (PR) is a request to merge your changes into another branch (usually main). It enables:
- Code review before merging
- Discussion of changes
- Automated testing
- Team collaboration

### GitHub Terminology
- **Pull Request** (GitHub, Gitea)
- **Merge Request** (GitLab)

Same concept, different names!

## Pull Request Workflow

### Step 1: Create Feature Branch
```bash
# Create and switch to feature branch
git switch -c feature-new-login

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
git switch main

# Pull merged changes
git pull origin main

# Delete local feature branch
git branch -d feature-new-login
```

## Pull Request Best Practices

### Writing Good PRs

**DO:**
- Small, focused changes
- Clear, descriptive title
- Detailed description
- Link to issue/ticket
- Include screenshots for UI changes
- Test before creating PR
- Respond to feedback promptly

**DON'T:**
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
Good: "Consider using Array.map() here for better readability"
Bad: "This code is terrible"
```

## Draft Pull Requests

Create PR early for feedback:

```bash
# On GitHub, open the menu next to "Create pull request"
# and choose "Create draft pull request"
# A draft cannot be merged until it is marked as ready

# Continue working
git add .
git commit -m "More work"
git push

# When done, click "Ready for review" on GitHub
```

## Handling PR Conflicts

If main branch changes while your PR is open:

```bash
# Update your branch
git switch feature-branch

# Option 1: Merge main
git fetch origin
git merge origin/main
git push

# Option 2: Rebase on main (cleaner)
git fetch origin
git rebase origin/main
git push --force-with-lease
```

---

# 21. Collaboration Workflows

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
git switch -c feature/login
# Work on feature
git commit -am "Add login"
git push origin feature/login
# Create PR
# After merge:
git switch main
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
git switch -c feature/new-feature develop
git commit -am "Work"
git switch develop
git merge --no-ff feature/new-feature

# Release
git switch -c release/1.1 develop
# Prepare release
git switch main
git merge --no-ff release/1.1
git tag -a v1.1
git switch develop
git merge --no-ff release/1.1

# Hotfix
git switch -c hotfix/1.1.1 main
# Fix bug
git switch main
git merge --no-ff hotfix/1.1.1
git tag -a v1.1.1
git switch develop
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
git switch -c feature

# Work and push to your fork
git push origin feature

# Create PR to upstream

# Keep fork updated
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

## Team Collaboration Best Practices

### Communication

**DO:**
- Communicate before big changes
- Use clear commit messages
- Document decisions
- Share knowledge

**DON'T:**
- Surprise team with huge changes
- Work in isolation
- Assume others know context

### Branch Management

**DO:**
- Use descriptive branch names
- Delete merged branches
- Keep branches short-lived
- Pull main regularly

**DON'T:**
- Reuse branch names
- Let branches get stale
- Work on main directly

### Code Review

**DO:**
- Review promptly
- Be respectful
- Test changes
- Ask questions

**DON'T:**
- Delay reviews
- Be dismissive
- Approve without checking

### Conflict Prevention

**DO:**
- Pull frequently
- Commit often
- Communicate
- Keep changes small

**DON'T:**
- Go long without pulling
- Make huge changes
- Work in isolation

---

# 22. Best Practices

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

**Good:**
```
Add user authentication feature

Implement login and registration pages with JWT tokens.
Add password hashing with bcrypt.
Include email verification.

Fixes #42
```

**Bad:**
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
git switch main
git pull
git switch -c feature/new-feature

# 2. Work and commit
git add .
git commit -m "Work on feature"

# 3. Keep updated
git fetch origin
git merge origin/main

# 4. Push and create PR
git push -u origin feature/new-feature

# 5. After merge, delete
git switch main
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

````markdown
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
````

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

# Suggest a correction for mistyped commands and ask before running it
git config --global help.autocorrect prompt

# Color output
git config --global color.ui auto
```

---

# 23. Common Workflows

## Starting a New Project

```bash
# 1. Create directory
mkdir my-project
cd my-project

# 2. Initialize Git
git init -b main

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
git switch -c fix-bug

# 5. Make changes
# ... edit files ...
git add .
git commit -m "Fix: resolve bug in module X"

# 6. Update from upstream
git fetch upstream
git rebase upstream/main

# 7. Push to your fork (-u, so that a plain "git push" works in step 9)
git push -u origin fix-bug

# 8. Create pull request on GitHub

# 9. Address feedback
# ... make changes ...
git add .
git commit -m "Address review feedback"
git push

# 10. After merge, cleanup
git switch main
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
git switch main

# 3. Merge upstream
git merge upstream/main

# 4. Push to your fork
git push origin main
```

## Hotfix Workflow

```bash
# Emergency fix needed!

# 1. Create hotfix from main
git switch main
git pull
git switch -c hotfix/critical-bug

# 2. Fix the bug
# ... fix code ...
git add .
git commit -m "Hotfix: resolve critical security issue"

# 3. Push and create PR
git push -u origin hotfix/critical-bug

# 4. After expedited review, merge to main
git switch main
git merge hotfix/critical-bug
git push

# 5. Tag the release
git tag -a v1.2.1 -m "Hotfix release 1.2.1"
git push --tags

# 6. Merge back to develop
git switch develop
git merge hotfix/critical-bug
git push
```

---

# 24. Troubleshooting Guide

## Common Problems and Solutions

### Problem: Committed to Wrong Branch

```bash
# Solution: Move commit to correct branch

# Case A: the correct branch does not exist yet
git branch correct-branch     # New branch keeps the commit
git reset --hard HEAD~1       # Remove it from the current branch
git switch correct-branch

# Case B: the correct branch already exists
git log --oneline -1          # Note the commit hash
git switch correct-branch
git cherry-pick abc1234
git switch wrong-branch
git reset --hard HEAD~1
```

**Note:** `git reset --hard` discards uncommitted changes. Use this only for commits you have not pushed.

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

# Remove from all history (dangerous!): run in a fresh clone
git filter-repo --invert-paths --path passwords.txt
```

See Part 3, Recovering from Accidental Pushes, for the full procedure. Do not use `git filter-branch`: Git's own documentation advises against it.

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

# Solution: Integrate the remote changes, then push again
git pull --no-rebase origin main   # Or: git pull --rebase origin main
git push origin main

# Force push only if you deliberately rewrote your own branch
git push --force-with-lease
```

### Problem: Detached HEAD State

```bash
# Create branch to save work
git switch -c new-branch

# Or return to branch
git switch main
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
# Deleted from the working directory only
git restore file.txt

# Deleted with git rm, not committed yet
git restore --staged --worktree file.txt

# Deletion was committed in the last commit
git restore --source=HEAD~1 file.txt
```

### Find Lost Commits
```bash
# Use reflog
git reflog

# Recover commit
git switch --detach abc1234
# or
git cherry-pick abc1234
```

---

# 25. Exercises and Practice

## Exercise 1: Basic Workflow (15 min)

**Goal:** Practice basic Git operations

```bash
# 1. Create repository
mkdir branch-practice && cd branch-practice
git init -b main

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
git switch -c feature-greeting

# 2. Add feature
echo "def greet(): print('Hello')" > greeting.py
git add greeting.py
git commit -m "Add greeting function"

# 3. Switch to main
git switch main

# 4. Create another branch
git switch -c feature-farewell
echo "def goodbye(): print('Bye')" > farewell.py
git add farewell.py
git commit -m "Add farewell function"

# 5. Merge both features
git switch main
git merge feature-greeting
git merge feature-farewell

# 6. View history
git log --graph --oneline --all
```

## Exercise 3: Conflict Resolution (30 min)

**Goal:** Practice resolving conflicts

```bash
# 1. Setup
git switch -c branch-a main
echo "Version A" > file.txt
git add file.txt
git commit -m "Add file from branch A"

# 2. Create conflicting change
git switch -c branch-b main
echo "Version B" > file.txt
git add file.txt
git commit -m "Add file from branch B"

# 3. Merge and resolve
git switch main
git merge branch-a  # Success
git merge branch-b  # Conflict!

# 4. Resolve conflict
cat file.txt  # View conflict markers
echo "Version Combined" > file.txt
git add file.txt
git commit -m "Resolve merge conflict"
```

## Exercise 4: Remote Operations (30 min)

**Goal:** Practice with remotes. You must be able to sign in to GitHub first: see [section 28](5-GUIDE-GITHUB-STEP-BY-STEP.md#28-account-and-authentication).

```bash
# 1. Create an EMPTY repo on GitHub (no README, .gitignore or license)

# 2. Add remote
git remote add origin <your-repo-url>

# 3. Push to remote
git push -u origin main

# 4. Create feature branch
git switch -c feature-remote
echo "remote content" > remote.txt
git add remote.txt
git commit -m "Add remote feature"

# 5. Push feature
git push -u origin feature-remote

# 6. Simulate collaborator changes
# (Use GitHub web interface or clone in different directory)

# 7. Pull changes
git switch main
git pull origin main
```

## Answers and Checkpoints for Exercises 1 to 4

<details>
<summary>Show checkpoints</summary>

**Exercise 1.** `git rev-list --count HEAD` prints 3, and `git status` reports a clean working tree.

**Exercise 2.** The first merge is a fast-forward, because `main` had not changed. The second creates a merge commit, because `main` had moved in the meantime. The graph therefore shows one fork and one join.

**Exercise 3.** Git reports `CONFLICT (add/add)`, because both branches created `file.txt` and there is no common version of it. After resolution, `git log --merges -1` shows your merge commit, and `file.txt` contains no conflict markers.

**Exercise 4.** After step 5, `git branch -vv` shows an upstream for `main` and `feature-remote`. If nobody changed `main` on the remote, step 7 prints "Already up to date". If you simulated a collaborator, the pull is a fast-forward, because you have no local commits on `main`.

</details>

## Case Studies

Recommend a workflow for each team and give two reasons.

1. Three students build a website in six weeks and deploy it whenever something is finished.
2. A company supports versions 3 and 4 of a desktop program, with quarterly releases.
3. A popular open source library receives changes from hundreds of strangers.

<details>
<summary>Discussion</summary>

1. **Feature branches with pull requests (GitHub flow).** Short branches suit continuous delivery, and reviews share knowledge. Gitflow would add branches without benefit.
2. **Gitflow or release branches.** Several versions need fixes in parallel, and releases require a stabilisation phase. The cost is more merging and a higher risk of forgetting to transfer a fix.
3. **Forking workflow.** Strangers need no write access, and maintainers control what is merged. Automated checks and contribution guidelines are essential at this scale.

These are recommendations, not laws. A good answer connects the workflow to team size, trust, release frequency and the number of supported versions.

</details>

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

# 26. Quick Reference

## Essential Commands

### Repository
```bash
git init -b main           # Initialize repository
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
git switch <name>          # Switch branch
git switch -c <name>       # Create and switch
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
git switch --detach <commit> # View old commit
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
   git init -b main
   git add .
   git commit -m "Initial commit"
   git remote add origin <url>
   git push -u origin main

2. Daily Work
   git pull
   git switch -c feature
   <make changes>
   git add .
   git commit -m "message"
   git push -u origin feature

3. Before Merge
   git switch main
   git pull
   git switch feature
   git merge main
   <resolve conflicts if any>
   git push

4. Emergency Fix
   git stash
   git switch main
   <fix bug>
   git commit -am "Fix"
   git push
   git switch -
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

# Self-Assessment for Part 4

1. What is `origin/main`, and when does it change?
2. After `git fetch`, your files look the same. Did it work?
3. Is `origin` a special name in Git?
4. `git status` says "up to date with origin/main", although a colleague pushed five minutes ago. Explain.
5. Why is pushing to a feature branch, followed by a pull request, preferable to pushing to `main`?
6. When is it acceptable to force push?
7. Your branch is 2 commits ahead and 3 behind its upstream. Which options do you have?
8. A colleague proposes making one large commit at the end of each week. What are the disadvantages?
9. What is the first command you run when something unexpected happens, and why?

<details>
<summary>Show answers</summary>

1. A remote-tracking branch: your local record of where `main` was on `origin` at the last contact. It changes when you fetch, pull or push, not when a colleague pushes.
2. Yes. Fetch updates remote-tracking branches only. Look with `git log main..origin/main`, and integrate with a merge or rebase.
3. No. It is the default name that `git clone` gives to the source. You can rename it.
4. Git compares with the local record `origin/main`, without contacting the server. Run `git fetch` first.
5. Changes are reviewed and tested before they affect everyone, `main` stays usable, and the discussion is documented.
6. On a branch that only you use, for example after rebasing before review, preferably with `--force-with-lease`. Not on shared branches, unless the team has agreed.
7. The branches have diverged. Merge the upstream, or rebase your 2 commits if they are not shared. Do not force push, because that would discard the 3 commits.
8. It is hard to review, to revert in part and to search with `git bisect`. Work remains unsaved for days, and conflicts grow with the time since the last integration.
9. `git status`. It changes nothing, shows the branch and any merge or rebase in progress, and usually suggests the next command.

</details>

## Sources and Further Reading

- Chacon and Straub (2014), [chapter 5, "Distributed Git"](https://git-scm.com/book/en/v2/Distributed-Git-Distributed-Workflows)
- Driessen (2010), [A successful Git branching model](https://nvie.com/posts/a-successful-git-branching-model/), including the author's later note
- GitHub, [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)

Full details are in [REFERENCES.md](REFERENCES.md).

---

*Continue to [Part 5](5-GUIDE-GITHUB-STEP-BY-STEP.md) for GitHub step by step*
