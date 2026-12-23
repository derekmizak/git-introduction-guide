# Complete Git Guide for Students - PART 5
## GitHub Step by Step

---

# PART 5: GITHUB STEP BY STEP

**Before you start:** complete Parts 1 and 2, and read sections 17 to 19 of [Part 4](4-GUIDE-REMOTES-AND-COLLABORATION.md). You need a web browser and an email account.

## Learning Outcomes

After completing this part you will be able to:

- **LO5.1** Distinguish Git from GitHub and explain what each contributes.
- **LO5.2** Authenticate to GitHub from the command line and justify your choice of method.
- **LO5.3** Publish a local repository and verify that local and remote match.
- **LO5.4** Plan work with issues and deliver it through reviewed pull requests.
- **LO5.5** Configure a repository so that unreviewed or failing changes cannot reach `main`.
- **LO5.6** Contribute to a repository you do not own by using a fork.

GitHub's web interface changes often. If a button has moved, look for the same term nearby or consult the [GitHub documentation](https://docs.github.com/en). The Git commands are stable.

---

# 27. Git and GitHub

**Git** is a program that runs on your computer and records history. **GitHub** is a commercial hosting service for Git repositories, with collaboration features added around them.

| Feature | Provided by Git | Provided by GitHub |
|---|---|---|
| Commits, branches, merges, tags | Yes | Stores and displays them |
| Works without a network | Yes | No |
| Pull requests and code review | No | Yes |
| Issues and projects | No | Yes |
| Automated checks (Actions) | No | Yes |
| User accounts and permissions | No | Yes |

Two consequences matter in practice:

1. A commit exists only on your computer until you push it.
2. Pull requests, issues and reviews are **not** stored in your clone. Cloning a repository copies its Git history, not its discussions.

GitLab, Bitbucket and Gitea offer comparable features. Everything you learn about Git transfers directly; only the web interface differs.

---

# 28. Account and Authentication

## Step 1: Create and Secure Your Account

