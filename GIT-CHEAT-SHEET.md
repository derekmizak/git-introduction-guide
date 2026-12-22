# Git Command Cheat Sheet
## Quick Reference for All Git Commands

---

## SETUP & CONFIGURATION

### Installation Check
```bash
git --version                          # Check Git version
git help <command>                     # Get help for command
```

### Initial Configuration
```bash
git config --global user.name "Name"           # Set username
git config --global user.email "email"         # Set email
git config --global init.defaultBranch main    # Set default branch name
git config --global core.editor "code --wait"  # Set editor (VS Code)
git config --list                              # View all settings
git config user.name                           # View specific setting
```

---

## REPOSITORY BASICS

### Creating Repositories
```bash
git init -b main                      # Initialize new repository
git clone <url>                       # Clone remote repository
git clone <url> <directory>           # Clone into specific directory
```

### Basic Workflow
```bash
git status                            # Check repository status
git add <file>                        # Stage specific file
git add .                             # Stage all files
git add -A                            # Stage all (including deletions)
git add -p                            # Interactive staging
git commit -m "message"               # Commit with message
git commit                            # Commit (opens editor)
git commit -a -m "message"            # Commit all tracked files
git commit --amend                    # Modify last commit
git commit --amend --no-edit          # Amend without changing message
```

---

## VIEWING CHANGES

### Status & Differences
```bash
git status                            # Show working directory status
git diff                              # Show unstaged changes
git diff --staged                     # Show staged changes
git diff --cached                     # Same as --staged
git diff <file>                       # Show changes in specific file
git diff <commit1> <commit2>          # Compare commits
git diff <branch1> <branch2>          # Compare branches
```

### History
```bash
git log                               # Show commit history
git log --oneline                     # Compact one-line log
git log --graph --oneline --all       # Visual branch history
git log -n 5                          # Show last 5 commits
git log --since="2 weeks ago"         # Commits from last 2 weeks
git log --author="Name"               # Commits by author
git log --grep="keyword"              # Search commit messages
git log -- <file>                     # Commits affecting file
git log -p                            # Show patch/changes
git log --stat                        # Show file statistics
git show <commit>                     # Show specific commit
git show <commit>:<file>              # Show file from commit
git blame <file>                      # Show who changed each line
```

---

## BRANCHING

### Creating & Switching
```bash
git branch                            # List local branches
git branch -a                         # List all branches (including remote)
git branch -v                         # List with last commit
git branch <name>                     # Create branch
git switch <name>                     # Switch branch (Git 2.23+)
git switch -c <name>                  # Create and switch (Git 2.23+)
git switch --detach <commit>       # Go to a commit (detached HEAD)
git checkout <name>                   # Switch to branch (older)
git checkout -b <name>                # Create and switch (older)
```

### Merging & Rebasing
```bash
git merge <branch>                    # Merge branch into current
git merge --no-ff <branch>            # Merge with commit (no fast-forward)
git merge --squash <branch>           # Squash merge
git rebase <branch>                   # Rebase current onto branch
git rebase -i HEAD~3                  # Interactive rebase (last 3 commits)
git rebase --continue                 # Continue after resolving conflicts
git rebase --abort                    # Cancel rebase
```

### Deleting Branches
```bash
git branch -d <name>                  # Delete merged branch
git branch -D <name>                  # Force delete branch
git push origin --delete <branch>     # Delete remote branch
```

---

## REMOTE OPERATIONS

### Remote Management
```bash
git remote                            # List remotes
git remote -v                         # List remotes with URLs
git remote add <name> <url>           # Add remote
git remote remove <name>              # Remove remote
git remote rename <old> <new>         # Rename remote
git remote show <name>                # Show remote details
git remote set-url <name> <url>       # Change remote URL
```

### Push, Pull, Fetch
```bash
git fetch origin                      # Fetch from origin
git fetch --all                       # Fetch from all remotes
git pull                              # Fetch and integrate
git pull origin <branch>              # Pull specific branch
git pull --no-rebase                  # Merge if branches diverged
git pull --rebase                     # Rebase if branches diverged
git pull --ff-only                    # Stop if branches diverged
git push                              # Push to tracking branch
git push origin <branch>              # Push to specific branch
git push -u origin <branch>           # Push and set upstream
git push --all                        # Push all branches
git push --tags                       # Push all tags
git push --force                      # Force push (dangerous!)
git push --force-with-lease           # Safer force push
```

---

## UNDOING CHANGES

