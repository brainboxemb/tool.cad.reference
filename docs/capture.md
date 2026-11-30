# Candidate capture

The reference repository records native API declarations, not geometry behavior. A candidate is not an accepted snapshot.

## Choose a release

Check the [runtime releases](https://github.com/brainboxemb/docker.cad.solidcraft/releases) and the tagged versions.env in that repository. Select the backend version and matching released runtime tag. Check the upstream release/tag for its full commit SHA. A new runtime release is not necessarily a new backend version.

For example, runtime v0.3.8 provides SolidCraft 0.50.0 and Mitcad 0.70.0, both already represented in the accepted evidence. A recapture of either is verification, not a new version. Do not copy it over existing evidence.

## Capture

Use the Capture candidate Actions workflow with explicit backend, version, runtime release and upstream commit; or run locally from the repository root with Docker and the local Python packages installed:

```sh
python -m cad_reference.candidate --backend mitcad --version 0.70.0 --runtime-release v0.3.8 --upstream-commit 806a4210126ab977ba678708dd476496ddbd2968 --out build/candidate
```

The entrypoint resolves the runtime tag to one exact repository digest, then delegates to backend-native capture. SolidCraft re-reads the registry and complete typed contracts; Mitcad re-reads the native reference in two sessions. The CLI version must match the requested backend release, and the complete snapshot is validated. The upstream commit is an operator-provided pin, not independently attested by the image: review it against release sources. The output is staged and only exposed after successful validation. The workflow uploads an artifact; it has no repository write permission.

## Qualification of the capture entrypoint

Capture-related pull requests independently recapture both accepted baseline
versions (SolidCraft 0.50.0 and Mitcad 0.70.0) from runtime v0.3.8, using
the upstream commits recorded in the existing accepted snapshots. The same
entrypoint supports `--verify-against reference/<backend>/versions/<version>`
for an explicit recapture. It checks the complete native JSON file set and
bytes, plus the capture manifest except the image tag/digest representation.
The workflow is read-only and does not replace accepted evidence. Presentation-only
pull requests do not trigger this runtime qualification.

## Review and accept

Inspect CANDIDATE.json, the native source metadata, coverage, null schemas and native lookup gaps. Compare with the last accepted version. For new evidence, copy only the verified new version directory under reference/<backend>/versions/ and retain the candidate provenance in the review. Submit a separate PR. The ordinary reference workflow checks the full build and website. Existing snapshots are immutable; recaptures of accepted versions may be compared, never silently replaced.

No scheduled capture or automatic acceptance is configured. Discovery of new versions is a separate, read-only follow-up if needed.
