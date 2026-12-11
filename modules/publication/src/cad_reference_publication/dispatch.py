"""Dispatch Pages only when both published source templates support the publication scope."""
import re
from pathlib import Path
import subprocess

from .publish import git, remote_sha


RENDERER = "latest-reference-v1"


def read_at(repo, revision, path):
    result = subprocess.run(["git", "-C", str(repo), "show", f"{revision}:{path}"],
                            capture_output=True, text=True, check=False)
    return result.stdout.strip() if result.returncode == 0 else None


def pages_ready(repo):
    """Inspect immutable Git objects; a mixed generation is not deployable."""
    main = remote_sha(repo, "main")
    build = remote_sha(repo, "build")
    if not main or not build:
        return False
    for sha in (main, build):
        git(repo, "fetch", "--no-tags", "origin", sha)
    if read_at(repo, main, "site/PAGES_SCOPE.txt") != RENDERER:
        return False
    for lane in ("main", "dev"):
        if read_at(repo, build, f"{lane}/PAGES_SCOPE.txt") != RENDERER:
            return False
        source = read_at(repo, build, f"{lane}/SOURCE_COMMIT.txt")
        if source is None:
            return False
        if not re.fullmatch(r"[a-f0-9]{40}", source):
            raise ValueError(f"Invalid source revision in build:{lane}")
        git(repo, "fetch", "--no-tags", "origin", source)
        if read_at(repo, source, "site/PAGES_SCOPE.txt") != RENDERER:
            return False
    return remote_sha(repo, "main") == main and remote_sha(repo, "build") == build


def dispatch(repo):
    if not pages_ready(repo):
        print("Pages dispatch deferred: waiting for compatible MAIN and DEV source-pinned publication scopes.")
        return False
    subprocess.run(["gh", "workflow", "run", "pages.yml", "--ref", "main"],
                   cwd=repo, check=True)
    return True


if __name__ == "__main__":
    dispatch(Path.cwd())
