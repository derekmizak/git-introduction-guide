# Complete Git Guide for Students - PART 6
## Git Internals and Further Tools

---

# PART 6: GIT INTERNALS AND FURTHER TOOLS

**Before you start:** complete Parts 1 to 3.

Earlier parts taught you *what* to type. This part explains *why* it works. Once you know that a branch is a movable name for a commit, commands such as `reset`, `rebase` and `reflog` stop being separate recipes and become consequences of one simple model.

## Learning Outcomes

After completing this part you will be able to:

- **LO6.1** Describe blobs, trees, commits and tags, and how they refer to each other.
- **LO6.2** Inspect the object database, references and index with low-level commands.
- **LO6.3** Use the object model to explain merging, rebasing and commit recovery.
- **LO6.4** Create and publish annotated tags and apply semantic versioning.
- **LO6.5** Choose appropriately between worktrees, stashes, Git LFS and submodules.

---

# 35. The Object Model

Git is a content-addressed store: you give it content, and it returns a key computed from that content. There are four object types.

| Object | Contains | Points to |
|---|---|---|
| **Blob** | The content of one file | Nothing |
| **Tree** | A directory listing: names, modes, object IDs | Blobs and other trees |
| **Commit** | Author, committer, message | One tree, and zero or more parent commits |
| **Tag** | Tagger, message, optional signature | Usually a commit |

```
main (reference)
  |
  v
commit C2 ──parent──> commit C1
  |                      |
  v                      v
tree T2                tree T1
  ├─ README.md ──────────┴──> blob B1   (unchanged, stored once)
  └─ app.py ──> blob B2
```

Three facts follow:

1. **A commit is a snapshot, not a difference.** `git diff` and `git show` compute differences when you ask for them.
2. **Unchanged files are shared.** Both trees above point to the same blob.
3. **History is tamper-evident.** A commit's ID depends on its tree, parents and message. Changing an old commit changes its ID, and so the ID of every descendant.

## Guided Exploration

```bash
mkdir object-lab
cd object-lab
git init -b main
echo "hello" > greeting.txt

# Compute the ID that Git would give this content
git hash-object greeting.txt
# ce013625030ba8dba906f756967f9e9ca394464a
```

You get exactly this ID on any computer that uses SHA-1, because it depends only on the content. (On Windows, use Git Bash. PowerShell may write a different text encoding, which changes the content and therefore the ID.)

```bash
git add greeting.txt
git commit -m "Add greeting"

# Inspect the commit, its tree and its blob
git cat-file -t HEAD              # commit
git cat-file -p HEAD              # tree, author, committer, message
git cat-file -p 'HEAD^{tree}'     # 100644 blob ce01362...  greeting.txt
git cat-file -p HEAD:greeting.txt # hello
```

The first commit has no `parent` line. Add another file and compare the trees:

```bash
cp greeting.txt copy.txt
git add copy.txt
git commit -m "Add a copy"
git ls-tree HEAD
# 100644 blob ce013625030ba8dba906f756967f9e9ca394464a    copy.txt
# 100644 blob ce013625030ba8dba906f756967f9e9ca394464a    greeting.txt
```

Two names, one blob. File names live in trees and not in blobs, so Git does not record renames either. Commands such as `git log --follow` infer them by comparing content.

## Hash Functions and Security

Git's default object format uses SHA-1. Stevens et al. (2017) produced two different PDF files with the same SHA-1 hash, which shows that SHA-1 is not collision resistant. Git responded with a hardened implementation that detects known attacks, and with a SHA-256 object format:

```bash
git init --object-format=sha256 sha256-demo
```

The Git project plans to make SHA-256 the default for new repositories in Git 3.0. Hosting and tool support still varies, so use the default in this course.

---

# 36. References, HEAD and the Index

## References Are Names for Commits

```bash
git rev-parse main                  # The commit ID that main points to
git symbolic-ref HEAD               # refs/heads/main
git for-each-ref                    # All references and their targets
```

| Name | Location | Moves when |
|---|---|---|
| Branch | `refs/heads/` | You commit, reset, merge or rebase on it |
| Remote-tracking branch | `refs/remotes/` | You fetch, pull or push |
| Tag | `refs/tags/` | Normally never |
| `HEAD` | `HEAD` | You switch branches or detach |

Use these commands instead of reading files in `.git/refs`. References may be packed or stored in another format, so the files are not always there.

## Familiar Commands, Explained

| Command | What happens in the model |
|---|---|
| `git commit` | Creates a commit whose parent is `HEAD`, then moves the current branch to it |
| `git switch -c x` | Creates a new name for the current commit and attaches `HEAD` to it |
| `git merge` (true merge) | Creates a commit with two parents |
| `git merge` (fast-forward) | Only moves the branch name forward |
| `git rebase` | Creates **new** commits with new parents, then moves the branch to them |
| `git reset` | Moves the branch name; the mode decides what happens to the index and files |
| `git branch -D` | Deletes a name; the commits remain until garbage collection |

