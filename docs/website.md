# Website architecture

Hugo Extended and Hextra are the website engine. Python does not generate HTML, and Pages does not interpret native CAD schemas.

## Source and generated ownership

- Source branches own native evidence in reference/, Python modules, and the Hugo project in site/.
- The reference build generates content/ (ordinary Markdown with JSON front matter) and data/ (navigation and route indexes). Native JSON, original Markdown and diffs retain their existing backend/version paths in each build scope; no duplicate static/ copy is committed.
- The publication module atomically replaces only build:main/ or build:dev/, recording SOURCE_COMMIT.txt.
- Pages stages content/ and data/ into Hugo, maps the remaining scope files to static/, and uses the exact site/ tree from the source commit recorded by that scope. Hugo generates HTML at the existing public routes.
- main maps to / and dev to /dev/. Both outputs are verified before one gh-pages publication. During a format transition, dispatch waits for both scopes and the main workflow to support the new format; incompatible inputs fail closed.

## Presentation

The generated Markdown includes parameter tables, referenced types, nested structure, native examples, schema JSON, version history and source links. It can be read directly in GitHub without running Hugo or JavaScript. JSON front matter contains page metadata, not HTML. Hugo templates and the link render hook handle layout, navigation and route conversion. A small site-owned JavaScript asset progressively enhances Markdown tables with filtering and collapsible details. The original source Markdown and native data are not altered by the presentation.

## Local workflow

Install local modules with python -m pip install -r requirements.txt. Generate a fresh scope with python -m cad_reference build --out build/reference. To assemble two prepared scopes locally, each must have SOURCE_COMMIT.txt and the reference format marker; invoke:

```sh
python -m cad_reference_pages.assemble --build prepared-build --out generated-site --theme main-site --dev-theme dev-site --base-url https://brainboxemb.github.io/tool.cad.reference/
```

The publication mode resolves both site templates automatically from recorded source commits. Exact public JSON URLs and source bytes are verified, as are all generated page routes. Chromium qualification tests the catalog and command pages at desktop/mobile sizes. Schema summaries are not runtime behavior verification.

## Latest-release publication scope

Production builds use `python -m cad_reference build --latest-only --out build/reference`. Both MAIN and DEV publish only the newest captured reference per backend and its changes against the preceding capture, including exact JSON diffs. Historical per-command status remains text; there are no historical HTML catalogs, command pages or previous command links. The original source snapshots and research remain in `reference/`; a full local archival build without the flag is still supported. Historical native Pages URLs are intentionally retired with this scope change. The normal static Hugo/Hextra renderer is retained. The `PAGES_SCOPE.txt` marker prevents a mixed-scope deployment, and the 1 GB guard rejects oversized output before publication.