1. Register at [github.com](https://github.com). Choose a professional username, because employers may see it.
2. Verify your email address.
3. Turn on two-factor authentication under **Settings > Password and authentication**, and store the recovery codes somewhere safe.

## Step 2: Match Your Git Identity to Your Account

GitHub links commits to your profile by comparing the commit's email address with the addresses on your account.

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

Your commit email is visible to anyone who can read the repository. To keep your address private, enable email privacy under **Settings > Emails** and use the `noreply` address shown there.

**Identity is not authentication.** `user.name` and `user.email` are labels that Git writes into commits without checking them. Authentication, covered next, proves to GitHub that you may push.

## Step 3: Choose an Authentication Method

GitHub does **not** accept your account password for Git operations on the command line. Use one of these methods:

| Method | Remote URL | Best for |
|---|---|---|
| GitHub CLI (`gh`) | HTTPS or SSH | Beginners; recommended for this course |
| SSH key | `git@github.com:user/repo.git` | Regular use on your own computer |
| Personal access token | `https://github.com/user/repo.git` | Scripts, or machines without the other options |

### Method A: GitHub CLI (Recommended)

Install it with `winget install --id GitHub.cli` (Windows) or `brew install gh` (macOS), open a new terminal window, then run:

```bash
gh auth login
```

Choose **GitHub.com**, then **HTTPS**, answer **Yes** to authenticating Git with your GitHub credentials, and log in with your browser. Check the result:

```bash
gh auth status
```

**Windows:** if the menus do not react to the arrow keys in Git Bash, run `gh auth login` in PowerShell. The login applies to both.

### Method B: SSH Key

An SSH key pair has a **private** key, which never leaves your computer, and a **public** key, which you give to GitHub.

```bash
# 1. Look for an existing key first, to avoid overwriting it
ls -al ~/.ssh
# "No such file or directory" means that you have no keys yet. Continue.

# 2. Create a key. Accept the default location and set a passphrase.
ssh-keygen -t ecdsa -b 384 -C "your.email@example.com"

# 3. Start the agent and add the key
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ecdsa
# In Git Bash, a new window does not know about this agent. Repeat step 3
# there, or enter the passphrase when Git asks for it.

# 4. Print the PUBLIC key (note the .pub ending) and copy it
cat ~/.ssh/id_ecdsa.pub
```

On GitHub, open **Settings > SSH and GPG keys > New SSH key**, paste the public key and save. Then test the connection:

```bash
ssh -T git@github.com
# Hi USERNAME! You've successfully authenticated, but GitHub does not
# provide shell access.
```

On first connection, SSH shows a fingerprint. Compare it with [GitHub's published fingerprints](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints) before typing `yes`. This check protects you from connecting to an impostor server.

### Method C: Personal Access Token

1. Open **Settings > Developer settings > Personal access tokens > Fine-grained tokens** and generate a token.
2. Set a short expiry, select only the repositories you need, and grant **Contents: Read and write**.
3. Copy the token. GitHub shows it only once.
4. When Git asks for a password during `git push`, paste the token. On Windows, a sign-in window from Git Credential Manager may appear instead. Choose **Token** there, or sign in with your browser, in which case you need no token.

**Limitation:** at the time of writing, fine-grained tokens do not work for repositories where you are an outside or repository collaborator, nor for public repositories of which you are not a member. For pair work in this course, use Method A or B.

⚠️ **Warning:** Treat tokens and private keys like passwords. Never commit them, paste them into a chat or include them in a screenshot. If one leaks, revoke it immediately.

---

# 29. Publishing Your First Repository

## Step 1: Create a Local Repository

```bash
mkdir study-planner
cd study-planner
git init -b main
echo "# Study Planner" > README.md
git add README.md
git commit -m "Add README"
```

## Step 2: Create an Empty Repository on GitHub

1. Click **+** and then **New repository**.
2. Name it `study-planner` and choose **Public** (some protection features used later need a public repository on the free plan).
3. Do **not** add a README, `.gitignore` or license.
4. Click **Create repository**.

**Why empty?** If GitHub creates a first commit, the remote and your local repository have unrelated histories, and your push is rejected.

## Step 3: Connect and Push

```bash
git remote add origin https://github.com/<your-username>/study-planner.git
git remote -v
git push -u origin main
```

`-u` records `origin/main` as the upstream of `main`, so later you can type just `git push` and `git pull`.

With the GitHub CLI, steps 2 and 3 become one command:

```bash
gh repo create study-planner --public --source=. --remote=origin --push
```

## Step 4: Verify

```bash
git status
# Your branch is up to date with 'origin/main'.
git log --oneline --decorate -1
# abc1234 (HEAD -> main, origin/main) Add README
```

Both names appear on the same commit, so local and remote match. Refresh the GitHub page to see your README.

## Common First-Push Errors

| Message | Cause | Solution |
|---|---|---|
| `src refspec main does not match any` | No commit yet, or the branch has another name | Make a commit, or run `git branch -m main` |
| `Authentication failed` | An account password was used | Use a method from section 28 |
| `Permission denied (publickey)` | The SSH key is missing from the agent or GitHub | Repeat Method B, steps 3 and 4 |
| `remote origin already exists` | A remote is already configured | `git remote set-url origin <url>` |
| `rejected ... (fetch first)` | The remote has commits you lack | See [section 15](3-GUIDE-UNDOING-AND-RECOVERY.md#15-handling-diverged-branches) |

---

# 30. Planning Work with Issues

An **issue** describes one piece of work: a bug, a feature or a question. It records *why* a change is needed, while commits record *what* changed.

A good issue is specific and testable:

```markdown
Title: Reject negative study hours

## Problem
`total_hours([3, -2])` returns 1. Negative hours have no meaning.

## Expected behaviour
The function raises ValueError if any value is negative.

## Acceptance criteria
- [ ] ValueError is raised for negative input
- [ ] Existing behaviour is unchanged for valid input
- [ ] A test covers both cases
```

Each issue has a number, such as `#1`. Writing `Closes #1` in a pull request description closes the issue automatically when the pull request is merged into the **default** branch.

---

# 31. Pull Requests and Code Review

## GitHub Flow

GitHub flow is a lightweight branch-based workflow: branch from `main`, commit, open a pull request, review, merge, delete the branch.

```
main:     A ─────────── M
           \           /
feature:    B ── C ── D
                 |
         pull request opened, reviewed, updated
```

## Step by Step

```bash
# 1. Start from an up-to-date main
git switch main
git pull

# 2. Create a branch named after the task
git switch -c feature/total-hours

# 3. Make the change and commit it
cat > planner.py << 'EOF'
def total_hours(hours):
    """Return the total of a list of study hours."""
    if any(h < 0 for h in hours):
        raise ValueError("hours must not be negative")
    return sum(hours)
EOF
git add planner.py
git commit -m "Add total_hours with input validation"

# 4. Push the branch
git push -u origin feature/total-hours
```

5. Open the repository on GitHub and click **Compare & pull request**, or run `gh pr create`.
6. Check that **base** is `main` and **compare** is your branch.
7. Describe what changed, why, and how to test it. Add `Closes #1`.
8. Request a reviewer.

To respond to review comments, commit to the same branch and push. The pull request updates itself.

## Reviewing Someone Else's Work

```bash
git fetch origin
git switch feature/total-hours            # Creates a local tracking branch
git diff origin/main...feature/total-hours  # Changes since the branches split
```

Review in this order, because the first questions make the later ones irrelevant if the answer is no:

1. **Purpose:** does the change solve the issue?
2. **Correctness:** what happens with empty, negative or very large input?
3. **Tests:** would a test fail if the code were wrong?
4. **Clarity:** can you understand it without asking the author?
5. **Style:** does it follow the project's conventions?

Comment on the code, not the person, and explain your reasoning. Compare:

- **Weak:** "This is wrong."
- **Useful:** "An empty list returns 0 here. Is that intended? If so, please add a test that records the decision."

## Choosing a Merge Method

| Method | Resulting history on `main` | Choose it when |
|---|---|---|
| Create a merge commit | All commits plus a merge commit | The individual commits are meaningful |
| Squash and merge | One new commit | The branch contains many small fix-up commits |
| Rebase and merge | All commits, copied, no merge commit | You want linear history and the commits are clean |

Squash and rebase create **new** commits. Your local branch therefore looks unmerged, and `git branch -d` refuses to delete it. Once you have confirmed that the pull request was merged, use `git branch -D`.

## Clean Up

```bash
git switch main
git pull
git fetch --prune                    # Forget remote branches that were deleted
git branch -d feature/total-hours    # -D after a squash or rebase merge
```

---

# 32. Automated Checks with GitHub Actions

**Continuous integration (CI)** runs checks automatically on every proposed change. It catches errors that a reviewer may overlook and gives everyone the same, repeatable result.

Add a test:

```bash
cat > test_planner.py << 'EOF'
import unittest
from planner import total_hours


class TotalHoursTest(unittest.TestCase):
    def test_adds_hours(self):
        self.assertEqual(total_hours([1, 2, 3]), 6)

    def test_empty_list_is_zero(self):
        self.assertEqual(total_hours([]), 0)

    def test_rejects_negative_hours(self):
        with self.assertRaises(ValueError):
            total_hours([3, -2])


if __name__ == "__main__":
    unittest.main()
EOF
python3 -m unittest -v
```

**Windows:** `python3` needs the alias from [SETUP.md, step 3](SETUP.md#step-3-windows-only---make-python3-available).

Add a workflow. GitHub runs any YAML file in `.github/workflows/`:

```bash
mkdir -p .github/workflows
cat > .github/workflows/tests.yml << 'EOF'
name: Tests

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - name: Run unit tests
        run: python3 -m unittest -v
EOF
```

| Key | Meaning |
|---|---|
| `on` | Events that start the workflow |
| `permissions` | What the workflow may do; grant the minimum |
| `jobs` | Groups of steps, each on a fresh virtual machine |
| `uses` | Runs a published action, here one that checks out your code |
| `run` | Runs a shell command; a non-zero exit code fails the check |

Commit both files on a branch, push, and open a pull request. The result appears at the bottom of the pull request and under the **Actions** tab. Check the [releases page](https://github.com/actions/checkout/releases) for the current version of an action.

---

# 33. Protecting Main

Conventions such as "never push to main" fail when someone forgets. A **ruleset** enforces them.

1. Open **Settings > Rules > Rulesets > New ruleset > New branch ruleset**.
2. Set enforcement to **Active** and target the **default branch**.
3. Enable:
   - **Require a pull request before merging**, with 1 approval when you work with a partner. Use 0 when working alone, because you cannot approve your own pull request.
   - **Require status checks to pass**, and select `test`. The check becomes selectable after it has run once.
   - **Block force pushes** and **Restrict deletions**.
4. Save.

Verify the rule rather than trusting it:

```bash
git switch main
git commit --allow-empty -m "Try to bypass review"
git push
# The push must be rejected with a rule violation

# Remove the test commit. This also discards uncommitted changes.
git reset --hard origin/main
```

A repository administrator can be given permission to bypass rules. If your push succeeds, check the ruleset's bypass list and its enforcement status.

## Keeping Secrets Out

- GitHub's **push protection** can block pushes that contain recognised credentials. It reduces risk but does not detect every secret.
- Store credentials for workflows under **Settings > Secrets and variables > Actions**, never in files.
- If a secret is pushed, revoke it first. Researchers scanning public GitHub data found that leaks are widespread, with thousands of new secrets exposed daily (Meli, McNiece and Reaves, 2019). Assume that a pushed secret has been read.

---

# 34. Forks and Open Source

A **fork** is your own copy of someone else's repository on GitHub. Use it when you do not have permission to push to the original.

```
upstream (original) ──fork──> origin (your fork) ──clone──> your computer
        ^                                                        |
        └──────── pull request <──── push to origin <────────────┘
```

```bash
# 1. Click Fork on GitHub, then clone YOUR fork
git clone https://github.com/<your-username>/<repo>.git
cd <repo>

# 2. Register the original repository
git remote add upstream https://github.com/<owner>/<repo>.git

# 3. Branch from the latest upstream state
git fetch upstream
git switch -c fix/typo --no-track upstream/main

# 4. Commit, then push to your fork
git push -u origin fix/typo

# 5. Open a pull request from your fork to the original repository
```

Before contributing, read `README`, `CONTRIBUTING`, `LICENSE` and the code of conduct if present. Look for issues labelled `good first issue`, and ask before starting a large change.

A public repository without a license is not automatically free to reuse. A `LICENSE` file states what others may do with the code.

---

# Labs for Part 5

## Lab 5A: Your First Reviewed Change (60 min, individual)

**Outcomes:** LO5.2, LO5.3, LO5.4

1. Set up authentication (section 28).
2. Publish `study-planner` (section 29).
3. Create an issue titled "Add a function that totals study hours", with acceptance criteria.
4. Implement it on a branch, open a pull request containing `Closes #<number>`, review your own diff, and merge it.
5. Clean up the branch locally and on GitHub.

**Check your result:**

```bash
git switch main
git pull
git log --oneline --graph -5
git branch -a
git status
```

<details>
<summary>What you should see</summary>

- `planner.py` exists on `main`.
- The issue is closed and links to the pull request.
- `git branch -a` no longer lists the feature branch. If it still shows `remotes/origin/feature/total-hours`, run `git fetch --prune`.
- `git status` reports that your branch is up to date and the working tree is clean.
- After a merge commit, the graph shows a fork and join. After squash or rebase, it is a straight line.

</details>

## Lab 5B: Quality Gate (60 min, individual)

**Outcomes:** LO5.5

1. Add the tests and workflow from section 32 through a pull request.
2. Create the ruleset from section 33 and require the `test` check.
3. On a new branch, change `sum(hours)` to `sum(hours) + 1`, push, and open a pull request.
4. Observe that merging is blocked. Fix the code on the same branch and push again.
5. Try to push directly to `main`.

<details>
<summary>What you should see, and why</summary>

- The first run fails in `test_adds_hours` (7 is not 6) and `test_empty_list_is_zero` (1 is not 0). `test_rejects_negative_hours` still passes, because the exception is raised before the sum.
- The merge button stays disabled until the corrected commit passes.
- The direct push is rejected by the ruleset.
- One of the three tests did not detect the fault. A test suite is evidence, not proof: it only checks the behaviour somebody thought to test.

</details>

## Lab 5C: Conflict in a Pull Request (60 min, pairs)

**Outcomes:** LO5.4, and LO2.4 from Part 2

1. Student A adds Student B under **Settings > Collaborators**. Student B accepts and clones the repository.
2. Both create a branch from the same `main` commit.
3. A changes the README heading to `# Study Planner for Teams`. B changes it to `# Weekly Study Planner`. Each opens a pull request.
4. B reviews and merges A's pull request.
5. B's pull request now reports a conflict. B resolves it locally:

```bash
git switch <branch-of-b>
git fetch origin
git merge origin/main
# Edit README.md, remove the conflict markers, then:
git add README.md
git commit
git push
```

6. A reviews the resolution and merges.

<details>
<summary>Discussion of the result</summary>

- The second pull request conflicted although it was fine when opened. Whether a branch merges cleanly depends on the current state of `main`, not only on the branch.
- Git could not choose because both branches changed the same line. The choice depends on intent, which only people know, so A and B should agree on the wording.
- Merging `main` into the branch did not need a force push. Rebasing would have, because it replaces commits that were already pushed.

</details>

## Lab 5D: Fork Contribution (45 min, pairs)

**Outcomes:** LO5.6

Work with a partner whose repository you can **not** push to. Fork it, improve its README on a branch, and open a pull request. Your partner requests one change, you make it, and they merge. Finally, update your fork:

```bash
git switch main
git fetch upstream
git merge --ff-only upstream/main
git push origin main
```

<details>
<summary>Why --ff-only?</summary>

You should never commit directly to `main` in your fork, so it should always be possible to fast-forward. If the command fails, your `main` contains commits that upstream does not have. The option reveals that mistake instead of hiding it behind a merge commit.

</details>

---

# Self-Assessment for Part 5

Answer in writing before you open the answers.

1. A classmate says "I committed my work, so it is safe on GitHub." What is wrong?
2. You set `user.email` correctly, but `git push` still fails to authenticate. Why?
3. Why must only the `.pub` file be uploaded to GitHub?
4. Why does this guide tell you to create the GitHub repository without a README?
5. A pull request was squash-merged. `git branch -d` says the branch is not fully merged. Is work missing?
6. Your team's CI passes. Give two reasons why a human review is still useful.
7. You pushed an API key and deleted it in the next commit. Is it safe? What should you do first?
8. When would you use a fork rather than a branch?
9. Someone sets another person's name and email in Git and pushes a commit. What does this show about authorship, and how can it be strengthened?

<details>
<summary>Show answers</summary>

1. A commit is stored locally. Nothing reaches GitHub until `git push` succeeds. Check with `git status` or `git log origin/main..main`.
2. `user.email` only labels commits. Authentication is separate and needs the GitHub CLI, an SSH key or a token.
3. The public key only lets others verify that you hold the private key. Anyone who has the private key can act as you.
4. A README creates a commit on the remote. Your local repository has its own first commit, so the histories are unrelated and the push is rejected as non-fast-forward.
5. No. Squashing created one new commit with the combined changes. The original commits are not ancestors of `main`, which is what `-d` tests. Confirm the merge on GitHub, then use `-D`.
6. Any two of: tests cover only anticipated cases; a reviewer judges whether the change solves the right problem; readability and design are hard to test automatically; review spreads knowledge in the team.
7. No. The key remains in the earlier commit, and may have been copied already. Revoke or rotate it first. After that, rewriting history is often unnecessary, according to GitHub's guidance. It remains relevant for data that cannot be revoked, such as personal data.
8. When you do not have write access to the repository, as in most open source projects. With write access, a branch in the same repository is simpler.
9. Git records whatever identity is configured, so the author field is a claim and not proof. Signed commits or tags link a commit to a key. GitHub marks signatures it can check as "Verified".

</details>

## Sources and Further Reading

- GitHub (2026) [About authentication to GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github)
- GitHub (2026) [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- GitHub (2026) [About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)
- GitHub (2026) [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- Meli, McNiece and Reaves (2019). Full details in [REFERENCES.md](REFERENCES.md).

---

*Continue to [Part 7](7-GUIDE-SECURITY-BEST-PRACTICES.md) for security, or to [Part 6](6-GUIDE-GIT-INTERNALS.md) for Git internals*
