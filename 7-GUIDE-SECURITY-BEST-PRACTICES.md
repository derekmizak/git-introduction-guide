# Complete Git Guide for Students - PART 7
## Security Best Practices and Tools

---

# PART 7: SECURITY BEST PRACTICES AND TOOLS

**Before you start:** complete Parts 1, 2 and 5.

A repository is more than code. It holds credentials by accident, starts automated workflows, and is copied to every collaborator. This part teaches the habits and tools that keep a small mistake from becoming an incident.

⚠️ **Ethics and law:** Scan only repositories and systems that you own or have written permission to test. If you find somebody else's credential, never try it. Report it privately to the owner.

## Learning Outcomes

After completing this part you will be able to:

- **LO7.1** Identify what must not be committed, and explain why deletion does not undo exposure.
- **LO7.2** Keep configuration and secrets outside version control.
- **LO7.3** Detect secrets in files, staged changes and history, and explain the limits of scanning.
- **LO7.4** Respond to a leaked secret in the correct order.
- **LO7.5** Apply basic testing for vulnerable dependencies and insecure code.
- **LO7.6** Harden a GitHub account, repository and workflow using least privilege.

---

# 41. Threats: What Can Go Wrong

| Threat | Example | Main defences |
|---|---|---|
| Exposed secret | An API key is pushed in `config.py` | Keep secrets out; scan; revoke |
| Exposed personal data | A CSV of real customers is used as test data | Synthetic data; `.gitignore`; review |
| Vulnerable dependency | A library with a published flaw | Dependency audit; updates |
| Insecure code | User input is passed to a shell or SQL query | Review; static analysis; tests |
| Account takeover | A reused password is stolen | Two-factor authentication; short-lived tokens |
| Malicious contribution | A pull request changes a workflow | Review; rulesets; minimal permissions |
| Impersonated author | A commit carries someone else's name | Signed commits |

The course uses the principle of **defence in depth**: every single control fails sometimes, so combine several. A second principle is **least privilege**: give each person, token and workflow only the access it needs, for only as long as it needs it.

---

# 42. Never Commit Secrets

## What Counts as a Secret?

- Passwords, API keys and access tokens
- Private keys: `id_ecdsa`, `*.pem`, `*.key`
- Database connection strings that contain credentials
- Cloud credential files and session cookies
- `.env` files with real values

Also keep out **personal data**, such as names, student numbers, addresses and health information. Unlike a password, personal data cannot be revoked, and its disclosure may breach data protection law.

## Why Deleting Is Not Enough

A commit is a permanent snapshot. Removing a secret in a later commit leaves it in the earlier one, in every clone and possibly in forks. A **private** repository is no safe place either: collaborators change, laptops are stolen, and repositories are made public later.

## The Right Pattern: Separate Code from Configuration

Commit the *names* of settings, never their values.

```bash
# .env.example is committed and documents what is needed
cat > .env.example << 'EOF'
WEATHER_API_KEY=
EOF

# .env holds real values and is ignored
cat >> .gitignore << 'EOF'
.env
.env.*
!.env.example
*.pem
*.key
EOF

git check-ignore -v .env            # Shows the rule that ignores it
git check-ignore .env.example || echo ".env.example will be tracked"
```

The program reads the value from its environment and fails with a clear message if it is missing:

```python
import os

api_key = os.environ.get("WEATHER_API_KEY")
if not api_key:
    raise SystemExit("Set WEATHER_API_KEY. See .env.example.")
```

`.gitignore` has no effect on files that are already tracked. If `.env` was committed earlier, run `git rm --cached .env`, commit, and treat its contents as leaked.

## Habits That Prevent Most Leaks

1. Add `.gitignore` in the **first** commit.
2. Stage files by name, or with `git add -p`. Avoid `git add .` when you have not read `git status`.
3. Read `git diff --staged` before every commit.
4. Never put a token in a remote URL. It is saved in `.git/config` and may appear in logs.
5. Do not paste secrets into issues, pull requests, screenshots or AI tools.