This explains why the reflog can rescue you: "lost" commits still exist but have no name. Recovery means giving them a name again.

## The Index

The index, or staging area, is a complete list of the files for the next commit, not a list of changes.

```bash
git ls-files --stage
```

After a commit, the index matches `HEAD`. `git add` writes a blob and updates the index entry. `git commit` turns the index into trees.

---

# 37. Tags and Releases

Branches move; tags are meant to stay. Use them to mark releases.

```bash
# Annotated tag: a full object with author, date and message
git tag -a v1.0.0 -m "First stable release"

# Lightweight tag: only a name, for private bookmarks
git tag before-experiment

git tag --list
git show v1.0.0
```

`git push` does not send tags by default:

```bash
git push origin v1.0.0        # One tag
git push --follow-tags        # Commits, plus annotated tags that point to them
```

Do not move or reuse a published tag. Others may already have built software from it, and `git fetch` does not replace their copy. Publish a new version instead.

## Semantic Versioning

A version `MAJOR.MINOR.PATCH` tells users what to expect:

| Change | Increase | Example |
|---|---|---|
| Incompatible change to the public interface | MAJOR | 1.4.2 to 2.0.0 |
| New, backward-compatible functionality | MINOR | 1.4.2 to 1.5.0 |
| Backward-compatible bug fix | PATCH | 1.4.2 to 1.4.3 |

On GitHub, a **release** adds notes and downloadable files to a tag. Create one from the **Releases** section, or with `gh release create v1.0.0 --generate-notes`.

---

# 38. Worktrees

A worktree lets you check out a second branch in a second directory, sharing one repository.

```bash
# In a repository, while your current work stays untouched
git worktree add -b hotfix/urgent ../project-hotfix main
cd ../project-hotfix
# ... fix, commit ...
cd -

git worktree list
git worktree remove ../project-hotfix
git branch --list 'hotfix/*'     # The branch and its commits remain
```

| Situation | Prefer |
|---|---|
| Interruption of a few minutes | `git stash` |
| Longer parallel work, or a long build or test run | `git worktree` |
| Unfinished work that must be backed up | A commit on a branch, pushed |

A branch can be checked out in only one worktree at a time.

---

# 39. Large Files

Git keeps every version of every file, and every clone downloads the full history. Large binary files therefore make a repository permanently slow, even after you delete them.

GitHub warns about files above 50 MiB and blocks files above 100 MiB.

| Kind of file | Recommended approach |
|---|---|
| Build output, dependencies | Do not commit; use `.gitignore` |
| Large data sets | Dedicated storage, with a download script or link |
| Large binary assets that need versions | Git LFS |

**Git Large File Storage (LFS)** commits a small pointer file and stores the content separately. Git for Windows already includes it. On macOS, run `brew install git-lfs`. Then:

```bash
git lfs install
git lfs track "*.psd"
git add .gitattributes          # The tracking rule must be committed
git add design.psd
git commit -m "Add design file with LFS"
git lfs ls-files
```

LFS affects only files added **after** tracking starts. Hosting services limit storage and bandwidth, and everyone who clones the repository needs LFS installed.

---

# 40. Submodules

A submodule records a link to one **specific commit** of another repository.

```bash
git submodule add <url> libs/library
git commit -m "Add library as a submodule"

# When cloning a project with submodules
git clone --recurse-submodules <url>

# In an existing clone
git submodule update --init --recursive
```

Submodules give exact control over a dependency's version, but add steps that collaborators often forget. If your language has a package manager, such as pip or npm, prefer it. Use submodules when you must develop two repositories together or when no package exists.

---

# Lab 6: Explain What Git Does (60 min)

**Outcomes:** LO6.1 to LO6.4. Work in the `object-lab` repository from section 35.

### Task 1: Predict, Then Test

Write down your prediction before running each command.

```bash
git rev-parse HEAD > ../before.txt
git commit --amend -m "Add a copy of the greeting"
git rev-parse HEAD > ../after.txt
diff ../before.txt ../after.txt
git rev-parse 'HEAD^{tree}' "$(cat ../before.txt)^{tree}"
```

- a) Does the commit ID change?
- b) Does the tree ID change?
- c) Does the old commit still exist?

### Task 2: Rescue a Commit Without the Reflog

```bash
git switch --detach
echo "orphan" > orphan.txt
git add orphan.txt
git commit -m "Work on no branch"
git switch main
```

Find the commit using `git fsck --no-reflogs --lost-found`, and give it a branch name.

