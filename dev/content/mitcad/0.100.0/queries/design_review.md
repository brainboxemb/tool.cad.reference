{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "design_review",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/design_review.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/design_review.json)

Design review

## Native reference text

Design review

| Query | Fields | Result |
|---|---|---|
| `design_review` | `scope` (`all` by default, a component uid or name, or an array of feature uids), `checks` (rule ids; all when omitted, none for an empty array), `print` (`auto` by default, `true`, `false`) | `findings`: `rule`, `level` (`error`, `warning`, `info`, the Notice levels), `target` (feature uid, body uid, plate id or user parameter name), `message`, `advice`, `guide` (`topic`, `anchor`); `errors` (print checks that could not run: `rule`, `target`, `message`); `print` (`enabled`, `bodies`, `contexts`, `default_nozzle_diameter`, `default_layer_height`) |

## Feature definitions

Shared rules:

- What a feature's panel points out while it is open, but the user
  accepts with the result, is a remark: a fillet's or a
  chamfer's tangent chain that stops where other sharp edges meet, the
  edges that continue it left sharp ([fillet](dress-ups.md#fillet), `tangent_chain`).
  A remark is no warning and does not count in the feature's `level` or
  `status`: once the feature is accepted nothing in the application marks
  it. Agents keep the fact: each remark is an `info` notice with its
  places, after the feature's other notices, in the `timeline` and
  `feature` queries, a preview's `notices` (without `target`) and the
  results of `add_feature` and `edit_feature`, and its message is listed
  in their `remarks` (the plain words). `design_review` does not count
  it. The command panel shows a preview's `remarks` in its message line
  as information, after its infos; the pointer over the message paints
  their places. Evaluators call `EvalContext::remark` (`warn_notes`
  takes the geometry's); `Kernel::remarks` gives the geometry's with their
  places (`geometry::Shape::remarks`, kept with the feature's result in
  the result store, not in a stored shape).

## Modeling hints in MCP command results

The rules are `sketch-underconstrained`, `fixed-placement`, and
`volatile-parent`, shared with the `design_review` query. Untouched features,
merely recomputed dependants and old failures are not included. An empty
`hints` array means no finding for the edited features. A stopped command
array reviews only the entries that actually ran; a refused and rolled-back
array returns its refusal without hints. Undo and redo produce no hints.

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

Examples through the model query tool:

```json
{"query": "design_review", "print": false}
{"query": "design_review", "scope": "C2", "checks": ["failed-feature", "fixed-placement"]}
{"query": "design_review", "scope": ["F2", "F5"], "checks": ["sketch-underconstrained", "fixed-placement", "volatile-parent"], "print": false}
```

A component scope selects features owned by that component; `C0` selects
only the root's own features, while `all` selects the whole design. A
feature array selects exactly those features, each once; an empty array
selects none. Unknown components, feature uids and check ids are refused.
User parameters are global, so `unused-parameter` runs only with scope
`all`. Geometry and sketch guidance is for unsuppressed features before
the timeline marker; names and grouping also describe rolled-back and
suppressed definitions.
