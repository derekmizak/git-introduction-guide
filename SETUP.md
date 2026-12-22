# Setup for Windows and macOS

Complete this page once, before Part 1. Afterwards, **the same commands work on both systems**. The few exceptions are marked in the text.

**Time:** about 30 minutes

---

## Step 1: Open the Right Terminal

| | Windows | macOS |
|---|---|---|
| **Use for this course** | **Git Bash** (installed with Git in step 2) | **Terminal** (in Applications > Utilities) |
| **Use only for installing** | PowerShell | Terminal |

**Git Bash is the standard for this course on Windows.** It is installed together with Git and understands the same commands as the macOS Terminal. All instructions, labs and answers assume it.

Do not use Command Prompt or PowerShell for the exercises. Git itself works there, but commands such as `cat > file << 'EOF'`, `touch` and `grep` do not, or behave differently. The course does not cover WSL: it is a separate Linux system with its own files, settings and sign-in.

**To open Git Bash:** press the Windows key, type `Git Bash` and press Enter. To open it in a certain folder, right-click the folder in File Explorer and choose **Open Git Bash here** (on Windows 11, first choose **Show more options**).

---

## Step 2: Install the Tools

**Windows:** open **PowerShell** and use `winget`, which is part of current Windows 10 and 11:

```powershell
winget install --id Git.Git -e --source winget
winget install --id Python.Python.3.14 -e --source winget
winget install --id GitHub.cli -e --source winget
winget install --id Gitleaks.Gitleaks -e --source winget
winget install --id Microsoft.VisualStudioCode -e --source winget
```

**macOS:** install [Homebrew](https://brew.sh) first, then open **Terminal**:

```bash
brew install git python gh gitleaks
brew install --cask visual-studio-code
```

**Close all terminal windows afterwards** and open a new one, because new programs are not found in windows that were already open.

| Tool | Needed for | Without a package manager |
|---|---|---|
| Git | Everything | [git-scm.com](https://git-scm.com) |
| Python 3 | Parts 5 and 7 | [python.org](https://www.python.org/downloads/) |
| GitHub CLI (`gh`) | Part 5 onwards | [cli.github.com](https://cli.github.com) |
| Gitleaks | Part 7 | [Releases page](https://github.com/gitleaks/gitleaks/releases) |
| Visual Studio Code | Optional; any text editor works | [code.visualstudio.com](https://code.visualstudio.com) |

On university computers you may not be allowed to install software. Ask your lecturer or IT support which tools are provided.

---

## Step 3: Windows Only - Make `python3` Available

The course uses the command `python3`. On Windows, Python is usually started with `py`, and `python3` may open the Microsoft Store instead. Run this once in **Git Bash**:

```bash
echo "alias python3='py -3'" >> ~/.bashrc
```

Close Git Bash and open it again. It may report once that it has created a `.bash_profile`. This is expected.

---

## Step 4: Configure Git

On **both** systems:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
git config --global init.defaultBranch main
```

Then set the line-ending option. Run **only the command for your system**.

Windows:

```bash
git config --global core.autocrlf true
```

macOS:

```bash
git config --global core.autocrlf input
```

**Why?** Windows traditionally ends lines with two characters (CRLF), macOS with one (LF). With these settings, Git stores LF in the repository on both systems, so teammates do not see changes in every line.

On Windows you will often see this message. It is information, not an error:

```
warning: in the working copy of 'notes.md', LF will be replaced by CRLF the next time Git touches it
```

**Optional, to use Visual Studio Code for commit messages** (it must be installed, see step 2):

```bash
git config --global core.editor "code --wait"
```

On Windows, also make its built-in terminal use Git Bash: press `Ctrl+Shift+P`, run **Terminal: Select Default Profile** and choose **Git Bash**.

On macOS, first open Visual Studio Code, press `Cmd+Shift+P` and run **Shell Command: Install 'code' command in PATH**.

---

## Step 5: Check Your Installation

Run this in Git Bash (Windows) or Terminal (macOS):

```bash
git --version          # 2.28 or later; 2.34 or later for signing in Part 7
python3 --version      # 3.9 or later
gh --version
gitleaks version
git config --global user.name
git config --global user.email
git config --global core.autocrlf      # Windows: true, macOS: input
```

Every command must print a result. If `user.name` or `user.email` prints nothing, repeat step 4: Git cannot commit without them. For other problems, see the table below.

---

## Step 6: Create a Course Folder

```bash
mkdir -p ~/git-course
cd ~/git-course
```

**Run `cd ~/git-course` before you start each lab or exercise**, unless its text says that you continue in an existing repository. Otherwise you may create a repository inside another one by accident. To check, run `git status`: in the course folder it must answer `fatal: not a git repository`.

---

## Differences to Remember

| Topic | Windows (Git Bash) | macOS (Terminal) |
|---|---|---|
| Your home folder `~` | `/c/Users/YourName` | `/Users/YourName` |
| Paths | Use `/`, not `\` | Use `/` |
| Copy and paste | `Ctrl+Insert`, `Shift+Insert`, or right-click | `Cmd+C`, `Cmd+V` |
| Show a file in the file manager | `explorer .` | `open .` |
| Git manual | `git help <command>` opens the browser | `git help <command>` opens in the terminal; press `q` to leave |
| Activate a Python environment | `source .venv/Scripts/activate` | `source .venv/bin/activate` |
| `chmod +x script` | Git does not record it; use `git add --chmod=+x script` | Works |
| File names `Notes.md` and `notes.md` | Same file | Same file by default, but different files on Linux servers |
| System files to ignore | `Thumbs.db`, `desktop.ini` | `.DS_Store` |

## Common Setup Problems

| Problem | System | Solution |
|---|---|---|
| `command not found` directly after installing | Both | Open a **new** terminal window |
| `python3` opens the Microsoft Store or prints "Python was not found" | Windows | Repeat step 3, then open a new Git Bash window |
| `winget` is not recognised | Windows | Update **App Installer** in the Microsoft Store, or use the download links in step 2 |
| Menus in `gh auth login` do not react to the arrow keys | Windows | Run this one command in PowerShell; the login also applies to Git Bash |
| Vim opens and you cannot leave it | Both | Press `Esc`, type `:wq` and press Enter to save, or `:q!` to cancel |
| `xcrun: error: invalid active developer path` | macOS | Run `xcode-select --install` |
| `error: externally-managed-environment` from `pip` | macOS | Use a virtual environment, as shown in [section 45](7-GUIDE-SECURITY-BEST-PRACTICES.md#45-testing-code-and-dependencies) |

**Linux** also works: install the same tools with your distribution's package manager and follow the macOS column.

---

*Continue with the [Quick Start](GIT-QUICK-START.md)*