### Task 3: Build a Commit by Hand

Create a commit without using `git add` or `git commit`. Use `git hash-object -w`, `git update-index`, `git write-tree`, `git commit-tree` and `git update-ref`.

### Task 4: Release

Create the annotated tag `v0.1.0` and a lightweight tag `temp`. Show the object type of each with `git cat-file -t` and explain the difference.

<details>
<summary>Solutions</summary>

**Task 1.** (a) Yes. The message is part of the commit object, so a new message gives a new ID. (b) No. The files did not change, so both commits point to the same tree. (c) Yes. `git cat-file -t "$(cat ../before.txt)"` prints `commit`. Amending creates a replacement and moves the branch; it does not edit the old commit.

**Task 2.**

```bash
git fsck --no-reflogs --lost-found
# dangling commit <id>   (the amended commit from Task 1 is listed too)
for id in $(git fsck --no-reflogs --lost-found 2>/dev/null | awk '/commit/ {print $3}'); do
  git log -1 --format='%h %s' "$id"
done
git branch rescued "$(git log -1 --format=%H --grep='Work on no branch' --reflog)"
git log --oneline rescued -1
```

You can also copy the ID from the list and run `git branch rescued <id>`.

**Task 3.**

```bash
blob=$(echo "made by hand" | git hash-object -w --stdin)
git update-index --add --cacheinfo 100644,"$blob",manual.txt
tree=$(git write-tree)
commit=$(git commit-tree "$tree" -p HEAD -m "Commit built by hand")
git update-ref refs/heads/main "$commit"
git log --oneline -2
git status --short
#  D manual.txt
git restore manual.txt
```

`manual.txt` first appears as deleted because it was written to the index and the commit, but never to the working directory. `git restore` creates it. You have now performed each step that `git add` and `git commit` automate.

**Task 4.**

```bash
git tag -a v0.1.0 -m "First preview"
git tag temp
git cat-file -t v0.1.0     # tag
git cat-file -t temp       # commit
```

An annotated tag is an object of its own that stores who tagged, when and why. A lightweight tag is only a name for the commit.

</details>

---

# Self-Assessment for Part 6

1. Two files in different directories have identical content. How many blobs does Git store?
2. Why does changing the message of an old commit change the IDs of all later commits?
3. Creating a branch is almost instant, even in a huge repository. Why?
4. In terms of objects, what is the difference between a merge and a rebase?
5. Why is "a commit stores the changes" inaccurate, and why does the difference matter?
6. You delete a 200 MB file and commit. Why is the repository not smaller?
7. A library fixes a bug, adds an optional parameter and removes a deprecated function. The version is 2.3.1. What is the next version?
8. You must review a colleague's branch while your own long test run is in progress. Stash or worktree?
9. Does a hash guarantee that a commit was written by the person named in it?

<details>
<summary>Show answers</summary>

1. One. The ID depends only on content. The tree entries carry the names and paths.
2. Each commit contains its parent's ID. A changed commit gets a new ID, so its child must contain a different parent ID, which changes the child's ID, and so on to the tip.
3. A branch is only a name for a commit. No files are copied.
4. A true merge adds one commit with two parents and leaves existing commits untouched. A rebase creates a new copy of each of your commits with a different parent, and moves the branch to the copies.
5. A commit points to a tree that describes the complete project. It matters because any commit can be restored on its own, and because the difference shown depends on which two snapshots you compare. For example, a merge commit has two possible comparisons, one for each parent.
6. Earlier commits still refer to the blob, so every clone must contain it. It disappears only if history is rewritten and the old objects are removed.
7. 3.0.0. Removing a public function is incompatible, and the largest change decides. Minor and patch are reset to zero.
8. A worktree. Stashing would change the files under the running tests, whereas a worktree uses a separate directory.
9. No. The hash protects integrity: it shows whether content changed. The author field is set by the committer's configuration. A digital signature is needed as evidence of authorship.

</details>

## Sources and Further Reading

- Chacon and Straub (2014), [chapter 10, "Git Internals"](https://git-scm.com/book/en/v2/Git-Internals-Plumbing-and-Porcelain)
- Git project, [gitdatamodel](https://git-scm.com/docs/gitdatamodel), [gitrevisions](https://git-scm.com/docs/gitrevisions), [git-worktree](https://git-scm.com/docs/git-worktree)
- Stevens et al. (2017), on SHA-1 collisions
- [Semantic Versioning 2.0.0](https://semver.org/)

Full details are in [REFERENCES.md](REFERENCES.md).

---

*Continue to [ADVANCED-GIT-EXERCISES.md](ADVANCED-GIT-EXERCISES.md) and [ASSESSMENT.md](ASSESSMENT.md)*
