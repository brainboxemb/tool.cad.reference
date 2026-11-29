"""Publish one generated scope to the shared build branch, preserving other scopes."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile

from .inputs import inputs_changed


def git(repo, *args, env=None):
    return subprocess.check_output(["git", "-C", str(repo), *args], env=env, text=True).strip()


def remote_sha(repo, branch):
    result = git(repo, "ls-remote", "--heads", "origin", f"refs/heads/{branch}")
    return result.split()[0] if result else None


def output_tree(repo, output):
    gitdir = git(repo, "rev-parse", "--absolute-git-dir")
    with tempfile.TemporaryDirectory() as temp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(temp) / "index"))
        args = (f"--git-dir={gitdir}", f"--work-tree={output}")
        git(output, *args, "read-tree", "--empty", env=env)
        git(output, *args, "add", "-f", "-A", "--", ".", env=env)
        return git(output, *args, "write-tree", env=env)


def fetch_parent(repo, branch):
    parent = remote_sha(repo, branch)
    if parent:
        git(repo, "fetch", "--no-tags", "origin", f"refs/heads/{branch}")
        parent = git(repo, "rev-parse", "FETCH_HEAD")
    return parent


def scope_tree(repo, parent, lane, tree):
    with tempfile.TemporaryDirectory() as temp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(temp) / "index"))
        git(repo, "read-tree", parent or "--empty", env=env)
        git(repo, "rm", "-r", "-f", "--cached", "--ignore-unmatch", "--", lane, env=env)
        git(repo, "read-tree", f"--prefix={lane}/", tree, env=env)
        return git(repo, "write-tree", env=env)


def publish_tree(repo, branch, tree, parent, message):
    if parent and git(repo, "rev-parse", f"{parent}^{{tree}}") == tree:
        return parent
    args = ["commit-tree", tree, "-m", message]
    if parent:
        args += ["-p", parent]
    commit = git(repo, *args)
    git(repo, "push", "origin", f"{commit}:refs/heads/{branch}")
    return commit


def source_current(repo, lane, source):
    """Allow only maintenance-doc changes after the actual build checkout."""
    tip = remote_sha(repo, lane)
    if tip == source:
        return True
    if not tip:
        return False
    git(repo, "fetch", "--no-tags", "origin", f"refs/heads/{lane}")
    tip = git(repo, "rev-parse", "FETCH_HEAD")
    ancestor = subprocess.run(
        ["git", "-C", str(repo), "merge-base", "--is-ancestor", source, tip],
        check=False,
    )
    return ancestor.returncode == 0 and not inputs_changed(repo, source, tip)


def publish(repo: Path, output: Path, lane: str):
    repo, output = repo.resolve(), output.resolve()
    if lane not in {"main", "dev"}:
        raise ValueError("Only main and dev may publish")
    if not (output / "index.json").is_file() or not (output / "README.md").is_file():
        raise ValueError("Expected a complete generated reference")
    source = git(repo, "rev-parse", "HEAD")
    (output / "SOURCE_COMMIT.txt").write_text(source + "\n", encoding="utf-8")
    tree = output_tree(repo, output)
    for attempt in range(5):
        if not source_current(repo, lane, source):
            raise RuntimeError("Source branch advanced; refusing to publish stale checkout")
        parent = fetch_parent(repo, "build")
        merged = scope_tree(repo, parent, lane, tree)
        if not source_current(repo, lane, source):
            raise RuntimeError("Source branch advanced during build")
        try:
            return publish_tree(repo, "build", merged, parent, f"Reference build from {lane} {source}")
        except subprocess.CalledProcessError:
            if remote_sha(repo, "build") == parent or attempt == 4:
                raise
            # Another lane won the push; reapply only our scope to its new tree.
    raise RuntimeError("Publication retries exhausted")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--lane", choices=["main", "dev"], required=True)
    args = parser.parse_args()
    print(publish(Path.cwd(), args.out, args.lane))
