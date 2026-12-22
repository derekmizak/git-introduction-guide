"""Run the course labs exactly as written and compare the results.

Usage, in Git Bash (Windows) or Terminal (macOS):

    python3 tools/check_course.py            # Everything
    python3 tools/check_course.py lab1 lab7  # Selected checks

The script extracts the command blocks from the Markdown files and runs them
in temporary directories with a temporary home directory. It does not change
your Git configuration, this repository or anything on GitHub.
"""

import collections
import concurrent.futures
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
WINDOWS = os.name == "nt"
TRAP = "trap 'echo \"!! $BASH_COMMAND\"' ERR\n"
SELF = "# Self-Assessment"


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def part(number):
    return read(next(ROOT.glob(f"{number}-GUIDE-*.md")).name)


def blocks(text, language="bash"):
    return re.findall(rf"(?m)^```{language}\n(.*?)^```", text, re.S)


def between(text, start, end=None):
    text = text.split(start, 1)[1]
    return text.split(end, 1)[0] if end else text


def lab(text, start, end, word):
    """Join the task blocks and solution blocks of a lab in order."""
    questions, answers = between(text, start, end).split("<details>", 1)
    answers = answers.split("</details>")[0]
    tasks = collections.defaultdict(str)
    solutions = collections.defaultdict(str)
    for item in re.split(rf"(?m)^### (?={word}|Setup)", questions)[1:]:
        found = re.match(rf"{word} (\d+)", item)
        tasks[int(found[1]) if found else 0] = "".join(blocks(item))
    for item in re.split(rf"(?m)^\*\*(?={word} \d)", answers)[1:]:
        solutions[int(re.match(rf"{word} (\d+)", item)[1])] = "".join(blocks(item))
    return "".join(
        f'echo "== {word} {n}"\n{tasks[n]}{solutions[n]}'
        for n in sorted(set(tasks) | set(solutions))
    )


def advanced():
    """Exercises 1 to 10 and the hook, with the documented answers."""
    text = read("ADVANCED-GIT-EXERCISES.md").split("\n## Answers\n")[0]
    after = {
        "# Stash with a descriptive message": 'git stash push -m "WIP: New feature"',
        "# Apply your stashed changes": (
            "git stash pop\n"
            "printf 'Production code v1.0 - FIXED BUG\\nWork in progress feature\\n' > app.js\n"
            "git add app.js feature.js\ngit commit -m 'Add new feature'\ngit stash drop"
        ),
        "# Use git reset to go back": "git reset --mixed HEAD~2",
        "# Revert the bug commit": "git revert --no-edit HEAD",
        "# View reflog\n# Find": "git reset --hard 'HEAD@{1}'\ncat important.txt",
        "# Recover the branch using reflog": (
            'id=$(git reflog | grep "commit: Experimental feature" | head -1 | cut -d" " -f1)\n'
            "git switch -c experimental $id\nls experiment.txt\ngit switch main"
        ),
        "# Decide what to keep": "echo resolved > conflict.txt",
    }
    out = ""
    for block in re.findall(r"(?m)^ *```bash\n(.*?)^ *```", text, re.S):
        block = block.replace(
            "git cherry-pick <commit-hash>",
            'git cherry-pick $(git log --format=%h --grep="Important fix" cherry-source -1)',
        ).replace(
            "git rebase -i HEAD~5",
            "GIT_SEQUENCE_EDITOR=\"sed -i.bak -e '2,\\$s/^pick/fixup/'\" git rebase -i HEAD~5",
        )
        if "# If bug exists" in block:
            block = block.split("# Git checks out")[0] + (
                "for i in 1 2 3 4; do\n"
                '  if git bisect log | grep -qE "first \'?bad"; then break; fi\n'
                "  if grep -q BUG app.js; then git bisect bad; else git bisect good; fi\n"
                "done\ngit bisect reset\n"
            )
        if "# Resolve conflict in file" in block:
            block = "printf 'resolved\\nMain\\nFeature\\n' > conflict.txt\n" + block
        out += block
        for marker, commands in after.items():
            if marker in block:
                out += commands + "\n"
    return out


def part5():
    text = part(5)
    return (
        blocks(between(text, "# 29. "))[0]
        + "git init -q --bare -b main ../github.git\n"
        "git remote add origin ../github.git\ngit push -q -u origin main\n"
        + blocks(between(text, "# 31. "))[0]
        + "".join(blocks(between(text, "# 32. ", "# 33. ")))
        + "sed -i.bak 's/sum(hours)/sum(hours) + 1/' planner.py\npython3 -m unittest\n"
    )


def part7_examples():
    text = part(7)
    test = next(b for b in blocks(text, "python") if b.startswith("import unittest"))
    return (
        "git init -q -b main examples\ncd examples\n"
        + "".join(blocks(between(text, "# 42. ", "# 43. ")))
        + "cat > test_path.py << 'EOF'\n" + test + "EOF\npython3 -m unittest\n"
    )


