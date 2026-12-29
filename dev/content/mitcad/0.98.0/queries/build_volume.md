{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "build_volume",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/build_volume.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/build_volume.json)

Print profiles \> The Print property sets

## Native reference text

Print profiles > The Print property sets

| Query | Fields | Result |
|---|---|---|
| `build_volume` | | the root's printer: `printer` (`id`, `name`) or null, `bed` (its outline moved so that its middle is on the origin; null without one), `excluded`, `height`, `shift` (what the bed was moved by), `outside`: the shown bodies (a [reference wing](solid-features.md#wing-structure-ribs-and-spars-made-to-a-wing) only when a plate has it) whose box is beyond the bed's outline or height, below the bed or over an excluded area: `body`, `occurrence` (uids `O1/O4`), `name`, `path_name`, `min`, `max`, `reasons` |

## Manufacturing check

`level` is `problem` (it cannot be made so), `warning` (costly or risky)
or `info` (a fact). The kinds:

| Method | Kinds |
|---|---|
| Sheet Metal | `no_flat_pattern`, `hole_to_bend`, `hole_to_edge`, `web`, `small_hole`, `narrow_slot`, `blank`, `long_bend`, `bend_radius` (warning), `short_flange`, `no_relief`, `bend_collision`; a board or a laser cut sheet has those of the blank only |
| Milling | `unreachable`, `setups` (info, a warning over the limit), `sharp_corner`, `tight_corner`, `deep_hole` (warning), `narrow_flat_hole`, `thin_wall` (warning), `machine_travel` |
| 3D Printing | `overhang` (warning), `thin_wall`, `narrow_gap`, `build_volume` as [`design_review`](app-and-agents.md#design-review) answers them, `small_hole`, `narrow_slot`, `small_contact` (warning) |
| Injection Molding | `undercut`, `low_draft` (warning), `thin_wall`, `thick_wall` (warning), `sink_mark` (warning) |

## Design review

With `print: auto`, only scoped final bodies with an assigned print bed
face, a print plate or an effective printer profile are checked. Explicit
`true` checks all scoped printable bodies; `false` runs no print checks.
If `checks` selects no print rule, none runs regardless of `print`.
`no-bed-face` and `no-print-profile` are print checks that apply only to
a design with print plates; like `outside-build-volume` they request no
meshes. A selected modifying feature includes the final bodies its output
sets. The review uses the current body's first shown occurrence (else its
first occurrence, else its own coordinates), as the underlying print
queries do. Printer settings and the assigned plate are resolved through
that same occurrence path, including body overrides. The build-volume
check uses that placement's effective printer, which can differ from the
root's printer used by the ordinary `build_volume` query. The `contexts`
list identifies each checked body's occurrence path, assigned plate,
effective printer, nozzle diameter and layer height, including defaults
and body overrides. The build-volume check describes assembly placement,
not the later export's automatic arrangement; inspect the exported plate
layout too.
