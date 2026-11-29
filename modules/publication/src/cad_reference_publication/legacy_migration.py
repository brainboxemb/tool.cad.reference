"""One-time migration of split generated refs to a single scoped build ref."""
from pathlib import Path
from cad_reference_publication.publish import git, remote_sha, fetch_parent, scope_tree


def main():
    repo = Path.cwd()
    if remote_sha(repo, "build"):
        raise RuntimeError("Shared build already exists; refusing to replace it")
    old = {}
    trees = {}
    combined = None
    for lane in ("main", "dev"):
        ref = f"build/{lane}"
        sha = fetch_parent(repo, ref)
        if not sha:
            raise RuntimeError(f"Missing legacy ref {ref}")
        old[lane] = sha
        trees[lane] = git(repo, "rev-parse", sha + "^{tree}")
        if git(repo, "show", f"{sha}:SOURCE_COMMIT.txt") != remote_sha(repo, lane):
            raise RuntimeError(f"Legacy {lane} output is not current")
        combined = scope_tree(repo, combined, lane, trees[lane])
    for lane, tree in trees.items():
        assert git(repo, "rev-parse", f"{combined}:{lane}") == tree
    commit = git(repo, "commit-tree", combined, "-p", old["main"], "-p", old["dev"], "-m", "Migrate legacy build refs to main/ and dev/ scopes")
    # Retain exact recovery refs before removing conflicting names.
    for lane, sha in old.items():
        backup = f"legacy-build-{lane}"
        existing = remote_sha(repo, backup)
        if existing and existing != sha:
            raise RuntimeError(f"Unexpected recovery ref {backup}")
        git(repo, "push", "origin", f"{sha}:refs/heads/{backup}")
    leases = [f"--force-with-lease=refs/heads/build/{lane}:{sha}" for lane, sha in old.items()]
    git(repo, "push", "--atomic", *leases, "origin", ":refs/heads/build/main", ":refs/heads/build/dev")
    git(repo, "push", "origin", f"{commit}:refs/heads/build")
    if fetch_parent(repo, "build") != commit:
        raise RuntimeError("Shared build verification failed; recovery refs retained")
    for lane, tree in trees.items():
        if git(repo, "rev-parse", f"{commit}:{lane}") != tree:
            raise RuntimeError("Scope tree mismatch; recovery refs retained")
    # Both original commits are now parents of the verified shared commit.
    git(repo, "push", "--atomic", "origin", ":refs/heads/legacy-build-main", ":refs/heads/legacy-build-dev")
    print(f"Verified migration: {commit}", flush=True)


if __name__ == "__main__":
    main()
