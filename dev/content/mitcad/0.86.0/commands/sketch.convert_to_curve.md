{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.convert_to_curve",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.convert_to_curve.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.convert_to_curve.json)

Convert to Curve

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.convert_to_curve.json)

## Native command JSON Schema

Convert to Curve: one path of joined pieces (two or more joined lines, open or a closed loop of three or more, or a line and one arc, elliptical arc, open spline or conic joined to it, in any pick order) replaced by one smooth cubic spline that stays within the tolerance of every piece and joint. An open path keeps its two end points (what attaches to them keeps holding the spline); a closed loop becomes a closed spline, smooth at its join, that still bounds the profile. Constraints and driven dimensions among the pieces go with them. Refused in words, the sketch unchanged, for a fork, pieces that do not join, a fit that misses the tolerance, a projected, fixed, offset, patterned or block piece, another curve on a joint, a constraint tying the path to other geometry, a driving dimension on it, and a later feature that uses its curves, points or a profile it bounds. One undo step. Result: made (the spline), replaced (the pieces in path order), removed\_points, dropped (constraint and dimension ids), closed, tolerance, deviation (mm, both ways), control\_points. Its reference: model\_reference \{"command": "sketch.convert\_to\_curve"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.convert_to_curve" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes | The pieces (c\<n\>), in any order |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` tolerance ` | ` number ` | No | How far the spline may be from the path, mm; default 5 % of the median piece length |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.convert_to_curve",
    "curves": [
      "c1",
      "c2",
      "c3"
    ],
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Convert to Curve: one path of joined pieces (two or more joined lines, open or a closed loop of three or more, or a line and one arc, elliptical arc, open spline or conic joined to it, in any pick order) replaced by one smooth cubic spline that stays within the tolerance of every piece and joint. An open path keeps its two end points (what attaches to them keeps holding the spline); a closed loop becomes a closed spline, smooth at its join, that still bounds the profile. Constraints and driven dimensions among the pieces go with them. Refused in words, the sketch unchanged, for a fork, pieces that do not join, a fit that misses the tolerance, a projected, fixed, offset, patterned or block piece, another curve on a joint, a constraint tying the path to other geometry, a driving dimension on it, and a later feature that uses its curves, points or a profile it bounds. One undo step. Result: made (the spline), replaced (the pieces in path order), removed_points, dropped (constraint and dimension ids), closed, tolerance, deviation (mm, both ways), control_points. Its reference: model_reference {\"command\": \"sketch.convert_to_curve\"}.",
  "examples": [
    {
      "cmd": "sketch.convert_to_curve",
      "curves": [
        "c1",
        "c2",
        "c3"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.convert_to_curve"
    },
    "curves": {
      "description": "The pieces (c<n>), in any order",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "tolerance": {
      "description": "How far the spline may be from the path, mm; default 5 % of the median piece length",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "curves"
  ],
  "title": "sketch.convert_to_curve",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

## Convert to Curve

`sketch.convert_to_curve` replaces one path of joined sketch pieces with
one smooth, editable cubic spline within a tolerance, as one undo step
`Convert to Curve in <sketch>`. The Sketch tab's Modify › Convert to
Curve… runs it on the selected pieces (app/COMMANDS.md).

| Field | Type | Meaning |
|---|---|---|
| `sketch` | feature uid | The sketch. |
| `curves` | curve ids (`c11`, …) | The pieces, in any order: at least two lines (an open chain, or a simple closed loop of three or more), or exactly one line and one arc, elliptical arc, open spline, open fitted spline or conic joined at one end. |
| `tolerance` | mm, optional | How far the spline may be from the path, both ways (the path's samples to the spline and the spline's to the path, along every piece and at the joins). Left out: 5% of the median nonzero piece length (`to_curve::default_tolerance`). Zero or less: "the tolerance must be greater than zero". |

```json
{"cmd": "sketch.convert_to_curve", "sketch": "F1", "curves": ["c11", "c12", "c13"], "tolerance": 0.2}
```

- **The path.** The pieces are ordered by how they join (shared points
  and point-to-point Coincidents), so the pick order does not matter. A
  joint where three or more of the pieces meet ("the pieces fork"), two
  or more separate groups or a single piece is refused, as are circles,
  closed splines and centerlines, two curves neither of which is a line,
  and a mix of construction and normal pieces. A closed loop is lines
  only; it closes at its one joint that something outside the path is
  attached to (two such joints are refused), else at its first joint.
- **The fit.** The pieces are sampled (24 samples a piece, the joints at
  their exact kept positions) and fitted with `point_fit::fit` (open or
  closed ends) to as few control points as the pieces need (a line one,
  an arc one plus one a quarter turn, a spline its control count less
  one; three more for the fit, at most point_fit's maximum). The
  deviation is measured both ways at 48 samples a piece. When it is over
  the tolerance the sketch keeps its pieces and the command fails: "the
  closest smooth curve is X mm off the path, more than the tolerance of
  Y mm: raise the tolerance or convert fewer pieces".
- **What stays.** The path's two end points keep their ids (an open path)
  and so every curve, constraint and dimension attached there; a closed
  spline starts and ends on its kept join point and is tangent-continuous
  there, and its region stays a profile. The spline is construction when
  every piece was.
- **What goes, and the refusals.** The points between the pieces go.
  Nothing changes, with the reason in words, when:
  - another curve meets the path at such a point or uses it;
  - a removed point is fixed or cannot be merged;
  - a constraint ties a piece or a removed point to other geometry ("a
    Parallel constraint ties the path to other geometry: delete it first,
    then convert");
  - a dimension holds a piece: a driving one, or a driven one to other
    geometry ("a dimension holds the path: delete it first, then
    convert");
  - a piece is projected, an offset's source or result, a pattern's
    original or copy, part of a block instance, fixed, a text's path, an
    equation curve or a conic with rhos;
  - a later feature of the timeline uses a profile the path bounds, or one
    of its curves or removed points (a sweep's path, a projection in a
    later sketch): "<feature> uses a profile the path bounds: converting
    the path would break it".

  Constraints and driven dimensions among the pieces themselves (a
  Horizontal on one line, a Coincident at an inner joint) are dropped with
  them and listed in `dropped`.
- **Result.** The editing commands' result plus `made` (`["c<spline>"]`),
  `replaced` (the pieces in path order), `removed_points`, `dropped`,
  `closed`, `tolerance` (the one used), `deviation` (the fit's, at most
  the tolerance) and `control_points`.

Code: `core/sketch/src/to_curve.rs` (`SketchEdit::curve_chain`,
`SketchEdit::convert_to_curve`, `default_tolerance`),
`core/model-api/src/sketch_convert_curve.rs` (the command and the
later-feature check). Tests: `core/sketch/src/to_curve_3633_tests.rs`
(an arc of seven lines in shuffled order, two lines, a line and an arc in
both pick orders, a line and a spline, a closed 12-gon, attached ends,
the fork, joint, disjoint, single-piece, circle, outside-constraint,
dimension, fixed and tolerance refusals);
`core/model-tests/sketch-curves/src/sketch_convert_curve_3633_tests.rs`
(undo and redo, a closed loop extruded, a later extrude's profile and an
outside constraint refused, an attached end kept);
`cli.sketch_convert_curve_reported`
(`tools/cli/sketch-convert-curve-reported-test.py`, the real kernel): the
reported case of MitCad Cloud report #1265, an open path of seven joined
lines rebuilt by `tools/cli/tests/convert_curve_reported_rebuilt.json`
and saved as `seven-line-path-rebuilt.mitcad` (its SHA-256 printed for the
private test files' journal), and, from `cloud-1265/` under
`MITCAD_MITCAD_REPORTED`, the reporter's own design (an open path of seven
joined lines of 32 to 46 mm, a default tolerance of about 1.77 mm), taken
out of the report's archive by content id, and each loose design there:
the path, found from the `sketch` query alone
and given in reverse order, becomes one spline on its two end points
within the default tolerance (measured again both ways by the test),
nothing else in the sketch changes, the spline stays after a save and an
open, and Undo and Redo take it back and again.
