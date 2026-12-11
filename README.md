# CAD reference

Independent versioned engineering reference for SolidCraft and Mitcad. Raw evidence is the source of truth; developer and agent views are generated from it.

## Start here

- [SolidCraft versions](reference/solidcraft/README.md)
- [Mitcad status](reference/mitcad/README.md)
- [Handoff](docs/handoff.md)
- [Development plan](docs/plan.md)
- [Research format](docs/research.md)
- [Agent reference access](docs/agent-reference.md)
- [Candidate capture and review](docs/capture.md)

Python 3.10+; install the owned local Python packages. Install with `python -m pip install -r requirements.txt`. Docker is needed only for live backend capture or verification. Run from the repository root:

```sh
for owner in solidcraft mitcad comparison reference publication pages; do
  python -m unittest discover -s modules/$owner/tests -v
done
python -m cad_reference build --latest-only --out build/reference
python -m cad_reference diff reference/solidcraft/versions/0.49.0/commands.json reference/solidcraft/versions/0.50.0/commands.json --out build/diff
```

Open build/reference/README.md for generated navigation. A build creates a fresh output directory and refuses to overwrite a non-empty one. CI runs tests and uploads the latest-only generated reference as an artifact. Omit `--latest-only` for a full local archival build. On main/dev pushes that change build inputs, the tested output is also published to the shared `build` branch, under [main/](https://github.com/brainboxemb/tool.cad.reference/tree/build/main) and [dev/](https://github.com/brainboxemb/tool.cad.reference/tree/build/dev) respectively. Each scope records SOURCE_COMMIT.txt; PRs never publish. A separate Pages workflow assembles both scopes into one `gh-pages` tree. Raw version snapshots are browsable directly on GitHub, including their original command catalogs.

## New backend release

Use the [candidate capture procedure](docs/capture.md) for SolidCraft and Mitcad.
Select an exact released runtime and upstream commit. The entrypoint resolves
the immutable image digest, independently verifies native evidence, and
stages a reviewable candidate outside accepted snapshots.

```sh
python -m cad_reference.candidate --help
```

Accept a new version only through a separate snapshot PR. Existing evidence
must not be overwritten. CI generates adjacent-version differences
automatically; metadata changes do not prove behavioral compatibility.

No Forge dependency at runtime. Forge retains its existing copies until a separate consumer migration has been tested.

## Developer website

The Pages workflow assembles both generated build scopes into one `gh-pages` tree. Each generated scope contains ordinary Markdown under content/ and navigation/route metadata under data/. Each lane publishes only its latest captured SolidCraft and Mitcad versions and the API changes from the immediately preceding capture. Historical Pages and moving build-branch version URLs are retired; immutable source snapshots remain available in `reference/` and full archival builds remain possible. Hugo renders the Markdown with the site template at the exact recorded source commit for each lane. It produces a searchable catalog and individual command pages. To activate public hosting, choose **Settings → Pages → Deploy from a branch → gh-pages → / (root)**, or **GitHub Actions**. The Pages workflow detects the selected source and avoids duplicate deployments. In Actions mode, run the **Pages** workflow from `main` to deploy. Subsequent source builds dispatch it automatically. If Pages is disabled, the generated `gh-pages` branch remains available without claiming a public deployment.

See [website architecture](docs/website.md) for the separation between Python-generated reference content and Hugo/Hextra presentation.

See [module ownership and CLI entrypoints](docs/modules.md).
