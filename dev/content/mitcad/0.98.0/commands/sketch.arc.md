{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sketch.arc",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/sketch.arc.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/sketch.arc.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/sketch.arc.json)

## Native command JSON Schema

An arc, counter-clockwise unless clockwise. Result: made (the arc), inputs (the point at each point input as written; center mode: end is the arc's end point). Its reference: model\_reference \{"command": "sketch.arc"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.arc" ` | Yes |  |  |
| ` mode ` | ` string ` | Yes | three\_point (start, through, end), center (center, start, end, clockwise), tangent (from, end, curve) or normal (from, end, toward, curve) | enum: ` ["three_point", "center", "tangent", "normal"] ` |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | No | center: its center: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` clockwise ` | ` boolean ` | No | center: clockwise | default: ` false ` |
| ` construction ` | ` boolean ` | No | A construction arc | default: ` false ` |
| ` curve ` | ` string ` | No | tangent, normal: the curve it continues at from (c\<n\>); default: of the curves ending there, the one leaving nearest the way to end |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` end ` | ` string ` \| ` array ` of (` number \| string `) | No | Its end; center mode: the direction of the end, a position \[x, y\] of numbers: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` from ` | ` string ` \| ` array ` of (` number `) | No | tangent, normal: the end point of a curve it continues; tangent with curve: also a point or a position partway along that line, arc, circle or ellipse, held on it (normal: a point id only): an existing point "p\<n\>", or \[x, y\] in mm (numbers: it is read once and cannot follow parameters) |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` start ` | ` string ` \| ` array ` of (` number \| string `) | No | Its start: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` through ` | ` string ` \| ` array ` of (` number \| string `) | No | three\_point: a point it passes; a position makes no point (numbers only), an existing point is held on it: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` toward ` | ` array ` of (` number `) | No | normal: the side the arc leaves to: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Structure: ` end `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` from `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` start `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` through `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` toward `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.arc",
    "end": [
      10,
      0
    ],
    "mode": "three_point",
    "sketch": "F1",
    "start": [
      0,
      0
    ],
    "through": [
      5,
      5
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "An arc, counter-clockwise unless clockwise. Result: made (the arc), inputs (the point at each point input as written; center mode: end is the arc's end point). Its reference: model_reference {\"command\": \"sketch.arc\"}.",
  "examples": [
    {
      "cmd": "sketch.arc",
      "end": [
        10,
        0
      ],
      "mode": "three_point",
      "sketch": "F1",
      "start": [
        0,
        0
      ],
      "through": [
        5,
        5
      ]
    }
  ],
  "oneOf": [
    {
      "required": [
        "sketch"
      ]
    },
    {
      "required": [
        "drawing_sketch"
      ]
    }
  ],
  "properties": {
    "center": {
      "description": "center: its center: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "clockwise": {
      "default": false,
      "description": "center: clockwise",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.arc"
    },
    "construction": {
      "default": false,
      "description": "A construction arc",
      "type": "boolean"
    },
    "curve": {
      "description": "tangent, normal: the curve it continues at from (c<n>); default: of the curves ending there, the one leaving nearest the way to end",
      "type": "string"
    },
    "drawing_sketch": {
      "additionalProperties": false,
      "description": "In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing_sketch, not both",
      "properties": {
        "drawing": {
          "description": "The drawing by uid or name",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch's number in the view (the add_drawing_sketch result's sketch)",
          "minimum": 1,
          "type": "integer"
        },
        "view": {
          "description": "The view's number on the drawing",
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "drawing",
        "view",
        "sketch"
      ],
      "type": "object"
    },
    "end": {
      "description": "Its end; center mode: the direction of the end, a position [x, y] of numbers: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "from": {
      "description": "tangent, normal: the end point of a curve it continues; tangent with curve: also a point or a position partway along that line, arc, circle or ellipse, held on it (normal: a point id only): an existing point \"p<n>\", or [x, y] in mm (numbers: it is read once and cannot follow parameters)",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "mode": {
      "description": "three_point (start, through, end), center (center, start, end, clockwise), tangent (from, end, curve) or normal (from, end, toward, curve)",
      "enum": [
        "three_point",
        "center",
        "tangent",
        "normal"
      ],
      "type": "string"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "start": {
      "description": "Its start: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "through": {
      "description": "three_point: a point it passes; a position makes no point (numbers only), an existing point is held on it: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "toward": {
      "description": "normal: the side the arc leaves to: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "mode"
  ],
  "title": "sketch.arc",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.arc` | `mode`: `three_point` (`start`, `through`, `end`), `center` (`center`, `start`, `end`: the direction of the end, a position [x, y] only, `clockwise`; the result's `inputs.end` is the arc's end point on that side, the end as written also for a clockwise arc), `tangent` (`from`: an end point of a curve, or with `curve` a point or a position [x, y] partway along that line, arc, circle or ellipse, see [Tangent arcs from partway along a curve](#tangent-arcs-from-partway-along-a-curve); `end`), `normal` (`from`: an end point of a line or a circular arc, `end`; `toward` (optional, a position [x, y]): the side the arc leaves toward, else the side `end` is on; see [Midpoint lines and normal arcs](#midpoint-lines-and-normal-arcs)); `curve` (optional, `tangent` and `normal`): the curve ending at `from` that the arc continues, by default the one leaving `from` nearest the way to `end` (see [Tangent arcs from a point where curves meet](#tangent-arcs-from-a-point-where-curves-meet)); `construction`; the other points are point inputs: `start` and `end` are the arc's ends, `center` its centre point, and an existing point as `through` is held on the arc with a `coincident` | `tangent` adds a tangent constraint; `normal` leaves `from` square to its curve: it holds the arc's centre on the line with a `coincident`, or adds a construction line from the circular arc's centre to `from` that the new arc is tangent to; refused from a spline or an ellipse and for an `end` straight across from `from` |

## References between the entries of a command array

A plate w × h (60 × 40) with its bottom left corner at the origin, a top
side that sags 10 mm inwards (a clockwise arc of radius 50), fully
constrained, extruded by t, in one array; changing w or h afterwards
moves the corners they drive ([Point coordinates as
expressions](#point-coordinates-as-expressions)):

```json
[{"cmd": "add_parameter", "name": "w", "value": 60},
 {"cmd": "add_parameter", "name": "h", "value": 40},
 {"cmd": "add_parameter", "name": "t", "value": 5},
 {"cmd": "sketch.create", "as": "sk"},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l1",
  "start": ["0", "0"], "end": ["w", 0]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l2",
  "start": {"ref": "l1.end"}, "end": ["w", "h"]},
 {"cmd": "sketch.arc", "sketch": {"ref": "sk.uid"}, "as": "a1", "mode": "three_point",
  "start": {"ref": "l2.end"}, "through": [30, 30], "end": [0, "h"]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l3",
  "start": {"ref": "a1.end"}, "end": {"ref": "l1.start"}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "horizontal", "line": {"ref": "l1.made.0"}}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "vertical", "line": {"ref": "l3.made.0"}}},
 {"cmd": "sketch.add_dimension", "sketch": {"ref": "sk.uid"},
  "dimension": {"type": "radius", "curve": {"ref": "a1.made.0"}}},
 {"cmd": "add_feature", "as": "body",
  "def": {"type": "extrude", "profiles": [{"sketch": {"ref": "sk.uid"}, "point": [30, 10]}],
          "extent": {"type": "distance", "distance": "t"}, "operation": "new_body"}}]
```

The arc's `end` is written before `l3` exists, so `l3` starts at
`{"ref": "a1.end"}`, the point at (0, h), although the arc is stored from
there to (w, h); `l3` closes the outline on `{"ref": "l1.start"}`. The
dimension's result has `"status": {"dof": 0, …}`.

## Point coordinates as expressions

A coordinate of a new point of a drawing command is a number or a text:
`sketch.add_point`'s `at`, and the point inputs of `sketch.add_line`,
`sketch.rectangle`, `sketch.circle`, `sketch.arc`, `sketch.polygon`,
`sketch.slot`, `sketch.ellipse` and `sketch.spline`.

### Sketch commands > Midpoint lines and normal arcs

**Normal arc.** `sketch.arc` with `"mode": "normal"` leaves the end point
`from` of a line or a circular arc square to it (where `tangent` leaves
along it), toward the side of the curve that `end` is on. Its centre lies
on the line (a `coincident` of the centre point on the line, the
infinite line), or, from an arc, on that arc's tangent at `from` (a
construction line from the arc's centre to `from`, and a `tangent` of the
new arc to it). The end may not lie straight across from `from` (the arc
would be a line); from a spline or an ellipse the mode is refused.

```json
{"cmd": "sketch.arc", "sketch": "F1", "mode": "normal", "from": "p3", "end": [15, 5]}
```

An arc that sweeps 180 degrees or more ends behind the curve, on the
other side than it leaves toward: `toward`, a position [x, y], gives the
side it leaves toward instead of `end` (the Line tool passes its cursor's
side). From `p3` at (10, 0) at the end of a line along +x, this arc
leaves upward and sweeps 270 degrees round the centre (20, 0) to
(20, -10):

```json
{"cmd": "sketch.arc", "sketch": "F1", "mode": "normal", "from": "p3", "end": [20, -10], "toward": [10, 5]}
```

The sketch Line tool draws both kinds of arc by a drag from a chain's end
or from the end of a line or an arc, and the Midpoint Line tool draws the
midpoint line (`app/COMMANDS-2.md`, "The line tool's arcs and Midpoint
Line").

## Tangent arcs from a point where curves meet

`sketch.arc` with `"mode": "tangent"` or `"normal"` continues a curve that
ends at `from`. Where two or more curves end there (a joint
of a profile, curves drawn from the same point), `curve` names the one to
continue:

```json
{"cmd": "sketch.arc", "sketch": "F1", "mode": "tangent", "from": "p3", "curve": "c5", "end": [20, 15]}
```

Without `curve`, the arc continues the curve whose direction out of `from`
(the way the curve would go on past its end) is nearest the way from
`from` to `end`, so an arc drawn to either side of a joint leaves along
the curve on that side; the first such curve in the sketch on a tie. A
point where one curve ends keeps that curve whatever the end, also an end
behind it. Construction curves count only for a construction arc, as
before. The `tangent` constraint (for `normal`, the centre's hold) goes to
the chosen curve. A `curve` that does not end at `from` (for `tangent`:
nor passes through it, see [Tangent arcs from partway along a
curve](#tangent-arcs-from-partway-along-a-curve)), or a construction
curve for an arc that is not construction geometry, refuses the command.

## Tangent arcs from partway along a curve

`sketch.arc` with `"mode": "tangent"` also starts partway along a line, a
circle, an arc, an ellipse or an elliptical arc named by `curve`: `from`
is then a position [x, y] of numbers on the curve, or an existing point
on it that ends no curve there:

```json
{"cmd": "sketch.arc", "sketch": "F1", "mode": "tangent", "from": [5, 0], "curve": "c3", "end": [15, 10]}
```

- **The start**: a position becomes a new point on the curve (the nearest
  place of the curve; within 0.01 mm, else "the arc's start is not on the
  curve it leaves"); the result's `inputs.from` is that point. A position
  at an end of an open curve is that end's point, as a `from` point id
  that ends the curve is: the arc continues the curve as above. An
  existing point is used as it is.

- **What holds it**: the start is held on the curve by a `coincident`
  (none is added when the start is held there already: by a `coincident`
  with the curve or its midpoint, by a `midpoint` of the curve, or as the
  end of the ellipse's own major axis) and the arc is held tangent
  to the curve with a `tangent` whose `at` is the start, so it stays on
  the curve and tangent there when the curve or the arc's end is dragged.
  The curve is not split. All in one undo step.

- **Which way**: the arc leaves along the curve's direction at the start
  in the sense toward `end` (the shorter of the two arcs from the start to
  the end), the curve's own sense when `end` lies square to it.

- **Refused**: without `curve` a position (only a point id that ends a
  curve finds its curve), a spline, conic or other curve partway along
  ("from another curve it starts at one of the curve's ends"), a
  construction curve for an arc that is not construction geometry, an
  existing point neither at an end of nor on the curve, and an end
  straight ahead along the curve's direction. `normal` still starts at a
  curve's end only.