def practice():
    """Use the practice branches of this clone, without touching it."""
    source = ROOT.as_posix()
    refs = subprocess.run(
        ["git", "for-each-ref", "--format=%(refname)"], cwd=ROOT,
        capture_output=True, text=True, check=True,
    ).stdout.split()
    for prefix in ("refs/remotes/origin/practice/", "refs/heads/practice/"):
        if any(ref.startswith(prefix) for ref in refs):
            break
    else:
        return None
    text = lab(read("PRACTICE-PULL-REQUESTS.md"), "\n---\n", "## Optional", "Exercise")
    # Bash versions differ in how they report a failing subshell.
    text = re.sub(r"(?m)^(\(cd .*\))", r'\1 || echo "subshell failed"', text)
    return (
        "git init -q -b start clone\ncd clone\n"
        f"git fetch -q '{source}' HEAD:refs/heads/main '{prefix}*:refs/remotes/origin/practice/*'\n"
        "git switch -q main\n"
        + text
    )


def part4():
    text = between(part(4), "# 25. ", "## Challenge Projects")
    return "git init -q --bare -b main remote.git\n" + "".join(blocks(text)).replace(
        "<your-repo-url>", "../remote.git"
    )


# name: (script, commands that must fail in this order, text that must appear)
CHECKS = {
    "quickstart": (lambda: blocks(between(read("GIT-QUICK-START.md"), "## Practice Exercise"))[0],
                   [], ["Fast-forward", "Add feature"]),
    "lab1": (lambda: lab(part(1), "# Lab 1", SELF, "Task"),
             [], ["\n5\n", "Describe commits in notes", "notes.md"]),
    "lab2": (lambda: lab(part(2), "# Lab 2", SELF, "Task"),
             ["git merge vegan"], ["Fast-forward", "CONFLICT (content)", "\n5\n"]),
    "lab3": (lambda: lab(part(3), "# Lab 3", SELF, "Task"),
             ["git revert --no-edit published"], ["Record brilliant idea", "?? plan.txt"]),
    "part4": (part4, ["git merge branch-b"], ["CONFLICT (add/add)"]),
    "part5": (part5, ["python3 -m unittest"], ["Ran 3 tests", "FAILED (failures=2)"]),
    "lab6": (lambda: "".join(blocks(between(part(6), "## Guided Exploration", "## Hash")))
             + lab(part(6), "# Lab 6", SELF, "Task"),
             ["diff ../before.txt ../after.txt"],
             ["ce013625030ba8dba906f756967f9e9ca394464a", "dangling commit",
              "Commit built by hand", "\ntag\n"]),
    "part7": (part7_examples, [], [".gitignore:1:.env", "will be tracked", "Ran 3 tests", "OK"]),
    "lab7": (lambda: lab(part(7), "# Lab 7", SELF, "Step"),
             ["gitleaks git . --redact -v", 'git commit -m "Should be blocked"', "git add .env"],
             ["no leaks found", "leaks found: 1", "The following paths are ignored"]),
    "test": (lambda: blocks(read("ASSESSMENT.md").split("# Part B")[0])[0]
             + "".join(blocks(between(read("ASSESSMENT.md"), "<details>", "</details>"))),
             ["git merge feature/timeouts"], ["def area(w, h): return w * h"]),
    "advanced": (advanced,
                 ["git stash pop", "git push origin main", "git merge feature-branch",
                  "git rebase main", 'git commit -m "Test commit"'],
                 ["is the first bad commit", "Important work 3", "Sensitive data detected"]),
    "practice": (practice,
                 ["git merge origin/practice/2-conflict"],
                 ["ZeroDivisionError", "WEEKLY_GOAL = 15", "Squash commit", "ImportError",
                  "Add longest_session"]),
}


