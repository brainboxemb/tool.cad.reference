{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.fillet",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.fillet.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.fillet.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.fillet.json)

## Input JSON Schema

Round one or several corners of a sketch with an arc of one radius, tangent to both curves. The corner is two lines, or a line and an arc, or two arcs, that meet at a point. Two lines that share no end are first brought to where they meet (the nearer end of a line that stops short moves there, and a line that runs past is cut there, losing its shorter piece). Two circles given as \`a\` and \`b\` that cross are cut there alike, each losing its shorter piece, and both crossings are rounded. With several corners the first arc carries the radius dimension and the rest are equal to it. A corner that dimensions or constraints measure to stays as a virtual sharp corner on both curves' extensions. An ellipse's axis line is never a side of a corner. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | The radius: a number in mm or a length expression, above 0. |  |
| ` a ` | ` string ` | No | One of the two curves that meet at the corner (used when \`point\` is not text). Two lines that share no end are first brought to where they meet. |  |
| ` at ` | [` Point2 `](#input-json-schema-type-point2) | No | Pick on a circle: the side retained when rounding it with a line. |  |
| ` b ` | ` string ` | No | The other curve of the corner (see \`a\`). |  |
| ` end ` | ` string \| null ` | No | For two parallel lines \`a\` and \`b\` that share no end: which end the half circle that joins them closes, \`start\` (default) or \`end\`, along line \`a\`'s direction. |  |
| ` point ` | ` string \| null ` | No | A corner's point reference (\`l1.end\`): the point two curves share. Used when \`points\` is not a list; it takes the place of \`a\` and \`b\` when it is text. |  |
| ` points ` | ` array \| null ` | No | Several corners in one go, 1 to 500, all cut alike: each a point reference or \`\{a, b\}\` (an object with \`point\`, \`a\` or \`b\`). When it is a list, \`point\`, \`a\` and \`b\` are not used. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` points `

- ` Array item ` — [` SketchCorner `](#input-json-schema-type-sketchcorner)

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchCorner

` string ` \| ` object ` \| ` object `

A corner: its point's reference ("l1.end"), or \{"point"\}, or \{"a", "b"\}, the two curves that meet there.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` point ` — ` string ` (required in this object)
- ` anyOf 3 ` — ` object `
    - ` a ` — ` string ` (required in this object)
    - ` b ` — ` string ` (required in this object)

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    },
    "SketchCorner": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "properties": {
            "point": {
              "type": "string"
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        },
        {
          "properties": {
            "a": {
              "type": "string"
            },
            "b": {
              "type": "string"
            }
          },
          "required": [
            "a",
            "b"
          ],
          "type": "object"
        }
      ],
      "description": "A corner: its point's reference (\"l1.end\"), or {\"point\"}, or {\"a\", \"b\"}, the two curves that meet there."
    },
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "point"
      ]
    },
    {
      "required": [
        "a",
        "b"
      ]
    },
    {
      "required": [
        "points"
      ]
    }
  ],
  "description": "Round one or several corners of a sketch with an arc of one radius, tangent to both curves.\nThe corner is two lines, or a line and an arc, or two arcs, that meet at a point. Two lines\nthat share no end are first brought to where they meet (the nearer end of a line that stops\nshort moves there, and a line that runs past is cut there, losing its shorter piece). Two\ncircles given as `a` and `b` that cross are cut there alike, each losing its shorter piece,\nand both crossings are rounded. With several corners the first arc carries the radius\ndimension and the rest are equal to it. A corner that dimensions or constraints measure to\nstays as a virtual sharp corner on both curves' extensions. An ellipse's axis line is never a\nside of a corner. One undo step.",
  "properties": {
    "a": {
      "description": "One of the two curves that meet at the corner (used when `point` is not text). Two lines\nthat share no end are first brought to where they meet.",
      "type": "string"
    },
    "at": {
      "$ref": "#/$defs/Point2",
      "description": "Pick on a circle: the side retained when rounding it with a line."
    },
    "b": {
      "description": "The other curve of the corner (see `a`).",
      "type": "string"
    },
    "end": {
      "description": "For two parallel lines `a` and `b` that share no end: which end the half circle that joins\nthem closes, `start` (default) or `end`, along line `a`'s direction.",
      "type": [
        "string",
        "null"
      ]
    },
    "point": {
      "description": "A corner's point reference (`l1.end`): the point two curves share. Used when `points` is\nnot a list; it takes the place of `a` and `b` when it is text.",
      "type": [
        "string",
        "null"
      ]
    },
    "points": {
      "description": "Several corners in one go, 1 to 500, all cut alike: each a point reference or `{a, b}`\n(an object with `point`, `a` or `b`). When it is a list, `point`, `a` and `b` are not\nused.",
      "items": {
        "$ref": "#/$defs/SketchCorner"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "radius": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The radius: a number in mm or a length expression, above 0."
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch (default: the one being edited)."
    }
  },
  "required": [
    "radius"
  ],
  "title": "FilletParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.fillet\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The constraints added: the tangencies, and the radius dimension on the first arc with the others equal to it. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The arcs made, one per corner, in order. |  |
| ` moved_to_virtual_corner ` | ` array ` of (` string `) | Yes | The constraints and dimensions that moved to a virtual corner. |  |
| ` param ` | ` string \| null ` | Yes | The parameter that holds the radius. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` virtual_corners ` | ` array ` of (` string `) | Yes | The points of corners kept as virtual sharp corners. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` expression ` | ` string \| null ` | No | A sheet sketch keeps its radius expression without making a model parameter. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` offset_released ` | ` array ` of (` string `) | No | The offsets whose corners were cut, released into ordinary curves: their curve ids. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` released ` | ` array<any> ` | No | The constraints the sketch had on those lines that went with them, as \`\{id, kind\}\`. Left out when none did. |  |
| ` used_up_lines ` | ` array ` of ([` UsedUpLine `](#output-json-schema-type-usedupline)) | No | The lines whose whole length the radius needed: they were removed, and a smaller radius later does not bring them back. Left out when every line kept a part. |  |
| ` warning ` | ` string \| null ` | No | Says which lines were removed and what that means for a later radius. Left out when none was. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` moved_to_virtual_corner `

- ` Array item ` — ` string `

### Structure: ` offset_released `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` released `

- ` Array item ` — ` any `

### Structure: ` used_up_lines `

- ` Array item ` — [` UsedUpLine `](#output-json-schema-type-usedupline)

### Structure: ` virtual_corners `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Created

` object `

What a command added to its sketch: the ids that the sketch has now and did not before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | Constraint ids, dimensions not among them. |  |
| ` curves ` | ` array ` of (` string `) | Yes | Curve ids. |  |
| ` dimensions ` | ` array ` of (` string `) | Yes | Dimension ids. |  |
| ` points ` | ` array ` of (` string `) | Yes | Point ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` wires ` | ` array ` of (` string `) | No | The ids of 3D curves, when the command made any. |  |


#### Output JSON Schema type UsedUpLine

` object `

A line a sketch fillet used up: its radius needed the line's whole length, so no stub was left and the line was removed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` line ` | ` string ` | Yes | The line that was removed. |  |
| ` construction ` | ` string \| null ` | No | The construction line left where it was, which the arc stays tangent to. Constraints that set the line's direction or held a point on it are now on this one; those holding points are in \`released\` instead when they would stop the sketch from solving or move its geometry. Left out when the arc runs on into a curve that was already tangent to the line at its far end: every constraint left on the line then goes. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Created": {
      "description": "What a command added to its sketch: the ids that the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "UsedUpLine": {
      "description": "A line a sketch fillet used up: its radius needed the line's whole length, so no stub was\nleft and the line was removed.",
      "properties": {
        "construction": {
          "description": "The construction line left where it was, which the arc stays tangent to. Constraints that\nset the line's direction or held a point on it are now on this one; those holding points\nare in `released` instead when they would stop the sketch from solving or move its geometry.\nLeft out when the arc runs on into a curve that was already tangent to the line at its far\nend: every constraint left on the line then goes.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "line": {
          "description": "The line that was removed.",
          "type": "string"
        }
      },
      "required": [
        "line"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.fillet` returns.",
  "properties": {
    "constraints": {
      "description": "The constraints added: the tangencies, and the radius dimension on the first arc with the\nothers equal to it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created": {
      "anyOf": [
        {
          "$ref": "#/$defs/Created"
        },
        {
          "type": "null"
        }
      ],
      "description": "Everything the call added to the sketch: `{points, curves, constraints, dimensions}`."
    },
    "curves": {
      "description": "The arcs made, one per corner, in order.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "expression": {
      "description": "A sheet sketch keeps its radius expression without making a model parameter.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "moved_to_virtual_corner": {
      "description": "The constraints and dimensions that moved to a virtual corner.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "offset_released": {
      "description": "The offsets whose corners were cut, released into ordinary curves: their curve ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param": {
      "description": "The parameter that holds the radius.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "released": {
      "description": "The constraints the sketch had on those lines that went with them, as `{id, kind}`. Left\nout when none did.",
      "items": true,
      "type": "array"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    },
    "used_up_lines": {
      "description": "The lines whose whole length the radius needed: they were removed, and a smaller radius\nlater does not bring them back. Left out when every line kept a part.",
      "items": {
        "$ref": "#/$defs/UsedUpLine"
      },
      "type": "array"
    },
    "virtual_corners": {
      "description": "The points of corners kept as virtual sharp corners.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warning": {
      "description": "Says which lines were removed and what that means for a later radius. Left out when none was.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "curves",
    "constraints",
    "param",
    "virtual_corners",
    "moved_to_virtual_corner",
    "sketch"
  ],
  "title": "FilletResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
point: corner shared by two curves ("l1.end") | points: [corners] (all rounded alike: one radius, the rest equal; a corner is a point reference or {a, b}, the two curves meeting there) | a, b: two curves meeting at a corner: lines, arcs, conics and open control point splines (two lines that share no end are first brought to where they meet: the nearer end of a line that stops short moves there, and a line that runs past is cut there, losing its shorter piece; two whole circles that cross are cut there alike, each losing its shorter piece, and both crossings are rounded); at?: [x,y] on the circle chooses the side kept when rounding a circle with a line; tangent lines and circle with arc are refused; radius: expr (two parallel lines `a`, `b` that share no end are joined by a half circle instead, alone and not in `points`: its radius is half their spacing, so `radius` is only checked and otherwise ignored; `end`: "start" (default) or "end" picks which end of line `a`'s direction it closes, and both lines are cut back to its ends; lines that do not overlap are refused, and lines on one line are refused as parallel). A radius that needs a line's whole length removes the line (`used_up_lines`: each with the `construction` line left in its place, if any, which now holds the points held on the line unless that would stop the sketch from solving or move it; `released`: the constraints that went with it, as {id, kind}; `warning`), and a smaller radius later does not bring it back. A corner that dimensions or constraints measure to stays as a virtual sharp corner on both curves' extensions (`virtual_corners`; the moved ones in `moved_to_virtual_corner`). A conic or control point spline side is cut back exactly to the tangent point and keeps its id (a conic's apex point moves with it; a spline keeps its degree and its knots past the cut, which becomes a knot). Refused: such a corner where it would have to stay as a virtual sharp corner (measured to, or a third curve ends there), a constraint on the cut curve other than a tangency at its far end, a held conic apex or a held spline control point that the cut moves, and a fit point spline (not supported yet). An ellipse's axis line is never a side of a corner (also for the chamfers). A corner of an offset's lines and arcs first releases that offset (also for the chamfers): its curves keep following their sources at the offset's distance, held by dimensions that keep its parameter, and an outer end whose point another curve shares stays straight across from its source's end, held by the line between the two or else by a new construction line (except at the corner being cut, and the ends of an offset made with `free_ends`) (`offset_released`: curve ids) In a 3D sketch, `a` and `b` (alone or as `points` entries) may be two drawn 3D lines that share an end point, for a tube bend: both are shortened and a 3D arc in their plane joins them, tangent to both, its radius a dimension with a parameter of its own; what held the sharp corner holds a 3D point kept there on both lines (`virtual_corners`). Refused there, with the reason: lines that share no end point or lie in one straight line, a radius that needs a whole line, 3D arcs, 3D splines and linked curves, and 3D corners mixed with planar ones; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_fillet",
  "id": "sketch.fillet",
  "label": "Fillet",
  "panel": "MODIFY",
  "params": "point: corner shared by two curves (\"l1.end\") | points: [corners] (all rounded alike: one radius, the rest equal; a corner is a point reference or {a, b}, the two curves meeting there) | a, b: two curves meeting at a corner: lines, arcs, conics and open control point splines (two lines that share no end are first brought to where they meet: the nearer end of a line that stops short moves there, and a line that runs past is cut there, losing its shorter piece; two whole circles that cross are cut there alike, each losing its shorter piece, and both crossings are rounded); at?: [x,y] on the circle chooses the side kept when rounding a circle with a line; tangent lines and circle with arc are refused; radius: expr (two parallel lines `a`, `b` that share no end are joined by a half circle instead, alone and not in `points`: its radius is half their spacing, so `radius` is only checked and otherwise ignored; `end`: \"start\" (default) or \"end\" picks which end of line `a`'s direction it closes, and both lines are cut back to its ends; lines that do not overlap are refused, and lines on one line are refused as parallel). A radius that needs a line's whole length removes the line (`used_up_lines`: each with the `construction` line left in its place, if any, which now holds the points held on the line unless that would stop the sketch from solving or move it; `released`: the constraints that went with it, as {id, kind}; `warning`), and a smaller radius later does not bring it back. A corner that dimensions or constraints measure to stays as a virtual sharp corner on both curves' extensions (`virtual_corners`; the moved ones in `moved_to_virtual_corner`). A conic or control point spline side is cut back exactly to the tangent point and keeps its id (a conic's apex point moves with it; a spline keeps its degree and its knots past the cut, which becomes a knot). Refused: such a corner where it would have to stay as a virtual sharp corner (measured to, or a third curve ends there), a constraint on the cut curve other than a tangency at its far end, a held conic apex or a held spline control point that the cut moves, and a fit point spline (not supported yet). An ellipse's axis line is never a side of a corner (also for the chamfers). A corner of an offset's lines and arcs first releases that offset (also for the chamfers): its curves keep following their sources at the offset's distance, held by dimensions that keep its parameter, and an outer end whose point another curve shares stays straight across from its source's end, held by the line between the two or else by a new construction line (except at the corner being cut, and the ends of an offset made with `free_ends`) (`offset_released`: curve ids) In a 3D sketch, `a` and `b` (alone or as `points` entries) may be two drawn 3D lines that share an end point, for a tube bend: both are shortened and a 3D arc in their plane joins them, tangent to both, its radius a dimension with a parameter of its own; what held the sharp corner holds a 3D point kept there on both lines (`virtual_corners`). Refused there, with the reason: lines that share no end point or lie in one straight line, a radius that needs a whole line, 3D arcs, 3D splines and linked curves, and 3D corners mixed with planar ones; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": false,
      "label": "Fillet",
      "tab": "Sketch"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
