{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "print_min_gap",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/print_min_gap.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/print_min_gap.json)

Narrow gaps between bodies printed in place

## Native reference text

Narrow gaps between bodies printed in place

| Query | Fields | Result |
|---|---|---|
| `print_min_gap` | `bodies` (body uids; empty or left out: the printed bodies at the marker, solids and mesh bodies), or `plate` (a [print plate](#print-plates) by id or name: the printed bodies that print on it; not both), `gap` (mm, greater than zero; left out: the design's user parameter `print_in_place_gap` when it is a length greater than zero, else 0.3 mm) | `gap`, `gap_from` (`query`, `parameter` or `default`), `bodies` (how many were checked), `pairs`: [{`a`, `b` (body uids), `names`, `distance` (mm), `on_a`, `on_b` (the closest points, design coordinates), `touches` (the bodies touch elsewhere: the gap is beside their contact)}], the closest first, `closest` (the smallest distance, `null` without pairs), `touching` (pairs that touch or overlap; their contact is `interference`'s), `unmeasured` (pairs that touch whose faces the kernel could not measure: a narrow gap beside their contact is not ruled out) |

## Long live queries as model jobs

A live `model_query` (docs/mcp.md) reads the window's document on its UI
thread. The analyses that check exact geometry across many bodies or many
positions run on the model's worker as a model job instead, as the
application's own analyses do: `interference`, `assembly_path`,
`contact_check`, `print_overhangs`, `print_thickness`, `print_min_gap`,
`draft_analysis`, `point_cloud_deviation`, `min_radius_analysis`,
`accessibility_analysis` (mitcad#2638) and `thickness_analysis`
(`mitcad_mcp::query_jobs::JOB_QUERIES`; the bridge's `mcp_query_job`
names the job of a checked query, empty for one read inline). Their
result is the same as read inline; quick reads stay inline, since a job
stops the background evaluation while it runs.

## Design review

| Rule id | Level | What it checks |
|---|---|---|
| `failed-feature` | error | A feature's current failure. |
| `auto-fixable` | warning | References which the model found under another name and Auto Fix can write back. |
| `sketch-underconstrained` | warning | A solved sketch with degrees of freedom greater than zero. |
| `sketch-fixed-heavy` | warning | Ordinary sketch entities held by fixed flags; projected geometry and the sketch axes are excluded. |
| `fixed-placement` | warning | A primitive on a fixed plane, including its picked-geometry placement, or a sketch on a fixed construction plane. |
| `volatile-parent` | warning | A selected face, edge or vertex whose topological name refers to a fillet, chamfer, pattern or mirror. Merely modifying a body after a fillet is not enough. |
| `repeated-literal` | info | The same literal length in at least three independent feature-owned parameter slots within the scope. Angles, counts, raw coordinates, shared named parameters and computed expressions are excluded. |
| `unused-parameter` | info | A user parameter not referenced by feature slots, parameter expressions or limits, bindings or configurations. |
| `default-names` | info | A feature name still formed from its type's default base followed by digits. |
| `ungrouped-timeline` | info | A feature outside every timeline group. |
| `overhang` | warning | Unsupported area from the existing print-overhang query, using the assigned bed face or design -Z, at 45 degrees. |
| `thin-wall` | warning | Thin regions from the existing print-thickness query, with a minimum of two nozzle diameters. |
| `outside-build-volume` | warning | The existing build-volume query lists the body's current shown placement outside the printer bed, height or permitted area. |
| `min-gap` | warning | Two checked bodies on the same plate (or, without plates, in the design) are apart but closer than the design's `print_in_place_gap`, else 0.3 mm, as `print_min_gap` finds them (mitcad#1519); the target is the pair's first body. |
| `stray-bodies` | warning | A piece that a feature in the scope split off a body (a cut that leaves a body in several pieces gives the extra pieces new bodies) still has a default name while another piece of the same split was named (mitcad#1731). The target is the unnamed piece. Splits where no piece is named are left to the user's naming. |
| `no-bed-face` | warning | A checked body on a print plate whose piece has no usable print bed face, so the 3D print export orients it automatically. A body on its own plate item, or on none, is a piece of its own; bodies on a plate through an occurrence item print as assembled, are one piece that turns onto a bed face of any of its bodies, and are reported once, at their first checked body (mitcad#1731). |
| `no-print-profile` | warning | A plate whose checked bodies include one without an effective printer profile: its 3MF names a placeholder printer the slicer cannot slice with (mitcad#1727, mitcad#1731). The target is the plate's id. |
| `split-profile` | warning | A feature whose profile region references a sketch change found as several regions (the region was split) or as fewer regions than the feature selected (selected regions merged). The feature builds with the regions found and otherwise keeps only its region warning; `auto_fix` writes them into the definition (mitcad#1731). |

## Narrow gaps between bodies printed in place

mitcad#1519: parts printed in place (a hinge and its pin, a captive part)
fuse when the gap between them is under about 0.3 mm. `interference` finds
bodies that overlap; `print_min_gap` finds those that lie too close where
they do not touch. It is an analysis only: no body, feature or export
changes. The logic is Rust (`print_analysis::gap_candidates`, `gap_kind`,
`face_gap`, the query in `api/print.rs`); the distances are the kernel's
exact ones (`Kernel::measure_between` of the two whole bodies, the same
minimum distance `measure` gives, and for bodies that touch
`Kernel::face_separations`, the same distance between pairs of their
faces, mitcad#1672).

```json
{"query": "print_min_gap"}
{"query": "print_min_gap", "plate": "Hinge", "gap": 0.4}
→ {"gap": 0.4, "gap_from": "query", "bodies": 2, "closest": 0.2, "touching": 0, "unmeasured": 0,
   "pairs": [{"a": "F2.b0", "b": "F4.b0", "names": ["Pin", "Knuckle"], "distance": 0.2,
              "on_a": [20, 10, 10], "on_b": [20.2, 10, 10], "touches": false}]}
{"query": "print_min_gap", "bodies": ["F9.b0", "F11.b0"]}
→ {"gap": 0.3, "gap_from": "default", "bodies": 2, "closest": 0.1, "touching": 1, "unmeasured": 0,
   "pairs": [{"a": "F9.b0", "b": "F11.b0", "names": ["Plate", "Wheel"], "distance": 0.1,
              "on_a": [112.6, 10, -2.5], "on_b": [112.5, 10, -2.5], "touches": true}]}
```

The second is a wheel lying on a plate with its peg in the plate's hole,
0.1 mm wider all round: the bodies touch, and the gap is the peg's.