---

# 43. Finding Secrets with Tools

## With Git Alone

```bash
git grep -nIiE '(api[_-]?key|password|secret|token)[[:space:]]*[=:]'  # Tracked files
git log --all --oneline -S 'API_KEY'                  # Commits that add or remove the text
git log --all --oneline -- .env config.py             # History of suspicious file names
```

These find only what you think of searching for.

## With a Secret Scanner

[Gitleaks](https://github.com/gitleaks/gitleaks) is a free, open source scanner that recognises many credential formats and random-looking strings. Install it with `winget install --id Gitleaks.Gitleaks` (Windows) or `brew install gitleaks` (macOS), then open a new terminal window.

```bash
gitleaks dir . --redact -v        # Files as they are now
gitleaks git . --redact -v        # The complete history
gitleaks git --staged --pre-commit --redact -v .   # Only what you are about to commit
```

`--redact` hides the values, so that your terminal or CI log does not become a second leak. The exit code is 1 when something is found, which lets scripts and CI fail.

**Version notes:** older tutorials use `gitleaks detect` and `gitleaks protect`, which are deprecated since version 8.19. The maintainer has announced that Gitleaks will receive security fixes only. The method in this section matters more than the product, and alternatives such as TruffleHog follow the same approach.

## Limits of Scanners

- **False negatives:** a scanner misses secrets without a recognisable format, for example `password = "sunshine"`.
- **False positives:** test data or checksums may look like secrets. Confirm that a finding is harmless before you allow it, and record why.
- A clean result means "nothing recognised", not "nothing there".

## Stop Secrets Before the Commit

A hook in `.git/hooks` is not shared when others clone. Store it in the repository and point Git to it:

```bash
mkdir -p .githooks
cat > .githooks/pre-commit << 'EOF'
#!/bin/sh
exec gitleaks git --staged --pre-commit --redact --no-banner .
EOF
chmod +x .githooks/pre-commit                    # Has no effect on Windows
echo ".githooks/* text eol=lf" >> .gitattributes
git add .gitattributes
git add --chmod=+x .githooks/pre-commit          # Works on both systems

# Each collaborator runs this once after cloning
git config core.hooksPath .githooks
```

Two lines make the hook work in **mixed teams**. Windows has no executable permission, so without `--chmod=+x` a hook added there is ignored on macOS. The `.gitattributes` rule keeps LF line endings, because a shell script with CRLF endings can fail.

Git does not enable hooks automatically, because a cloned repository could otherwise run code on your computer. For the same reason, read a project's hooks before you enable them. Hooks can also be skipped with `--no-verify`, so repeat important checks on the server.

---

# 44. Responding to a Leak

Work in this order. Speed matters most in the first step.

1. **Revoke or rotate** the secret at the service that issued it. Until then, everything else is cosmetic.
2. **Investigate:** check the service's logs for use you do not recognise.
3. **Report** it to your team, lecturer or security contact. Early reporting is professional behaviour. Hiding a leak makes it worse.
4. **Remove** the secret from the current code and read it from the environment instead.
5. **Decide about history.** Once a secret is revoked, rewriting history is often unnecessary, and it disrupts everyone. Rewrite when the data cannot be revoked, such as personal data. The procedure is in [section 16](3-GUIDE-UNDOING-AND-RECOVERY.md#16-recovering-from-accidental-pushes).
6. **Prevent** a repetition: add an ignore rule, a hook or a server-side check.

---

# 45. Testing Code and Dependencies

Security testing has several layers. Each answers a different question.

| Technique | Question | Example tools |
|---|---|---|
| Secret scanning | Did we store credentials? | Gitleaks, GitHub secret scanning |
| Dependency audit (SCA) | Do our libraries have known flaws? | `pip-audit`, `npm audit`, Dependabot |
| Static analysis (SAST) | Does our code contain risky patterns? | Bandit (Python), CodeQL |
| Security unit tests | Does our code reject bad input? | Your normal test framework |
| Dynamic testing (DAST) | Does the running application behave safely? | ZAP; only against systems you may test |

The [OWASP Top 10](https://owasp.org/Top10/2025/) lists the most critical risks for web applications. In the 2025 edition, *Software Supply Chain Failures* is third and *Injection* is fifth, which is why this section covers both.

## Dependencies

Install the Python tools in a virtual environment, which keeps them separate from your system:

```bash
python3 -m venv ~/git-course-tools
source ~/git-course-tools/bin/activate        # macOS
source ~/git-course-tools/Scripts/activate    # Windows (Git Bash)
python -m pip install pip-audit bandit
```

Run only the `source` line for your system. In each new terminal window, activate the environment again before you use the tools.

Create a small project to practise on. It contains an outdated library and a deliberate flaw. **Do not install or run it.**

```bash
mkdir -p ~/git-course/audit-demo/src
cd ~/git-course/audit-demo
echo "requests==2.19.1" > requirements.txt
cat > src/app.py << 'EOF'
import subprocess


def count_lines(filename):
    subprocess.run(f"wc -l {filename}", shell=True)
EOF
```

Audit the dependencies:

```bash
pip-audit -r requirements.txt     # Reports known vulnerabilities
```

For JavaScript projects, `npm audit` does the same. It needs Node.js, which this course does not use.

For each finding, ask: which version fixes it, does our code use the affected function, and does the update break our tests? Record exact versions in a lock file or pinned requirements, so that everyone tests the same thing.

## Static Analysis

```bash
bandit -r src/                    # Reports shell=True with high severity
```

⚠️ Read the whole output. If the folder does not exist, Bandit still prints "No issues identified". A scan of nothing is not a clean result.

The finding is a possible command injection. In the first version, a file name such as `x; rm -rf ~` would run a second command:

```python
# Vulnerable: the shell interprets the user's input
subprocess.run(f"wc -l {filename}", shell=True)

# Safer: arguments are passed as a list, without a shell
subprocess.run(["wc", "-l", "--", filename], check=True)
```

Static analysis reports *patterns*. A developer must judge whether the finding is real in context.

## A Security Test Is Just a Test

```python
import unittest
from pathlib import Path


def safe_path(base, name):
    """Return base/name, rejecting names that leave the base directory."""
    base = Path(base).resolve()
    target = (base / name).resolve()
    if not target.is_relative_to(base):
        raise ValueError("path leaves the base directory")
    return target


class SafePathTest(unittest.TestCase):
    def test_accepts_normal_name(self):
        self.assertEqual(safe_path("/data", "a.txt").name, "a.txt")

    def test_rejects_traversal(self):
        with self.assertRaises(ValueError):
            safe_path("/data", "../etc/passwd")

    def test_rejects_absolute_path(self):
        with self.assertRaises(ValueError):
            safe_path("/data", "/etc/passwd")


if __name__ == "__main__":
    unittest.main()
```

Test what must **not** be possible, not only what should work. (`is_relative_to` needs Python 3.9 or later.)

---

# 46. Securing Your GitHub Repository

## Account

- Turn on two-factor authentication and store the recovery codes offline.
- Protect SSH keys with a passphrase, and remove keys of devices you no longer use.
- Give tokens an expiry date and the fewest permissions possible.
- Review **Settings > Applications** and remove access you do not need.

## Repository

Open **Settings** and look for the security section. Names and availability depend on your plan. Many features are free for public repositories.

| Feature | Purpose |
|---|---|
| Secret scanning | Alerts you to recognised secrets in the repository |
| Push protection | Blocks recognised secrets before they arrive |
| Dependabot alerts | Reports vulnerable dependencies |
| Dependabot updates | Opens pull requests with newer versions |
| Code scanning (CodeQL) | Static analysis for supported languages |
| Rulesets | Require review and passing checks (section 33) |

Add a `SECURITY.md` file that tells people how to report a vulnerability **privately**, and not in a public issue.

## Workflows

A workflow runs code with access to your repository, so treat it as production code.

1. **Set minimal permissions**, starting with `contents: read`.
2. **Use secrets through GitHub**, for example `${{ secrets.WEATHER_API_KEY }}`. Never print them.
3. **Pin third-party actions** to a full commit ID. A tag can be moved to different code, but a commit ID cannot.
4. **Do not insert untrusted text into scripts.** Anyone can choose a pull request title:

```yaml
# Vulnerable: the title becomes part of the shell script
- run: echo "Title: ${{ github.event.pull_request.title }}"

# Safer: the title is passed as data
- env:
    TITLE: ${{ github.event.pull_request.title }}
  run: echo "Title: $TITLE"
```

5. **Avoid `pull_request_target`** until you have studied its risks. It can give code from a stranger's fork access to your secrets.

---

# 47. Signing Commits

`user.name` and `user.email` are unverified claims. A signature connects a commit to a cryptographic key. Git can use your existing SSH key (Git 2.34+):

```bash
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ecdsa.pub

git commit -S -m "Add signed change"      # Sign one commit
git config --global commit.gpgsign true   # Sign all commits by default
```

On GitHub, add the same public key again under **Settings > SSH and GPG keys**, this time with the key type **Signing Key**. GitHub then shows a "Verified" label.

To verify signatures locally, tell Git which keys you trust:

```bash
echo "your.email@example.com $(cat ~/.ssh/id_ecdsa.pub)" > ~/.ssh/allowed_signers
git config --global gpg.ssh.allowedSignersFile ~/.ssh/allowed_signers
git log --show-signature -1
```

A valid signature shows that the holder of the key signed this content. It does not show that the code is correct or safe.

---

# Lab 7: Leak, Detect, Respond (75 min)

**Outcomes:** LO7.1 to LO7.4. Requires Gitleaks. The "secret" is random and gives access to nothing. **Do not push this repository.**

### Step 1: Create the Leak

```bash
git init -b main security-lab
cd security-lab
printf 'API_KEY = "%s"\n' "$(openssl rand -hex 32)" > config.py
echo 'password = "sunshine"' > weak.py
git add .
git commit -m "Add configuration"
git rm config.py
git commit -m "Remove key"
```

### Step 2: Predict, Then Scan

Write down how many findings you expect from each command.

```bash
gitleaks dir . --redact -v
gitleaks git . --redact -v
```

### Step 3: Locate the Commits with Git

Which commits added and removed the key? Answer using only Git commands.

### Step 4: Prevent

Install the shared `pre-commit` hook from section 43. Prove that it blocks a new key, and that it accepts a harmless file.

### Step 5: Repair

Change the project so that the key comes from the environment. Commit `.env.example` and `.gitignore`, and show that `.env` cannot be added accidentally.

### Step 6: Report

In about 150 words, write an incident report for your team: what happened, impact, actions taken in order, and prevention.

<details>
<summary>Solutions</summary>

**Step 2.** `gitleaks dir` reports **no leaks**, because `config.py` is gone from the working directory. `gitleaks git` reports **one**: the key in the first commit. Neither finds `password = "sunshine"`, because it has no recognisable format and is not random enough. So one scan was clean although two secrets had been committed.

In rare cases (under 1% in our trials) the random key itself is not reported. That is a genuine false negative. Delete the directory and repeat Step 1.

**Step 3.**

```bash
git log --oneline -S API_KEY
git log --oneline --all -- config.py
```

Both list "Remove key" and "Add configuration". `-S` finds commits that change the number of occurrences of a text, so it reports additions and removals.

**Step 4.**

```bash
mkdir -p .githooks
cat > .githooks/pre-commit << 'EOF'
#!/bin/sh
exec gitleaks git --staged --pre-commit --redact --no-banner .
EOF
chmod +x .githooks/pre-commit
echo ".githooks/* text eol=lf" >> .gitattributes
git config core.hooksPath .githooks
git add .gitattributes
git add --chmod=+x .githooks/pre-commit
git commit -m "Add secret scanning hook"

printf 'API_KEY = "%s"\n' "$(openssl rand -hex 32)" > new.py
git add new.py
git commit -m "Should be blocked"     # Fails: leaks found
git restore --staged new.py
rm new.py
```

Committing the hook itself shows that a harmless file is accepted.

**Step 5.**

```bash
echo "API_KEY=" > .env.example
printf '.env\n.env.*\n!.env.example\n' > .gitignore
cat > config.py << 'EOF'
import os

API_KEY = os.environ.get("API_KEY")
if not API_KEY:
    raise SystemExit("Set API_KEY. See .env.example.")
EOF
git rm weak.py
git add .env.example .gitignore config.py
git commit -m "Read API key from the environment"

echo "API_KEY=local-value" > .env
git add .env                          # Refused: ignored by .gitignore
git status --short                    # Prints nothing
```

**Step 6.** A good report states facts without blame, puts revocation **first**, says whether the key was used by others and how you know, explains the decision about history, and names at least one technical and one procedural measure. Because the key was never pushed here, rewriting local history would be harmless. In a shared repository, it would need coordination.

</details>

---

# Self-Assessment for Part 7

1. You committed a password, but have not pushed. What do you do, and must the password be changed?
2. Your repository is private. Why should you still keep secrets out of it?
3. A scanner reports no findings. What may you conclude?
4. Put in order: rewrite history, revoke the key, add an ignore rule, check access logs.
5. Why is a pre-commit hook alone not sufficient?
6. A dependency has a published vulnerability, but the fixed version breaks your build. What are your options?
7. Why is pinning an action to a commit ID safer than using a tag?
8. A pull request from a stranger changes only `.github/workflows/tests.yml`. Why does it deserve special attention?
9. A commit is labelled "Verified". What does this prove, and what does it not prove?
10. You find a working API key in a stranger's public repository. What should you do?

<details>
<summary>Show answers</summary>

1. Remove it from the unpublished commit: edit the file, `git add`, then `git commit --amend`, or use an interactive rebase for older commits. The secret stays in your local reflog until garbage collection, but nobody else received it. Changing it is optional if the computer is trusted, and sensible if you are unsure, for example because of synchronised folders or backups.
2. Access changes over time, every clone holds a full copy, devices get lost, and repositories may become public. Shared secrets also make it impossible to see who used them.
3. Only that no known pattern was recognised in the material you scanned. Weak passwords and unusual formats are missed, and a scan of the files does not cover history.
4. Revoke the key, check access logs, add an ignore rule, and finally rewrite history if it is still needed.
5. It must be installed by each person, can be skipped with `--no-verify`, and does not run for edits made on the website. Add checks on the server.
6. Determine whether your code reaches the vulnerable part, look for a patched older release, adapt your code, replace the library, or reduce exposure temporarily. If you accept the risk for now, document it with a review date.
7. A tag can be moved to different code after you reviewed it. A full commit ID identifies exactly the content you reviewed.
8. Workflows run code with repository permissions. A malicious change could read secrets, alter releases or misuse your computing time.
9. It proves that the commit content was signed with a key registered to that account. It does not prove that the code is safe, that it was reviewed, or that the key was not stolen.
10. Do not use or test it. Tell the owner privately, through `SECURITY.md` or a contact address, or notify the service that issued the key. Do not open a public issue that points to it.

</details>

## Sources and Further Reading

- GitHub (2026) [Secure use reference for GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use)
- Meli, McNiece and Reaves (2019), on secret leakage in public repositories
- NIST (2022) [SP 800-218: Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final)
- OWASP (2025) [Top 10](https://owasp.org/Top10/2025/)
- OWASP [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

Full details are in [REFERENCES.md](REFERENCES.md).

---

*Continue to [ADVANCED-GIT-EXERCISES.md](ADVANCED-GIT-EXERCISES.md) and [ASSESSMENT.md](ASSESSMENT.md)*
