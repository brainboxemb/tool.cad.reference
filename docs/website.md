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

## Shared Markdown viewer experiment (#119)

The opt-in `cad_reference_pages.pilot` command builds a separate, disposable site from the existing two prepared scopes. It never writes to the build branch or gh-pages. Hugo renders compact entry documents at the existing URLs. Full Markdown, including front matter, is stored once per SHA-256 digest across lanes; distinct content remains distinct. Each lane retains its own exact native files. All generated page routes are checked against the reference generator's URL convention; the viewer resolves source-relative generated links without downloading a catalog-wide route map. The browser loads the selected Markdown, uses a locally bundled, pinned Markdown-it parser (raw HTML and image rendering disabled), and rewrites generated relative links using the source path. No browser CDN request is necessary. A restrictive Content Security Policy supplements the parser's disabled raw HTML and image rules. A direct Markdown link remains available when scripting is disabled.

This experimental shell is deliberately not the production Hextra layout. Existing navigation, filtering, disclosures, syntax highlighting, anchor parity, security review, SEO and first-load transfer must be addressed before switching publication. Native files are still duplicated at their original lane URLs, and the number of logical files may increase even as bytes decrease. The CI smoke test compares payload inventory and exercises both lanes and desktop/mobile routes without changing production. No deployment claim follows from a successful pilot. A later iteration should compare compact static Hugo, integrate the proven viewer into Hextra, reduce redundant schema display data and quantify native duplication before selecting a permanent publication format.

The companion local-only `assemble --compact` experiment retains ordinary Hextra pages, minifies the site and uses an escaped plain-text code-block hook instead of expanding syntax highlighting into spans. CI builds the same prepared scopes in all three modes and records uncompressed bytes, file counts and representative code-text equivalence in `pilot-evidence/payload-comparison.json`. This measures a simpler alternative without changing normal publication. It deliberately omits the Hextra code-copy control; full UI parity is not claimed for either experiment.

The second local-only candidate, `cad_reference_pages.hextra_pilot`, keeps overview, catalog, change-index and research pages in their original Hextra layout. Heavy command and change-detail routes use compact entry pages that navigate to a shared Hextra shell for the selected backend, version and kind. The shell checks that the requested document digest belongs to that lane/context, restores category highlighting from document metadata, loads the shared Markdown, restores the original address (including query and fragment), and invokes the existing reference enhancement. Direct entries retain a plain Markdown fallback. This candidate trades one additional browser navigation for avoiding repeated Hextra layout bytes. Chromium checks the existing parameter tables, collapsible schema, native links, scoped navigation, deep links and reloads in both lanes. It is not yet a production publication mode.

The optional `hextra_pilot --defer-native` projection replaces only explicitly annotated exact JSON fences with references to existing native files. The reference generator still writes the complete Markdown and records source path, typed JSON pointer, fence range and digest in its front matter. Pages verifies the original fence and the selected native value, then records exact UTF-8 byte ranges and digests for the compact browser document. The viewer fetches the existing lane JSON only when requested, validates the selected range's SHA-256, and presents the original bytes as text (no JavaScript numeric conversion). All existing native URLs and bytes remain unchanged. The compact Markdown fallback contains native source links; the complete offline Markdown remains in the build scope. Diff detail fences are not yet deferred.

The optional `native_store` experiment measures a separate delivery API: content-addressed native objects, with MAIN/DEV-specific version manifests and source revisions. It checks every manifest record against the original bytes and estimates the total site size if that API replaced the existing native file tree. It does not create redirects or claim old JSON URL compatibility. A migration decision is required before replacing existing URLs; the build branch retains all original paths. Production publication now refuses a payload exceeding the documented 1 GB limit before creating or pushing a Pages tree, while local experiments remain advisory and measurable.

The reference layout supplies a compact global mobile navigation container to Hextra's existing hamburger controller instead of rendering a full command tree. This corrects the missing-sidebar browser error without disabling the upstream controller or duplicating thousands of navigation links.

The Hextra candidate accepts distinct source templates for MAIN and DEV. Only document bytes are shared; each lane serves the viewer code from its own source template. Production activation must retain the existing source-commit template selection and coordinate a compatible format transition across both scopes. The local-only experiments do not enable production assembly.

### Packed Markdown experiment

The Hextra candidate can optionally use `--packed` to replace individual shared Markdown files with immutable concatenated UTF-8 packs. The target size is 256 KiB; a larger individual document gets its own pack. A digest-prefix index selects a pack and exact byte range. Both lanes share these packs, and the browser validates the selected document's SHA-256 before parsing. The builder checks every reconstructed document against its original bytes. This keeps all HTML and native JSON routes unchanged, without requiring HTTP range support. The trade-off is two small requests and potentially more transferred bytes than one individual document. A production-like run may pass an immutable GitHub build commit URL with --fallback-base for the no-script full Markdown fallback. A synthetic local build makes no false claim that its Markdown exists on GitHub. First-load transfer and actual deployment remain to be verified. No pack is used by normal publication yet.

The packed browser smoke test also records the exact uncompressed index-plus-pack transfer for the first selected command and rejects a deliberately corrupted pack before rendering. These figures are local HTTP measurements, not public CDN latency or compressed network measurements.

After the earlier comparisons were recorded and qualified, PR qualification retains the complete existing static site and its browser suite, but no longer repeats the superseded compact-HTML and plain viewer builds. It now compares the packed Hextra candidate directly with the baseline, fails qualification if the candidate exceeds the site limit, and measures the optional native manifest projection against that same candidate. The earlier experiments remain locally reproducible.

The source-pinned rollout rehearsal (`assemble --shared-candidate`) resolves both site templates from the exact published build scope revisions. It checks both templates advertise `packed-hextra-v1`, refuses mixed generations before rendering, pins the full Markdown fallback to the actual build commit, enforces the capacity limit and checks the build ref again after assembly. It performs no Git write. Normal Pages publication is not switched by this command.

### Alternative native delivery candidate (explicit URL migration)

The local-only `hextra_pilot --packed --defer-native --manifest-native` mode builds a complete alternative site, not just a size projection. Its native manifests map logical backend/version paths to shared content-addressed objects; every object is checked against the original build evidence before and after assembly. Hugo resolves static source links using the prepared lane map, and the dynamic viewer resolves native links from the corresponding lane/version manifest. Exact JSON disclosures still verify the selected native byte range. Existing HTML routes and full Markdown on build remain, but the original direct Pages native URLs are deliberately absent in this experiment. Browser checks compare returned raw bytes and explicitly verify the old native route returns 404. This mode is never selected by the source-pinned shared-candidate rehearsal or by normal publication. Draft qualification measures both variants so the native delivery decision is informed by a complete site rather than an estimate.

The shared projection primitives now live independently of either viewer experiment. Source-pinned rehearsal also rejects a dirty build checkout. Payload logs separate entry-page, static-page and shared-shell HTML bytes, report the actual maximum pack and index sizes, and the Chromium results distinguish initial Markdown pack bytes from native manifest bytes.
