# Website architecture

The site uses Hugo Extended and Hextra, pinned to the same versions as the CAD library template. Python owns capture, exact comparison, validation and projections of native schemas; it does not replace Hugo as the website framework.

- `modules/reference/src/cad_reference/render.py`: generated reference data, native JSON, indexes and differences.
- `modules/pages/src/cad_reference_pages/assemble.py` and the reference package's `command_pages.py`, `schema_view.py`, `mitcad_reference.py`: current API body renderers.
- `modules/pages/src/cad_reference_pages/theme.py`: adapts the generated API bodies into Hugo content and prepares a small navigation data file. Raw JSON is copied as static data, byte for byte.
- `site/layouts/reference/` and `site/layouts/partials/reference/`: shared Hugo layout and scope-aware API navigation. Hextra supplies the outer theme, navbar and theme switching.
- `site/assets/css/custom.css`: API-specific styling.

The current implementation is hybrid: API bodies are generated as HTML before Hugo assembles the site. Do not extend this into a separate website framework. Prefer moving presentation concerns into shared Hugo templates/partials and keeping native-schema interpretation in Python. The approved #34 migration replaces HTML body generation with plain Markdown and structured metadata generated into each build scope; Pages consumes matching source templates and prepared output. See [module ownership](modules.md).

The build branch continues to contain independent main/dev data scopes; the Pages workflow assembles both in one site. Stable URLs and exact machine-readable files are part of the publication contract.
