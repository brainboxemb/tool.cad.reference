{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.simplify_spline",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.simplify_spline.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.simplify_spline.json)

Simplify Spline

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.simplify_spline.json)

## Native command JSON Schema

Simplify Spline: one open or closed spline (fit points, or control points, rational too) loses the points its shape does not need, changed in place (same id, kind, degree and rationality, no new point). Greedy: each step tries removing every point that may go with Remove Point's operation (sketch.remove\_spline\_point), takes the one nearest the original spline (deviation measured both ways by sampling) and keeps it while within tolerance. Kept: open ends and a closed control spline's closing point, points other curves use, a control spline's corner points with their knots and directions; with keep\_constrained points with constraints or dimensions, fixed points and fit points with their own tangent (else they may go, their constraints and dimensions with them); with keep\_end\_directions an open spline's end directions (a fit point spline's ends get their own tangents). Solved once more at the end: further off than the tolerance or not solving is refused and nothing changes. Refused in words: no spline, a projected spline, a derived offset's, an equation curve, a fixed spline, a tolerance not above 0. A pattern's spline is freed from its pattern. One undo step; none when no point goes. Result: simplify \{status (simplified or unchanged), unchanged (fewest\_points, all\_kept or none\_within\_tolerance), reason, points\_before, points\_after, removed\_points, removed\_conditions, deviation, tolerance (mm), original \{type, geometry\}\}. Its reference: model\_reference \{"command": "sketch.simplify\_spline"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.simplify_spline" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | The spline (c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` keep_constrained ` | ` boolean ` | No | Keep points with constraints or dimensions, fixed points and fit points with their own tangent | default: ` true ` |
| ` keep_end_directions ` | ` boolean ` | No | Keep an open spline's end directions | default: ` true ` |
| ` tolerance ` | ` number ` | No | How far the simplified spline may be from the original, mm; default 0.01 |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.simplify_spline",
    "curve": "c12",
    "sketch": "F1"
  },
  {
    "cmd": "sketch.simplify_spline",
    "curve": "c12",
    "keep_constrained": false,
    "sketch": "F1",
    "tolerance": 0.05
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Simplify Spline: one open or closed spline (fit points, or control points, rational too) loses the points its shape does not need, changed in place (same id, kind, degree and rationality, no new point). Greedy: each step tries removing every point that may go with Remove Point's operation (sketch.remove_spline_point), takes the one nearest the original spline (deviation measured both ways by sampling) and keeps it while within tolerance. Kept: open ends and a closed control spline's closing point, points other curves use, a control spline's corner points with their knots and directions; with keep_constrained points with constraints or dimensions, fixed points and fit points with their own tangent (else they may go, their constraints and dimensions with them); with keep_end_directions an open spline's end directions (a fit point spline's ends get their own tangents). Solved once more at the end: further off than the tolerance or not solving is refused and nothing changes. Refused in words: no spline, a projected spline, a derived offset's, an equation curve, a fixed spline, a tolerance not above 0. A pattern's spline is freed from its pattern. One undo step; none when no point goes. Result: simplify {status (simplified or unchanged), unchanged (fewest_points, all_kept or none_within_tolerance), reason, points_before, points_after, removed_points, removed_conditions, deviation, tolerance (mm), original {type, geometry}}. Its reference: model_reference {\"command\": \"sketch.simplify_spline\"}.",
  "examples": [
    {
      "cmd": "sketch.simplify_spline",
      "curve": "c12",
      "sketch": "F1"
    },
    {
      "cmd": "sketch.simplify_spline",
      "curve": "c12",
      "keep_constrained": false,
      "sketch": "F1",
      "tolerance": 0.05
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.simplify_spline"
    },
    "curve": {
      "description": "The spline (c<n>)",
      "type": "string"
    },
    "keep_constrained": {
      "default": true,
      "description": "Keep points with constraints or dimensions, fixed points and fit points with their own tangent",
      "type": "boolean"
    },
    "keep_end_directions": {
      "default": true,
      "description": "Keep an open spline's end directions",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "tolerance": {
      "description": "How far the simplified spline may be from the original, mm; default 0.01",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "curve"
  ],
  "title": "sketch.simplify_spline",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

## Simplify Spline

`sketch.simplify_spline` removes the points a
spline's shape does not need, within a tolerance. The spline changes in
place: the same id and kind, the same degree and rationality, no new
point.

```json
{"cmd": "sketch.simplify_spline", "sketch": "F1", "curve": "c12", "tolerance": 0.01,
 "keep_constrained": true, "keep_end_directions": true}
```

| Field | Meaning |
|---|---|
| `curve` | one `spline` (by control points, rational too) or `fitted_spline`, open or closed |
| `tolerance` | how far the result may be from the original, mm; default 0.01; refused unless a number above 0 |
| `keep_constrained` | default true: points with a constraint or a dimension, fixed points and fit points with their own tangent stay; false lets them go, their constraints and dimensions with them |
| `keep_end_directions` | default true: an open spline keeps its end directions |

- **How:** greedy removal by Remove Point's own operation
  ([`sketch.remove_spline_point`](#remove-point-on-a-spline)). Each step
  tries removing every point that may go (a fitted spline fitted again
  through the rest, a control point removed with one knot), takes the
  trial nearest the original (on a tie the first in the stored order) and
  makes it when it is within the tolerance; the spline is solved again
  after each removal, and the steps end when no trial fits.
- **Deviation:** measured both ways by sampling, as Convert to Curve's
  check: from points along the spline as it was when the command started
  to the trial, and from points along the trial back; the larger counts.
- **Kept:** an open spline's ends; a closed spline by control points'
  closing point; points other curves use; with `keep_constrained` the
  constrained, dimensioned and fixed points and own tangents; a spline by
  control points' corners (an interior knot as often as the degree): the
  corner's point and knot stay and its directions on both sides do not
  turn, likewise a closed one's directions where it closes; with
  `keep_end_directions` a spline by control points keeps its end
  directions (within rounding: an exact knot removal does), and a fitted
  spline's ends get their own tangents in the directions they had (an end
  a Tangent or Smooth already holds keeps that). A trial that would move a
  point that stays put (shared, fixed, constrained, an end or a corner's
  point) is not made. Conditions on the curve itself stay.
- **Checked:** the sketch is solved once more at the end; a solved spline
  further from the original than the tolerance, or a sketch that no
  longer solves, is refused in words and nothing changes.
- **Unchanged, not refused:** when no point goes the design and its undo
  history stay as they are and `unchanged` says why: `fewest_points` (an
  open fitted spline has 2, a closed one 3, a spline by control points
  its degree + 1), `all_kept` (every point is kept) or
  `none_within_tolerance`.
- **Refused in words:** a curve that is no spline, a projected spline, a
  derived offset's spline (also a linked Convert to Curve's spline and a
  block instance's), an equation curve, a fixed spline, a tolerance that
  is not a number above 0.
- A pattern's spline is freed from its pattern, as Remove Point frees it
  (a note says so).
- One undo step `Simplify Spline in <sketch>`; none when nothing changed.

The answer has the editing commands' fields (when points went) and
`simplify`: `curve`, `status` (`simplified` or `unchanged`), `unchanged`
and `reason` (null when points went), `points_before`, `points_after` (a
closed control point spline's closing point counted once),
`removed_points`, `removed_conditions` and `removed_condition_kinds`
(each `{"id", "dimension", "type"}`: what went with the points),
`deviation` and `tolerance` (mm), and `original` (`type` and `geometry`
of the spline as it was, as the `sketch` query gives a curve's; the
panel draws it behind the preview).

The app: **Simplify Spline…** in the sketch's Modify group and in a
spline's context menu, with Tolerance, Keep Constrained Points, Keep End
Directions and Show Curvature ([app/COMMANDS.md](../../../../app/COMMANDS.md#simplify-spline-mitcad5550)).

Code: `core/sketch/src/simplify_spline.rs`,
`core/model-api/src/sketch_simplify_spline.rs`,
`mitcad_solver::fitted_spline_2d` (the solve's interpolation for the
trials). Tests: `core/sketch/src/simplify_spline_5550_tests.rs` (exact
knot removal, a rational quadratic, collinear points, a sine with and
without end directions, protected points, a corner knot, a closed
spline, nothing to simplify, refusals),
`core/model-tests/sketch-curves/src/sketch_simplify_spline_5550_tests.rs`
(the answer, undo and redo, no undo step when unchanged, each preview
from the original, a dimensioned point kept or going with its dimension,
a pattern freed, refusals, saved and opened again) and
`tools/cli/tests/sketch_simplify_spline.json`.
