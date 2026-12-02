{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "build_volume",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/build_volume.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/build_volume.json)

Print profiles

## Native reference text

Print profiles

| Query | Fields | Result |
|---|---|---|
| `build_volume` | | the root's printer: `printer` (`id`, `name`) or null, `bed` (its outline moved so that its middle is on the origin; null without one), `excluded`, `height`, `shift` (what the bed was moved by), `outside`: the shown bodies whose box is beyond the bed's outline or height, below the bed or over an excluded area: `body`, `occurrence` (uids `O1/O4`), `name`, `path_name`, `min`, `max`, `reasons` |

## Design review

With `print: auto`, only scoped final bodies with an assigned print bed
face, a print plate or an effective printer profile are checked. Explicit
`true` checks all scoped printable bodies; `false` runs no print checks.
If `checks` selects no print rule, none runs regardless of `print`.
`no-bed-face` and `no-print-profile` are print checks that apply only to
a design with print plates; like `outside-build-volume` they request no
meshes.
A selected modifying feature includes the final bodies its output sets.
The review uses the current body's first shown occurrence (else its
first occurrence, else its own coordinates), as the underlying print
queries do. Printer settings and the assigned plate are resolved through
that same occurrence path, including body overrides. The build-volume
check uses that placement's effective printer, which can differ from the
root's printer used by the ordinary `build_volume` query. The `contexts`
list identifies each checked body's occurrence path, assigned plate,
effective printer, nozzle diameter and layer height, including defaults
and body overrides. The build-volume check describes assembly
placement, not the later export's automatic arrangement; inspect the
exported plate layout too.