def run(name, bash, folder):
    script, must_fail, must_show = CHECKS[name]
    script = script()
    if script is None:
        return "SKIP", "practice branches not found; run: git fetch origin", ""
    if name == "lab7" and not shutil.which("gitleaks"):
        return "SKIP", "gitleaks is not installed", ""
    home, work = folder / name / "home", folder / name / "work"
    home.mkdir(parents=True)
    work.mkdir()
    (home / ".gitconfig").write_text(
        "[user]\n\tname = Course Test\n\temail = test@example.com\n"
        f"[core]\n\tautocrlf = {'true' if WINDOWS else 'input'}\n", encoding="utf-8")
    # Aliases are off in scripts. On Windows, test the alias from SETUP.md.
    alias = "shopt -s expand_aliases\nalias python3='py -3'\n" if WINDOWS else ""
    file = folder / name / "run.sh"
    file.write_text(alias + TRAP + script, encoding="utf-8", newline="\n")
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(HOME=str(home), GIT_EDITOR="true", GIT_PAGER="cat", GIT_TERMINAL_PROMPT="0",
               NO_COLOR="1", PYTHONDONTWRITEBYTECODE="1")
    env.pop("XDG_CONFIG_HOME", None)
    try:
        result = subprocess.run([bash, file.as_posix()], cwd=work, env=env, timeout=300,
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
    except subprocess.TimeoutExpired:
        return "FAIL", "timed out", ""
    output = result.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    # Since Git 2.55, bisect puts the term in quotation marks.
    output = output.replace("first 'bad' commit", "first bad commit")
    failed = [line[3:] for line in output.split("\n") if line.startswith("!! ")]
    if WINDOWS:
        failed = [line.replace("py -3", "python3") for line in failed]
    problems = []
    if failed != must_fail:
        problems.append(f"failing commands\n      expected {must_fail}\n      actual   {failed}")
    problems += [f"missing in output: {text!r}" for text in must_show if text not in output]
    return ("FAIL" if problems else "ok"), "; ".join(problems), output


def check_files():
    """Check internal links, code fences and dashes in all Markdown files."""
    def outside_fences(text):
        fence = None
        for line in text.split("\n"):
            mark = re.match(r"\s*(`{3,})(.*)$", line)
            if mark and fence is None:
                fence = mark[1]
            elif mark and len(mark[1]) >= len(fence) and not mark[2].strip():
                fence = None
            elif fence is None:
                yield line
        if fence:
            yield "UNCLOSED-FENCE"

    files = {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8")
             for p in ROOT.rglob("*.md") if ".git" not in p.parts}
    anchors, problems, links = {}, [], 0
    for name, text in files.items():
        seen, anchors[name] = collections.Counter(), set()
        for line in outside_fences(text):
            heading = re.match(r"#{1,6} (.*)", line)
            if heading:
                title = re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", heading[1]).strip().lower()
                slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
                anchors[name].add(f"{slug}-{seen[slug]}" if seen[slug] else slug)
                seen[slug] += 1
    for name, text in files.items():
        if re.search("[\u2013\u2014]", text):
            problems.append(f"{name}: long dash")
        if text.count("<details>") != text.count("</details>"):
            problems.append(f"{name}: unbalanced <details>")
        for line in outside_fences(text):
            if line == "UNCLOSED-FENCE":
                problems.append(f"{name}: code fence not closed")
            for target in re.findall(r"\]\(([^)]+)\)", line):
                if re.match(r"[a-z]+:", target):
                    continue
                links += 1
                path, _, anchor = target.partition("#")
                goal = (ROOT / name).parent / path if path else ROOT / name
                key = os.path.relpath(goal, ROOT).replace(os.sep, "/")
                if not goal.exists() or (anchor and anchor not in anchors.get(key, ())):
                    problems.append(f"{name}: broken link {target}")
    return ("FAIL" if problems else "ok"), "; ".join(problems) or f"{links} internal links", ""


def main():
    names = sys.argv[1:] or ["files", *CHECKS]
    unknown = [n for n in names if n != "files" and n not in CHECKS]
    if unknown:
        raise SystemExit(f"Unknown: {unknown}. Choose from: files {' '.join(CHECKS)}")
    bash = shutil.which("bash")
    system = subprocess.run([bash, "-c", "uname -s"], capture_output=True, text=True).stdout.strip() if bash else ""
    if WINDOWS and not system.startswith(("MINGW", "MSYS")):
        raise SystemExit("Run this script from Git Bash.")
    git = subprocess.run(["git", "--version"], capture_output=True, text=True).stdout.strip()
    print(f"{system} | {git} | Python {sys.version.split()[0]}\n")

    folder = pathlib.Path(tempfile.mkdtemp(prefix="git-course-"))
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        jobs = {n: pool.submit(check_files) if n == "files" else pool.submit(run, n, bash, folder)
                for n in names}
        results = {n: job.result() for n, job in jobs.items()}
    for name, (status, detail, output) in results.items():
        print(f"{status:4}  {name:11} {detail}")
        if status == "FAIL" and output:
            log = pathlib.Path(tempfile.gettempdir()) / f"git-course-{name}.log"
            log.write_text(output, encoding="utf-8")
            print(f"      full output: {log}")

    def make_writable(function, path, _):
        os.chmod(path, stat.S_IWRITE)
        function(path)

    # Git marks its object files read-only, which stops deletion on Windows.
    handler = "onexc" if sys.version_info >= (3, 12) else "onerror"
    shutil.rmtree(folder, **{handler: make_writable})
    count = collections.Counter(status for status, _, _ in results.values())
    print(f"\n{count['ok']} passed, {count['FAIL']} failed, {count['SKIP']} skipped")
    return 1 if count["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
