# Python module ownership

The repository follows the CAD library template's owned src-layout packages. Each module has its own pyproject.toml, src/<package>/ and tests/. Install all local packages together with python -m pip install -r requirements.txt.

| Owner | Package | Responsibility | Local dependencies |
| --- | --- | --- | --- |
| solidcraft | cad_reference_solidcraft | Registry and describe capture, validation, historical reproduction | none |
| mitcad | cad_reference_mitcad | Native headless MCP capture | none |
| comparison | cad_reference_comparison | Exact registry/schema differences and coverage checks | solidcraft |
| reference | cad_reference | Candidate orchestration, reference evidence projection and build CLI | solidcraft, mitcad, comparison |
| publication | cad_reference_publication | Git tree publication and scope isolation | none |
| pages | cad_reference_pages | Site assembly, Hugo invocation, browser qualification | publication |

No loose Python scripts or repository-level implementation package. Historical reproduction commands belong to the backend owning the evidence. The guarded completed build-ref migration is retained under publication for reproducibility, not part of normal builds. Unit tests stay with their owning module; real evidence fixtures remain in reference/ and are shared read-only. Workflows schedule tasks rather than embedding implementation.

## Commands

Run from the repository root after installing the local packages:

- python -m cad_reference build --latest-only --out build/reference (production scope)
- python -m cad_reference build --out build/archive (full local archival scope)
- python -m cad_reference --help
- python -m cad_reference.candidate --help
- python -m cad_reference_solidcraft.describe --help
- python -m cad_reference_solidcraft.historical_registry
- python -m cad_reference_solidcraft.historical_describe
- python -m cad_reference_mitcad.capture --help
- python -m cad_reference_publication.publish --help
- python -m cad_reference_pages.assemble --help

Tests: run python -m unittest discover -s modules/<owner>/tests -v for each owner. Browser qualification additionally needs Playwright and Chromium (the pages browser extra).

## Migration

Phase 1 moved ownership/imports and packaging. Phase 2 replaces Python HTML presentation with Markdown and structured front matter in each scope. Pages depends only on publication and stages prepared data into the exact source template of each lane. See [website architecture](website.md). Native paths for the latest published versions are unchanged; historical native lookup uses pinned source snapshots or archival builds. No consumer repository changes are included.