### Working Directory
```bash
git restore <file>                    # Discard changes (Git 2.23+)
git checkout -- <file>                # Discard changes (older)
git restore .                         # Discard all changes
git clean -f                          # Remove untracked files
git clean -fd                         # Remove untracked files & directories
git clean -n                          # Dry run (show what would be deleted)
```

### Staging Area
```bash
git restore --staged <file>           # Unstage file (Git 2.23+)
git reset HEAD <file>                 # Unstage file (older)
git restore --staged .                # Unstage all
git reset HEAD                        # Unstage all
```

### Commits
```bash
git reset --soft HEAD~1               # Undo commit, keep changes staged
git reset HEAD~1                      # Undo commit, unstage changes
git reset --mixed HEAD~1              # Same as above
git reset --hard HEAD~1               # Undo commit, discard changes
git reset --hard <commit>             # Reset to specific commit
git revert <commit>                   # Create new commit that undoes changes
git revert HEAD                       # Revert last commit
git commit --amend                    # Modify last commit
```

---

## STASHING

### Basic Stashing
```bash
git stash                             # Stash changes
git stash push -m "message"           # Stash with message
git stash -u                          # Include untracked files
git stash --include-untracked         # Same as above
git stash -a                          # Include ignored files too
```

### Viewing Stashes
```bash
git stash list                        # List all stashes
git stash show                        # Show latest stash
git stash show -p                     # Show latest stash with diff
git stash show stash@{1}              # Show specific stash
```

### Applying Stashes
```bash
git stash apply                       # Apply latest stash
git stash apply stash@{1}             # Apply specific stash
git stash pop                         # Apply and remove latest
git stash pop stash@{1}               # Apply and remove specific
git stash drop                        # Remove latest stash
git stash drop stash@{1}              # Remove specific stash
git stash clear                       # Remove all stashes
git stash branch <name>               # Create branch from stash
```

---

## TAGS

### Creating Tags
```bash
git tag                               # List tags
git tag <tagname>                     # Create lightweight tag
git tag -a <tagname> -m "message"     # Create annotated tag
git tag <tagname> <commit>            # Tag specific commit
```

### Working with Tags
```bash
git show <tagname>                    # Show tag details
git switch --detach <tagname>         # Checkout tag
git push origin <tagname>             # Push specific tag
git push --tags                       # Push all tags
git tag -d <tagname>                  # Delete local tag
git push origin --delete <tagname>    # Delete remote tag
```

---

## ADVANCED

### Reflog (Safety Net)
```bash
git reflog                            # Show reflog
git reflog show <branch>              # Show reflog for branch
git reset --hard HEAD@{2}             # Reset to reflog entry
git switch --detach HEAD@{1}          # Checkout reflog entry
```

### Cherry-Pick
```bash
git cherry-pick <commit>              # Apply specific commit
git cherry-pick <commit1> <commit2>   # Apply multiple commits
git cherry-pick --continue            # Continue after conflict
git cherry-pick --abort               # Cancel cherry-pick
```

### Bisect (Bug Finding)
```bash
git bisect start                      # Start bisect
git bisect bad                        # Mark current as bad
git bisect good <commit>              # Mark commit as good
git bisect good                       # Mark current as good
git bisect bad                        # Mark current as bad
git bisect reset                      # End bisect
git bisect run <test-script>          # Automate bisect
```

### Worktrees
```bash
git worktree add -b <branch> <path> main  # Second working directory
git worktree list                     # List worktrees
git worktree remove <path>            # Remove (keeps the branch)
```

### Submodules
```bash
git submodule add <url>               # Add submodule
git submodule init                    # Initialize submodules
git submodule update                  # Update submodules
git submodule update --remote         # Update to latest
git clone --recurse-submodules <url>  # Clone with submodules
```

---

## CONFIGURATION SHORTCUTS

### Useful Aliases
```bash
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.st status
git config --global alias.unstage 'reset HEAD --'
git config --global alias.last 'log -1 HEAD'
git config --global alias.visual 'log --graph --oneline --all'
```

### Other Settings
```bash
git config --global color.ui auto                # Enable colors
git config --global core.editor "vim"            # Set editor
git config --global merge.tool vimdiff           # Set merge tool
git config --global push.default simple          # Push behavior
git config --global pull.rebase true             # Pull with rebase
git config --global core.autocrlf true           # Line endings (Windows)
git config --global core.autocrlf input          # Line endings (Mac/Linux)
```

---

## COMPARISON COMMANDS

