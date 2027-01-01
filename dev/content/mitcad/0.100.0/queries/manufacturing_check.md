{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "manufacturing_check",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/manufacturing_check.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/manufacturing_check.json)

Manufacturing check

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F3.b0"
  ],
  "limits": {
    "smallest_cutter": 4
  },
  "method": "Milling",
  "query": "manufacturing_check"
}
```

## Native reference text

## Manufacturing check

Whether each component can be made by its **Manufacturing Method**
([Properties](parameters.md#properties), `Bill of Materials /
Manufacturing Method`), and what to change where it cannot
(`core/model-api/src/manufacturing_check.rs` and its folder; the measuring
in `core/model-leaves/src/manufacturing/`).

```json
{"query": "manufacturing_check", "bodies": ["F3.b0"], "limits": {"hole_to_bend": 5}}
```

| Field | Meaning |
|---|---|
| `bodies` | The bodies whose components to check, by uid; left out or empty: every visible solid body. A component is checked once however often it is placed, with only its bodies of the list. |
| `method` | Checks every component as if it were made so (`Sheet Metal`, `Milling`, `3D Printing`, `Injection Molding`, …); the design keeps its methods. |
| `limits` | The caller's own limits by their keys (below), in place of what the design or the defaults give: mm, degrees, a ratio or a whole number. |
| `pull`, `occurrence`, `flip` | A mold's pull direction, as [Draft analysis](#draft-analysis) takes it; without it the component's X, Y or Z axis with the fewest undercuts, which a note says. |
| `project` | A project's folder, for its tool libraries. |
| `name` | A kept check by its name, in place of `bodies`, `limits` and the pull. |
| `check` | `false`: the components with their methods and limits and what is known of those that did not change; nothing is worked out, the others are `waiting`. |

The answer: `problems` and `warnings` (their numbers over all components),
`components` (those with the most problems first, then warnings) and
`left_out` (`component` or `body`, `name` and `why`: `purchased`, also for
a reference component, or `not_solid`). While a listed body or the pull is
not there at the marker the answer is `{"error": …}`, in words. A
component has:

| Field | Meaning |
|---|---|
| `component`, `name`, `bodies` | Which one, and its bodies checked. |
| `method`, `method_from`, `method_text` | The method; `query`, `chosen` (its property), `automatic` or `none`; and as the interface shows it (`Milling (automatic)`). |
| `status` | `findings`, `no_problems`, `choose_method` (none is worked out), `not_checked` (there is no check for the method), `waiting`, or `failed` with `error`. |
| `limits` | Each limit of the method: `key`, `label`, `unit` (`length`, `angle`, `number`, `count`), `value` (null: not checked), `source`, `from` (the rules', printer's or machine's name), and what it is without the caller's own: `default`, `default_source`. |
| `findings` | What is wrong, each with `kind`, `title`, `level`, `message`, `advice`, `measured`, `needed`, `measure` (what the two are: `length`, `angle`, `area`, `count`), `body`, `places` (faces by their [topological names](core.md#references-to-geometry), or the body) and the box round the place in the design, `min` and `max`. |
| `problems`, `warnings`, `notes` | Their numbers, and what else is worth saying in words. |
| `pull` | A molded component's `direction` and `from` (`given`, `automatic`). |
| `unchanged` | True when nothing it depends on changed since it was checked last: the answer is the kept one. |

`level` is `problem` (it cannot be made so), `warning` (costly or risky)
or `info` (a fact). The kinds:

| Method | Kinds |
|---|---|
| Sheet Metal | `no_flat_pattern`, `hole_to_bend`, `hole_to_edge`, `web`, `small_hole`, `narrow_slot`, `blank`, `long_bend`, `bend_radius` (warning), `short_flange`, `no_relief`, `bend_collision`; a board or a laser cut sheet has those of the blank only |
| Milling | `unreachable`, `setups` (info, a warning over the limit), `sharp_corner`, `tight_corner`, `deep_hole` (warning), `narrow_flat_hole`, `thin_wall` (warning), `machine_travel` |
| 3D Printing | `overhang` (warning), `thin_wall`, `narrow_gap`, `build_volume` as [`design_review`](app-and-agents.md#design-review) answers them, `small_hole`, `narrow_slot`, `small_contact` (warning) |
| Injection Molding | `undercut`, `low_draft` (warning), `thin_wall`, `thick_wall` (warning), `sink_mark` (warning) |

A `thin_wall`'s and a `narrow_slot`'s `measured` is the wall's or slot's
own, measured on the exact faces: the same number as `print_thickness`
gives ([Print analysis](printing.md#print-analysis)).

**Limits** and where they come from (`source`: `given`, `sheet_rules`,
`plastic_rule`, `printer`, `nozzle`, `parameter`, `tool_libraries`,
`machine`, `material` or `default`):

| Method | Key | Without the caller's own |
|---|---|---|
| Sheet Metal | `hole_to_bend`, `hole_to_edge`, `smallest_hole`, `smallest_web` | the body's Sheet Rules ([Limits for the Manufacturing Check](sheet-metal.md#limits-for-the-manufacturing-check)), else 2, 1.5, 1 and 1 thicknesses |
| | `bend_radius` | the rules' bend radius |
| | `blank_width`, `blank_length`, `longest_bend` | the rules', else not checked |
| | `flange_ratio` | 2.5: a flange is at least so many thicknesses and the bend's setback high |
| Milling | `smallest_cutter`, `depth_to_diameter` | the end mills of the setup's machine, else of the tool libraries, each to its own reach; else 3 mm and 4 |
| | `hole_depth_ratio`, `setups` | 10, 3 |
| | `milled_wall` | 0.8 mm for a metal, 1.5 mm for plastics and wood |
| 3D Printing | `nozzle`, `overhang_angle` | the printer's nozzle, else 0.4 mm; 45 degrees from vertical |
| | `printed_wall`, `printed_hole`, `printed_gap` | from the nozzle; the gap as [`print_min_gap`](printing.md)'s |
| | `bed_height_ratio` | 8: a body is at most so many times as high as its contact with the bed is wide |
| Injection Molding | `smallest_draft`, `smallest_wall`, `largest_wall`, `nominal_wall` | the component's Plastic Rule, else the design's own, else 1 degree, 0.8 mm, 4 mm and the part's usual wall as measured |
| | `sink_ratio` | 1.5 times the walls round it |

A body in CNC setups is checked with those setups' directions and machine
only. A wrong key or value is refused in words.

**Kept in the document** as an analysis (`add_analysis`, `edit_analysis`)
of type `manufacturing` with `bodies`, `limits`, `pull`, `occurrence` and
`flip`, each as above and each optional:

```json
{"cmd": "add_analysis", "def": {"type": "manufacturing", "bodies": ["F3.b0"], "limits": {"hole_to_bend": 5}}}
```

As an [interference check](#kept-interference-checks) it
is not drawn, so `visible` cannot be set; the query with its `name` gives
the results of the design as it is now.

In the live server the query is a
[model job](core.md#long-live-queries-as-model-jobs) with its progress and
Cancel, unless `check` is `false`. The findings of a component are kept by
all they depend on (its bodies, limits, method and what they come from),
so that a component that did not change is not worked out again. A Cancel
also stops the kernel inside its operations (`Kernel::interruptible`), and
nothing of the component it stopped in is kept.

Tests: `core/model-tests/analysis/src/manufacturing_check_7292_tests.rs`
(mock kernel), `core/model-leaves/src/manufacturing/tests.rs`,
`cli.manufacturing_check_sheet`, `_milling`, `_printing` and `_molding`
with the real kernel, each also with 200 holes (`…_holes`), and
`app.manufacturing_check_cancel`.


## Long live queries as model jobs

A live `model_query` (docs/mcp.md) reads the window's document on its UI
thread. The analyses that check exact geometry across many bodies or many
positions run on the model's worker as a model job instead, as the
application's own analyses do: `interference`, `assembly_path`,
`contact_check`, `print_overhangs`, `print_thickness`, `print_min_gap`,
`draft_analysis`, `point_cloud_deviation`, `min_radius_analysis`,
`accessibility_analysis`, `thickness_analysis` and `manufacturing_check`
(unless its `check` is `false`)
(`mitcad_mcp::query_jobs::JOB_QUERIES`; the bridge's `mcp_query_job`
names the job of a checked query, empty for one read inline). So does
`sheet_folding` when it looks for a collision (`"collision": true`); a
stage alone is read inline. Their
result is the same as read inline; quick reads stay inline, since a job
stops the background evaluation while it runs.
