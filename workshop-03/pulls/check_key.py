"""Check that the Census API key has not leaked into Git.

Loads CENSUS_API_KEY from the repo's .env the same way
census_counties.py does, then searches for that exact value in:

  1. Every file Git would commit: tracked files plus untracked files
     that .gitignore does not exclude.
  2. The full Git history: every commit reachable from any branch, tag,
     stash or reflog entry, including lines that were later removed.

Prints file names and commit IDs only. The key is never printed and is
never passed to a command: Git output is read into Python and searched
here.
"""

import os
import subprocess
import sys
from pathlib import Path

from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parents[2]


def git(*args):
    return subprocess.run(
        ["git", "-C", str(REPO_ROOT), *args],
        capture_output=True,
        check=True,
    ).stdout


def main():
    load_dotenv(REPO_ROOT / ".env")
    key = os.environ.get("CENSUS_API_KEY", "").strip()
    if not key:
        sys.exit("CENSUS_API_KEY is missing or empty in .env. Nothing to check.")
    needle = key.encode()

    # 1. Files Git would commit (tracked + untracked, not ignored).
    names = git("ls-files", "-z", "--cached", "--others", "--exclude-standard")
    files = sorted({n.decode() for n in names.split(b"\0") if n})
    hits_files = []
    for name in files:
        path = REPO_ROOT / name
        if path.is_file() and needle in path.read_bytes():
            hits_files.append(name)

    # 2. Full history: every patch of every reachable commit.
    has_commits = (
        subprocess.run(
            ["git", "-C", str(REPO_ROOT), "rev-parse", "--verify", "-q", "HEAD"],
            capture_output=True,
        ).returncode
        == 0
    )
    hits_commits = {}
    n_commits = 0
    if has_commits:
        log = git(
            "log", "--all", "--reflog", "-p", "--binary", "--no-color",
            "--format=@@COMMIT@@ %H",
        )
        commit, current_file = None, None
        for line in log.split(b"\n"):
            if line.startswith(b"@@COMMIT@@ "):
                commit = line.split()[1].decode()
                n_commits += 1
            elif line.startswith(b"diff --git "):
                current_file = line.split(b" b/", 1)[-1].decode(errors="replace")
            elif needle in line and commit:
                hits_commits.setdefault(commit, set()).add(current_file or "?")

    print(f"Files Git would commit: {len(files)} searched")
    if hits_files:
        print("  KEY FOUND in:")
        for name in hits_files:
            print(f"    {name}")
    else:
        print("  Key not found in any of them.")

    if not has_commits:
        print("Git history: no commits yet, nothing to search.")
    else:
        print(f"Git history: {n_commits} commits searched (all refs and reflog)")
        if hits_commits:
            print("  KEY FOUND in:")
            for c, fs in sorted(hits_commits.items()):
                print(f"    {c}  {', '.join(sorted(fs))}")
        else:
            print("  Key not found in any commit.")

    sys.exit(1 if hits_files or hits_commits else 0)


if __name__ == "__main__":
    main()