### Relative References
```bash
HEAD                                  # Current commit
HEAD~1 or HEAD~                       # One commit before HEAD
HEAD~2                                # Two commits before HEAD
HEAD^                                 # First parent of HEAD
HEAD^2                                # Second parent (for merges)
```

### Branch Comparison
```bash
git log main..feature                 # Commits in feature not in main
git log feature..main                 # Commits in main not in feature
git log main...feature                # Commits in either but not both
git diff main..feature                # Difference between branches
```

---

## IGNORING FILES

### .gitignore Patterns
```
# Comments start with #

# Ignore specific file
config.txt

# Ignore all files with extension
*.log
*.tmp

# Ignore directory
node_modules/
build/

# Ignore files in directory
logs/*.log

# Ignore all .txt in current directory only
/*.txt

# Exception (don't ignore)
!important.txt

# Pattern matching
*~
*.swp
```

### Managing .gitignore
```bash
echo "*.log" >> .gitignore            # Add pattern
git add .gitignore
git commit -m "Update .gitignore"
git rm --cached <file>                # Untrack already tracked file
git check-ignore -v <file>            # Check if file is ignored
```

---

## WORKFLOW PATTERNS

### Feature Branch Workflow
```bash
git switch main
git pull origin main
git switch -c feature/new-feature
# ... work ...
git add .
git commit -m "Add feature"
git push origin feature/new-feature
# Create pull request
# After merge:
git switch main
git pull origin main
git branch -d feature/new-feature
```

### Hotfix Workflow
```bash
git switch main
git pull origin main
git switch -c hotfix/critical-fix
# ... fix ...
git add .
git commit -m "Fix critical bug"
git push origin hotfix/critical-fix
# After merge:
git switch main
git pull origin main
git tag -a v1.0.1 -m "Hotfix release"
git push --tags
```

---

## QUICK SCENARIOS

### Undo Last Commit (Keep Changes)
```bash
git reset HEAD~1
# or
git reset --soft HEAD~1
```

### Discard All Local Changes
```bash
git restore .
git clean -fd
```

### Update Branch from Main
```bash
git switch feature
git merge main
# or
git rebase main
```

### Recover Deleted Branch
```bash
git reflog
git switch -c <branch> <commit-hash>
```

### Sync Fork with Upstream
```bash
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

---

## SECURITY CHECKS

```bash
git diff --staged                     # Read before every commit
git check-ignore -v .env              # Is the file ignored, and by which rule?
git log --all --oneline -S 'API_KEY'  # Find a text anywhere in history
gitleaks git . --redact -v            # Scan the history for secrets
gitleaks dir . --redact -v            # Scan the current files
git log --show-signature -1           # Check a signature
```

**Leaked a secret?** Revoke it first. See Part 7, section 44.

---

## DANGER ZONE ⚠️

### Commands That Rewrite History
```bash
git reset --hard                      # Loses uncommitted changes
git push --force                      # Rewrites remote history
git rebase                            # Changes commit hashes
git commit --amend                    # Changes last commit
git filter-repo                       # Rewrites entire history (separate install)
```

**Never use these on shared/public branches!**

---

## EMERGENCY HELP

### Something Went Wrong?
```bash
git status                            # Check current state
git reflog                            # Find lost commits
git reset --hard ORIG_HEAD            # Undo last merge
git merge --abort                     # Cancel merge
git rebase --abort                    # Cancel rebase
```

### Really Stuck?
```bash
# Make backup first!
cp -r .git .git.backup

# Then get help:
git status
git log --oneline --all --graph
git reflog
```

---

## SYMBOLS & TERMINOLOGY

```
HEAD        Current commit/location
~           Go back N commits (HEAD~3)
^           Parent commit (HEAD^)
origin      Default remote name
main/master Default branch name
...         Symmetric difference
..          Range between commits
@           Shorthand for HEAD
```

---

## KEYBOARD SHORTCUTS (Git Bash/Terminal)

```
Ctrl+R      Search command history
Ctrl+C      Cancel current command
Ctrl+D      Exit terminal
Tab         Auto-complete
Up Arrow    Previous command
!!          Repeat last command
```

---

## REMEMBER

- **Commit often** - Small, focused commits
- **Pull before push** - Stay synchronized
- **Use branches** - Keep main stable
- **Write good messages** - Future you will thank you
- **Don't panic** - Git has safety nets (reflog!)

- **Never force push** to shared branches
- **Never commit** secrets/passwords
- **Never rewrite** pushed history

---

*For detailed explanations, see Parts 1 to 7, listed in the [README](README.md#course-materials)*
