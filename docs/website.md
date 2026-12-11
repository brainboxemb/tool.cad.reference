# Website architecture

Hugo Extended and Hextra own HTML and layout. The Python reference generator owns ordinary Markdown and native evidence projection; the Pages module does not interpret CAD schema semantics or generate HTML.

## Source and generated ownership

- Source branches own native evidence in reference/, Python modules, and the Hugo project in site/.
- The reference build generates content/ (ordinary Markdown with JSON front matter) and data/ (navigation and route indexes). Native JSON, original Markdown and diffs retain their backend/version paths in each build scope. Complete generated Markdown is independently readable without running Hugo or JavaScript.
- The publication module atomically replaces only build:main/ or build:dev/, recording SOURCE_COMMIT.txt. Pages resolves the exact site/ template from each recorded source commit, not the current branch tip.
- MAIN maps to / and DEV to /dev/. Both outputs are verified before one gh-pages publication.

## Compatible shared viewer

Overview, catalog, change-index and research pages are ordinary Hugo/Hextra pages. Heavy command and change-detail routes have compact HTML entries that navigate to a shared Hextra shell for the selected backend, version and document kind. The shell checks the requested digest belongs to its lane/context, restores the original address (including query and fragment), and runs the existing reference enhancement. Existing HTML routes and native JSON/Markdown URLs remain intact.

Identical projected Markdown is stored once across both lanes using SHA-256. Documents are assembled into immutable UTF-8 byte packs with a 256 KiB target; a larger single document gets a dedicated pack. A digest-prefix index selects a pack and byte range. The builder checks every reconstructed document against its original bytes; the browser verifies the selected document digest before parsing. The local pinned Markdown-it parser disables raw HTML and images. No external CDN or server-side routing is required. Each lane uses its own source-pinned viewer code.

Explicitly annotated exact JSON fences are deferred: Pages verifies the original fence and the selected native value, records exact UTF-8 byte ranges and digests, and the viewer fetches the existing lane JSON only on request. The selected original bytes are displayed as text, without JavaScript numeric conversion. Full offline Markdown and all native evidence remain on build. Published entries link to the full Markdown at the immutable build commit when scripting is disabled.

## Alternative native delivery (not production)

The optional native manifest variant stores identical native files once across lanes and versions. Lane/version manifests map logical paths to content-addressed objects, SHA-256 and exact lengths. Static and dynamic source links resolve through the corresponding lane map. Every manifest record is verified byte-for-byte before and after assembly; deferred JSON still verifies its selected range.

This variant deliberately does not retain the old direct Pages native URLs. It requires an explicit consumer migration decision; it is not selected by the production workflow or source-pinned compatible rehearsal. All original native paths remain on build.

## Local qualification and rollout

Install local modules with python -m pip install -r requirements.txt. Generate a fresh scope with python -m cad_reference build --out build/reference. Prepare MAIN and DEV scopes including SOURCE_COMMIT.txt and the reference format marker.

- Baseline static site: python -m cad_reference_pages.assemble --build prepared-build --out generated-site --theme site --dev-theme site --base-url https://brainboxemb.github.io/tool.cad.reference/
- Shared candidate: python -m cad_reference_pages.shared_viewer --packed --defer-native --build prepared-build --out shared-site --template site --parser PATH_TO_PINNED_MARKDOWN_IT --license PATH_TO_LICENSE --base-url https://brainboxemb.github.io/tool.cad.reference/
- Alternative native candidate: add --manifest-native to the shared candidate command.
- Source-pinned rehearsal: python -m cad_reference_pages.assemble --shared-candidate --build PREPARED_BUILD_CHECKOUT --out generated-site --parser PATH_TO_PINNED_MARKDOWN_IT --license PATH_TO_LICENSE --repository brainboxemb/tool.cad.reference --base-url https://brainboxemb.github.io/tool.cad.reference/

The compatible publication command uses --publish --shared instead of --shared-candidate. It checks a clean/current build checkout, both source template renderer markers, exact native bytes, generated routes, pack integrity and the hard 1 GB capacity limit before any Git tree write. Reference publication waits for both scopes and MAIN to advertise the same renderer generation. A mixed transition waits; a stale build refuses publication.

PR qualification retains the complete static baseline browser suite and compares every baseline HTML route and compatible native byte path. Shared-viewer Chromium checks cover both lanes, desktop/mobile, navigation, deep links, native links, deferred data, request sizes and corrupted pack rejection. The alternative native variant is qualified separately and explicitly checks that old native URLs are absent. Both PR candidate measurements include production-length Markdown fallback URLs; the browser checks their lane-specific paths with JavaScript disabled using a synthetic revision URL, without fetching it. The real Git publication test separately verifies the immutable build-commit binding. Actual Pages deployment remains a separate acceptance step. Schema summaries are not runtime behavior verification.

Design history, measured experiments and qualification evidence: [issue #119](https://github.com/brainboxemb/tool.cad.reference/issues/119) and [PR #120](https://github.com/brainboxemb/tool.cad.reference/pull/120).

## Native excerpt links

Mitcad lookup responses are excerpts of a larger captured Markdown resource, not standalone copies of the upstream document. Fragment-only inline links in the native excerpt projection are rebased to a version-specific full native reference page. Generated schema anchors remain local. The original captured JSON and Markdown remain unchanged. The full reference page is ordinary Markdown in build; Pages verifies its body against the captured resource and stores only a small source/digest descriptor in the shared packs. The browser fetches and verifies the existing native Markdown only when the full reference is opened. Unresolved upstream fragments are shown as such rather than guessed. The captured full reference uses the original resource bytes. Parent-relative upstream links in excerpts and in the rendered full reference resolve against `core/model-api/src/commands.md` at the captured upstream commit (the source path is present in all six currently accepted Mitcad source trees). The raw full resource on build retains its original relative links; missing upstream paths and unresolved native fragments are not replaced with guessed targets. Qualification audits actual Hugo-rendered fragment links separately from browser rendering.

The native anchor audit reads actual Goldmark-rendered pages, rejects links accidentally left in the excerpt's local scope or crossing the lane/version, and reports unresolved native fragment IDs without inventing target headings. The shared viewer checks the baseline's resolved anchor IDs in Chromium for each captured Mitcad version (with both lanes covered on the historical version). A disposable real-Git publication test additionally exercises separate source template revisions, build provenance, capacity gating and the exact local gh-pages commit without touching any remote production refs.

Mitcad's upstream `core/mcp/src/reference.rs` documents that the agent reference removes issue-number annotations from headings and filters internal/unpermitted sections. The behavior of `shown_title` was checked at each accepted upstream revision. An unresolved captured fragment therefore retains its original identity and offers a link to the original source document at the exact recorded commit, rather than automatically redirecting to a similar heading. For example, the 0.70.0 source heading `Fitting the face to the thread (mitcad#1632)` appears in the captured resource without the issue suffix, while links keep the old suffix. The source link does not assert that every original anchor exists or that the upstream website can display a large file.
