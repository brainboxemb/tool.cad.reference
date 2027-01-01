{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.convert_to_curve",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.convert_to_curve.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.convert_to_curve.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.convert_to_curve.json)

## Native command JSON Schema

Convert to Curve: one path of two or more joined pieces (lines, arcs, elliptical arcs, open splines and conics in any mix, in any pick order; an open path or a simple closed loop) replaced by one smooth cubic spline that stays within the tolerance of every piece and joint. An open path keeps its two end points (what attaches to them keeps holding the spline); a closed loop becomes a closed spline, smooth at its join, that still bounds the profile. Constraints and driven dimensions among the pieces go with them. keep\_originals keeps the pieces as construction geometry with their constraints and dimensions (a one-time fit). max\_control\_points (4 to 60) replaces the automatic budget. keep\_corners (open paths) splits the path where it turns by more than corner\_angle (degrees, default 30): each stretch of two or more pieces becomes its own spline, a single piece stays. endpoint\_conditions sets position or tangent at the path's end points; tangent is the default where the end piece is Tangent or Smooth to an outside curve, and such a Tangent moves to the spline. Refused in words, the sketch unchanged, for a fork, pieces that do not join, a circle or closed spline, a fit that misses the tolerance, a projected, fixed, offset, patterned or block piece, and a later feature that uses its curves, points or a profile it bounds; without keep\_originals also another curve on a joint, a constraint tying the path to other geometry and a driving dimension on it. One undo step. Result: made (the splines), replaced (the pieces converted, in path order), removed\_points, dropped (constraint and dimension ids), moved (Tangent relations now on a spline), closed, kept\_originals, tolerance, deviation (mm, both ways, the largest), control\_points (the most), end\_conditions, stretches (per stretch: pieces, spline, deviation, control\_points, or unchanged). Its reference: model\_reference \{"command": "sketch.convert\_to\_curve"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.convert_to_curve" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes | The pieces (c\<n\>), in any order |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` corner_angle ` | ` number ` | No | Keep Sharp Corners' angle in degrees, 0 to 180; default 30 |  |
| ` endpoint_conditions ` | ` array ` of (` object `) | No | End conditions at the path's end points |  |
| ` keep_corners ` | ` boolean ` | No | Keep joins that turn by more than corner\_angle sharp (open paths) | default: ` false ` |
| ` keep_originals ` | ` boolean ` | No | Keep the pieces as construction geometry | default: ` false ` |
| ` linked ` | ` boolean ` | No | With keep\_originals: the splines follow the kept pieces, fitted again after each change of them, as a record (k\<n\>, the result's fit) that sketch.edit\_convert\_to\_curve changes (mitcad#4153) | default: ` false ` |
| ` max_control_points ` | ` number ` | No | The most control points a spline may have, a whole number from 4 to 60; default the pieces' need plus three |  |
| ` tolerance ` | ` number ` | No | How far the spline may be from the path, mm; default 5 % of the median piece length |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` endpoint_conditions `

- ` Array item ` — ` object `
    - ` condition ` — ` string ` (required in this object): enum: ` ["position", "tangent"] `
    - ` point ` — ` string ` (required in this object): An end point of the path (p\<n\>)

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
  },
  {
    "cmd": "sketch.convert_to_curve",
    "curves": [
      "c1",
      "c2"
    ],
    "keep_originals": true,
    "max_control_points": 12,
    "sketch": "F1"
  },
  {
    "cmd": "sketch.convert_to_curve",
    "curves": [
      "c1",
      "c2",
      "c3"
    ],
    "keep_originals": true,
    "linked": true,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Convert to Curve: one path of two or more joined pieces (lines, arcs, elliptical arcs, open splines and conics in any mix, in any pick order; an open path or a simple closed loop) replaced by one smooth cubic spline that stays within the tolerance of every piece and joint. An open path keeps its two end points (what attaches to them keeps holding the spline); a closed loop becomes a closed spline, smooth at its join, that still bounds the profile. Constraints and driven dimensions among the pieces go with them. keep_originals keeps the pieces as construction geometry with their constraints and dimensions (a one-time fit). max_control_points (4 to 60) replaces the automatic budget. keep_corners (open paths) splits the path where it turns by more than corner_angle (degrees, default 30): each stretch of two or more pieces becomes its own spline, a single piece stays. endpoint_conditions sets position or tangent at the path's end points; tangent is the default where the end piece is Tangent or Smooth to an outside curve, and such a Tangent moves to the spline. Refused in words, the sketch unchanged, for a fork, pieces that do not join, a circle or closed spline, a fit that misses the tolerance, a projected, fixed, offset, patterned or block piece, and a later feature that uses its curves, points or a profile it bounds; without keep_originals also another curve on a joint, a constraint tying the path to other geometry and a driving dimension on it. One undo step. Result: made (the splines), replaced (the pieces converted, in path order), removed_points, dropped (constraint and dimension ids), moved (Tangent relations now on a spline), closed, kept_originals, tolerance, deviation (mm, both ways, the largest), control_points (the most), end_conditions, stretches (per stretch: pieces, spline, deviation, control_points, or unchanged). Its reference: model_reference {\"command\": \"sketch.convert_to_curve\"}.",
  "examples": [
    {
      "cmd": "sketch.convert_to_curve",
      "curves": [
        "c1",
        "c2",
        "c3"
      ],
      "sketch": "F1"
    },
    {
      "cmd": "sketch.convert_to_curve",
      "curves": [
        "c1",
        "c2"
      ],
      "keep_originals": true,
      "max_control_points": 12,
      "sketch": "F1"
    },
    {
      "cmd": "sketch.convert_to_curve",
      "curves": [
        "c1",
        "c2",
        "c3"
      ],
      "keep_originals": true,
      "linked": true,
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.convert_to_curve"
    },
    "corner_angle": {
      "description": "Keep Sharp Corners' angle in degrees, 0 to 180; default 30",
      "type": "number"
    },
    "curves": {
      "description": "The pieces (c<n>), in any order",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "endpoint_conditions": {
      "description": "End conditions at the path's end points",
      "items": {
        "properties": {
          "condition": {
            "enum": [
              "position",
              "tangent"
            ],
            "type": "string"
          },
          "point": {
            "description": "An end point of the path (p<n>)",
            "type": "string"
          }
        },
        "required": [
          "point",
          "condition"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "keep_corners": {
      "default": false,
      "description": "Keep joins that turn by more than corner_angle sharp (open paths)",
      "type": "boolean"
    },
    "keep_originals": {
      "default": false,
      "description": "Keep the pieces as construction geometry",
      "type": "boolean"
    },
    "linked": {
      "default": false,
      "description": "With keep_originals: the splines follow the kept pieces, fitted again after each change of them, as a record (k<n>, the result's fit) that sketch.edit_convert_to_curve changes (mitcad#4153)",
      "type": "boolean"
    },
    "max_control_points": {
      "description": "The most control points a spline may have, a whole number from 4 to 60; default the pieces' need plus three",
      "type": "number"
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.convert_to_curve` | `curves` (two or more joined pieces, any order), `tolerance` (mm, default 5 % of the median nonzero piece length), `keep_originals` (default false), `linked` (default false; needs `keep_originals`), `max_control_points` (a whole number 4–60), `keep_corners` (default false), `corner_angle` (degrees 0–180, default 30), `endpoint_conditions` (`[{"point", "condition": "position" or "tangent"}]`) | Convert to Curve: one open path or simple closed loop of lines, arcs, elliptical arcs, open splines and conics replaced by (or, with Keep Originals, drawn beside) smooth cubic splines within the tolerance; refused with nothing changed when the path forks or does not join, a piece is kept or computed by something else, or the fit misses the tolerance; the editing commands' fields, `made`, `replaced`, `removed_points`, `dropped`, `moved`, `closed`, `tolerance`, `deviation`, `control_points`, `kept_originals`, `end_conditions`, `stretches` and `fit` (the linked record, else null); undo step `Convert to Curve in <sketch>`; see [Convert to Curve](#convert-to-curve) |

### Sketch commands > Convert to Curve

`sketch.convert_to_curve` replaces one path of joined sketch pieces with
smooth, editable cubic splines within a tolerance, as one undo step
`Convert to Curve in <sketch>`. The Sketch tab's Modify › Convert to
Curve… runs it on the selected pieces (app/COMMANDS.md). Its fields in
short: its row above; in full:

| Field | Type | Meaning |
|---|---|---|
| `sketch` | feature uid | The sketch. |
| `curves` | curve ids (`c11`, …) | The pieces, in any order: two or more joined lines, arcs, elliptical arcs, open splines (by control points or fitted) and conics in any mix, one open path or one simple closed loop. |
| `tolerance` | mm, optional | How far the spline may be from the path, both ways (the path's samples to the spline and the spline's to the path, along every piece and at the joins). Left out: 5 % of the median nonzero piece length (`to_curve::default_tolerance`), worked out once from all pieces. Zero or less: "the tolerance must be greater than zero". |
| `keep_originals` | bool, default false | Keep Originals: the pieces stay, as construction geometry, with their points, constraints and dimensions. |
| `linked` | bool, default false | The splines follow their original pieces ([Linked and edited Convert to Curve](#linked-and-edited-convert-to-curve)); needs `keep_originals`. |
| `max_control_points` | whole number 4–60, optional | Maximum Control Points: replaces the automatic budget, also to raise it. 3, 61 or 4.5: "Maximum Control Points must be a whole number from 4 to 60". |
| `keep_corners` | bool, default false | Keep Sharp Corners (open paths): a join where the pieces' one-sided directions turn by more than `corner_angle` (+1e-9 rad) stays a corner. |
| `corner_angle` | degrees 0–180, default 30 | The corner angle. |
| `endpoint_conditions` | `[{"point": "p<n>", "condition": "position" \| "tangent"}]`, optional | At the path's end points: Position (on the point) or Tangent (on the point, in the end piece's own direction there, its length free). A point that is not an end, an end named twice, a closed loop or another word is refused. |

```json
{"cmd": "sketch.convert_to_curve", "sketch": "F1", "curves": ["c11", "c12", "c13"], "tolerance": 0.2}
{"cmd": "sketch.convert_to_curve", "sketch": "F1", "curves": ["c4", "c5"],
 "keep_originals": true, "max_control_points": 12,
 "endpoint_conditions": [{"point": "p1", "condition": "tangent"}]}
```

- **The path.** The pieces are ordered by how they join (shared points
  and point-to-point Coincidents), so the pick order does not matter. A
  closed loop of lines needs three or more; a closed loop with arcs (a
  slot) is fitted as a closed spline by the closed fit. An open path
  keeps its two end points; a closed loop closes at its one joint that
  something outside the path is attached to (two such joints are
  refused, unless Keep Originals), else at its first joint. Refused: a
  single piece ("pick at least two joined pieces of a path to convert"),
  a joint where three or more of the pieces meet ("the pieces fork:
  Convert to Curve takes one path without branches"), pieces that do not
  join into one path, circles, ellipses, closed splines and centerlines
  ("Convert to Curve takes joined lines, arcs, elliptical arcs, open
  splines and conics"), and a mix of construction and ordinary pieces.

- **Pieces kept or computed by something else**, refused with the reason
  in words: a piece that is projected (use Convert to Unlinked Sketch
  Geometry first), the source or a result of an offset, a pattern's
  original or copy, part of a block instance (Explode Block first),
  fixed, a text's path, an equation curve, a conic whose Rho follows a
  parameter, or a spline that follows its original pieces (unlink it
  first).

- **The fit.** The pieces are sampled (24 samples a piece, the joints at
  their exact kept positions) and fitted with `point_fit::fit` (open or
  closed ends) to as few control points as the budget allows: without
  Maximum Control Points, what the pieces need (a line one, an arc or an
  elliptical arc one plus one a quarter turn, a spline its control count
  less one, at least two) plus three, at most 60 (`to_curve::fit_budget`);
  a closed fit starts with fewer than its three spans when the budget
  leaves no room. The deviation is measured both ways at 48 samples a
  piece. Over the tolerance, the sketch keeps its pieces and the command
  fails: "the closest smooth curve is X mm off the path, more than the
  tolerance of Y mm: raise the tolerance or convert fewer pieces" (with
  Maximum Control Points: "the closest smooth curve with at most N
  control points is X mm off the path, more than the tolerance of Y mm:
  raise the tolerance or Maximum Control Points").

- **End conditions.** At each end, by default Tangent where the end piece
  has a Tangent or Smooth relation there to a curve outside the path (at
  that end point, or without `at` on a curve that uses it), else
  Position. Without Keep Originals such a Tangent relation moves to the
  spline (its piece replaced by the spline, listed in `moved`); with
  Position there it is refused as a tie ("a Tangent constraint at an end
  of the path ties it to other geometry: make that end Tangent or delete
  the constraint, then convert"), and a Smooth relation on an end piece
  that goes is refused either way. With Keep Originals the relations
  stay on the originals. The fit (`point_fit::fit_with`, `EndTangents`)
  puts the second control point on the end piece's direction from the
  end point (the last but one against it), at the distance that fits
  best; a fit that would turn the direction back is refused ("no smooth
  curve keeps the direction of the path at its ends within the
  tolerance"). A closed loop takes no end conditions ("a closed loop has
  no ends to give end conditions to").

- **Keep Sharp Corners.** The path is split at its corners
  (`to_curve::corner_stretches`); each stretch of two or more pieces
  becomes its own spline on the corner points, leaving and arriving in
  its own end pieces' one-sided directions there; a one-piece stretch
  stays as it is, with its constraints. The Auto tolerance is worked out
  once from all pieces, the budget per stretch. All or nothing: one
  stretch that misses the tolerance keeps the whole path. A closed loop
  with it is refused ("Keep Sharp Corners takes an open path: turn it
  off to convert a closed loop"); a path whose every join is a corner
  says there is nothing to convert. Constraints between a converted
  piece and a piece left as it is go with the converted piece.

- **What stays and what goes** (without Keep Originals). The path's two
  end points keep their ids (an open path) and so every curve, constraint
  and dimension attached there; a closed spline starts and ends on its
  kept join point and is tangent-continuous there, and its region stays a
  profile. The spline is construction when every piece was. The points
  between the pieces go. Nothing changes, with the reason in words,
  when:
  - another curve meets the path at such a point or uses it;
  - a removed point is fixed or cannot be merged;
  - a constraint ties a piece or a removed point to other geometry ("a
    constraint ties the path to other geometry: delete it first, then
    convert");
  - a dimension holds a piece: a driving one, or a driven one to other
    geometry ("a dimension holds the path: delete it first, then
    convert").

### Sketch commands > Linked and edited Convert to Curve

`sketch.convert_to_curve` with `linked` (and `keep_originals`, else
"Linked needs Keep Originals: …", nothing changed) makes splines that
follow their original pieces. The pieces are refused as for any
conversion, and so is a spline that already follows its pieces ("a piece
of the path is a spline that follows its original pieces: unlink it
first"). The result's `fit` is the record's id (`k<n>`, sharing the
numbers of constraints).
