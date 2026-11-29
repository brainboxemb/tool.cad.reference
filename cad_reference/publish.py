"""Publish generated files to a separate Git branch, without touching source."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile


def git(repo, *args, env=None):
    return subprocess.check_output(["git", "-C", str(repo), *args], env=env, text=True).strip()


def remote_sha(repo, branch):
    ref = f"refs/heads/{branch}"
    result = git(repo, "ls-remote", "--heads", "origin", ref)
    return result.split()[0] if result else None


def publish(repo: Path, output: Path, lane: str):
    repo, output = repo.resolve(), output.resolve()
    if lane not in {"main", "dev"}:
        raise ValueError("Only main and dev may publish")
    if not (output / "index.json").is_file() or not (output / "README.md").is_file():
        raise ValueError("Expected a complete generated reference")
    source = git(repo, "rev-parse", "HEAD")
    if remote_sha(repo, lane) != source:
        raise RuntimeError("Source branch advanced; refusing to publish stale checkout")
    branch = f"build/{lane}"
    parent = remote_sha(repo, branch)
    if parent:
        git(repo, "fetch", "--no-tags", "origin", f"refs/heads/{branch}")
        if git(repo, "rev-parse", "FETCH_HEAD") != parent:
            raise RuntimeError("Build branch advanced; rerun publication")
    (output / "SOURCE_COMMIT.txt").write_text(source + "\n", encoding="utf-8")
    gitdir = git(repo, "rev-parse", "--absolute-git-dir")
    with tempfile.TemporaryDirectory() as temp:
        env = os.environ.copy()
        env["GIT_INDEX_FILE"] = str(Path(temp) / "index")
        args = (f"--git-dir={gitdir}", f"--work-tree={output}")
        git(output, *args, "read-tree", "--empty", env=env)
        git(output, *args, "add", "-f", "-A", "--", ".", env=env)
        tree = git(output, *args, "write-tree", env=env)
    if parent and git(repo, "rev-parse", f"{parent}^{{tree}}") == tree:
        return parent
    args = ["commit-tree", tree, "-m", f"Reference build from {lane} {source}"]
    if parent:
        args += ["-p", parent]
    commit = git(repo, *args)
    if remote_sha(repo, lane) != source:
        raise RuntimeError("Source branch advanced during build; rerun publication")
    git(repo, "push", "origin", f"{commit}:refs/heads/{branch}")
    return commit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--lane", choices=["main", "dev"], required=True)
    args = parser.parse_args()
    print(publish(Path.cwd(), args.out, args.lane))
