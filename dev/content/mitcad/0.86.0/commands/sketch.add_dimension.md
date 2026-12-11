{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.add_dimension",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.add_dimension.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.add_dimension.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.add_dimension.json)

## Native command JSON Schema

Adds a dimension, driving (with a parameter) or driven. Its reference: model\_reference \{"command": "sketch.add\_dimension"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.add_dimension" ` | Yes |  |  |
| ` dimension ` | ` object ` | Yes | What the dimension measures, as in the sketch definition, without id, value and driven; model\_reference \{"feature": "sketch"\} gives each type's fields |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` driven ` | ` boolean ` | No | Only measures | default: ` false ` |
| ` scale_sketch ` | ` boolean ` | No | The first driving dimension scales the sketch to itself | default: ` false ` |
| ` text ` | ` array ` of (` number `) | No | Where its value is shown: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` value ` | ` number \| string ` | No | Its value; left out: what it measures now: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` dimension `

- ` type ` — ` string ` (required in this object): enum: ` ["distance", "horizontal_distance", "vertical_distance", "point_line_distance", "line_distance", "length", "tangent_distance", "concentric_distance", "angle", "radius", "diameter", "arc_length", "major_radius", "minor_radius", "linear_diameter", "spacing", "tangent_circle_distance", "tangent_point_distance", "arc_angle", "handle_length", "handle_angle"] `

### Structure: ` text `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.add_dimension",
    "dimension": {
      "a": "p1",
      "b": "p2",
      "type": "distance"
    },
    "sketch": "F1",
    "value": "w"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a dimension, driving (with a parameter) or driven. Its reference: model_reference {\"command\": \"sketch.add_dimension\"}.",
  "examples": [
    {
      "cmd": "sketch.add_dimension",
      "dimension": {
        "a": "p1",
        "b": "p2",
        "type": "distance"
      },
      "sketch": "F1",
      "value": "w"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.add_dimension"
    },
    "dimension": {
      "description": "What the dimension measures, as in the sketch definition, without id, value and driven; model_reference {\"feature\": \"sketch\"} gives each type's fields",
      "properties": {
        "type": {
          "enum": [
            "distance",
            "horizontal_distance",
            "vertical_distance",
            "point_line_distance",
            "line_distance",
            "length",
            "tangent_distance",
            "concentric_distance",
            "angle",
            "radius",
            "diameter",
            "arc_length",
            "major_radius",
            "minor_radius",
            "linear_diameter",
            "spacing",
            "tangent_circle_distance",
            "tangent_point_distance",
            "arc_angle",
            "handle_length",
            "handle_angle"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "driven": {
      "default": false,
      "description": "Only measures",
      "type": "boolean"
    },
    "scale_sketch": {
      "default": false,
      "description": "The first driving dimension scales the sketch to itself",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "text": {
      "description": "Where its value is shown: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "value": {
      "description": "Its value; left out: what it measures now: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "dimension"
  ],
  "title": "sketch.add_dimension",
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

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.add_dimension` | `dimension`: as in the definition, without `id`, `value`, `driven`; `value` (default: what it measures now), `driven`, `text` [x, y] | |

### Sketch commands > Rounded corners of offsets and partly implied constraints

- **A constraint implied only in part is kept.** `sketch.add_constraint`
  (and `sketch.add_dimension`, `sketch.set_driven`, `sketch.set_active`
  and the holds of Move/Copy) refuse what the others imply in full: it
  raises the solve's redundant count and takes no degree of freedom away
  (`SketchEdit::require_needed` with `edit::Freedom`; "the new constraint
  would over-constrain the sketch: it takes no freedom away, the others
  already fix all it constrains (a dimension can be added as driven)"; a
  person reads one whole message for each kind of change, `conflict::implied`
  since mitcad#3303: "the new constraint would over-constrain the sketch:
  it takes no freedom away, the others already fix all it constrains", "the
  new dimension … (it can be added as a driven dimension)", the sentence
  above being the agents' detail). A
  constraint that contradicts the others is refused by what blocks it
  ("… can't hold with the new constraint", [Conflicting
  constraints](#conflicting-constraints)). One that raises the count but
  takes at least one degree of freedom away is added: the centre of an arc
  tangent to two parallel offset lines slides along the corner's bisector
  (its radius is free); a `coincident` of the centre with the corner is two
  equations of which one (the centre on the bisector) follows from the
  tangents, and it fixes the radius. Before, it was refused as if the
  others fixed all it constrains. Where removing older geometric
  constraints brings the count back, they still go in its favour first
  ([A constraint that replaces one it makes
  redundant](#a-constraint-that-replaces-one-it-makes-redundant)); else
  its redundant part is listed in `redundant` like any other, and undo,
  the constraint list and the sketch's status show it as any constraint.

### Sketch commands > Placed dimension values follow translated geometry

A dimension's placed value (`text`, set by `sketch.add_dimension` or
`sketch.set_dimension_text`) moves with its geometry in every
`sketch.drag` and `sketch.move` (mitcad#2580, GitHub mitcad/Mitcad#739):

- When every point of the geometry a dimension measures (a point
  itself, a curve's ends, centre and control points; an equal spacing's
  dimension, its constraint's) moves by the same offset, within 1e-5 mm,
  the value moves by that offset. It is the offset the solve made, not
  the one asked for: a move the constraints hold back carries the value
  as far as the geometry went, a blocked one leaves it in place.

- A dimension to geometry that stays (a fixed point, projected
  geometry, a point outside the moved set), or whose geometry changes
  shape (one end of a line dragged), keeps its value where it is; it
  goes on measuring and spanning its own references.

- A drag in many steps carries the value by each step's offset. The
  value is part of the sketch, so the same undo step takes back the
  geometry and the value, and a saved sketch keeps where it is.

- A rotation (`sketch.move` with `rotate`, mitcad#2586) turns placed
  values too: when the geometry a dimension measures turns and moves as
  one rigid motion (its points keep their places among themselves within
  1e-5 mm), the value goes with that motion, about the same centre by the
  same angle, so it keeps its place beside the geometry, also a value
  dragged by hand. As with an offset, the motion is the one the solve
  made. A dimension of a single point (a circle's diameter or radius)
  turns its value by the rotation when its point is among the moved ones
  and went where the rotation puts it, also when the circle turns about
  its own centre; held elsewhere, the value moves by the point's offset.
  A dimension to geometry that stays, or whose geometry changes shape,
  keeps its value where it is, as for an offset. `copy` leaves the
  original geometry and its values as they are; the copies get no
  dimensions.

- Other drags and moves only translate placed values: a drag that
  happens to turn a line about one of its ends leaves its value in
  place.

- A linear diameter to a point (a circle's centre; mitcad#2999, GitHub
  mitcad/Mitcad#1002) follows the span it draws its arrows on instead
  of its points: the point and its mirror image across the axis. When
  that span moves by one offset (or, in a rotation, as one rigid
  motion), the value goes with it, also when the axis and the point
  moved by different offsets: a circle slid along its centre line, a
  centre line pulled aslant while the dimension holds the circle's
  centre at its distance. A centre line slid along itself leaves the
  span, and so the value, in place. A linear diameter to a parallel
  line goes by its points as above.

### Sketch commands > Scaling a sketch

**The first dimension scales the sketch.** `sketch.add_dimension` with
`"scale_sketch": true` (default false; the application sends it while the
preference *Scale the sketch to its first dimension* is on, its default)
applies the first-dimension rule to a driving dimension: when the sketch
was drawn out of proportion, its geometry is first scaled uniformly about
the sketch origin by the dimension's value over what it measures now, as
`sketch.scale` does, so that the dimension holds; then the dimension is
added as usual. Both are one undo step, `Add Dimension to <sketch>`.

## Arc sweep dimensions

```json
{"cmd": "sketch.add_dimension", "sketch": "F1",
 "dimension": {"type": "arc_angle", "arc": "c1"}, "value": "270 deg"}
```

Center Point Arc (`sketch.arc_center` in the app) keeps a typed Angle as
this dimension, below 180 degrees and at 180 degrees and more, in the
arc's one undo step. Sketches drawn before keep their angle dimensions
between construction lines from the arc's centre (mitcad#3320), which
still measure up to 180 degrees.

## Constraints and dimensions on Fit Point Spline handles

- `sketch.add_constraint` and `sketch.add_dimension` take them as any
  other (`"dimension": {"type": "handle_length", "handle": "c4:p1:after"},
  "value": 5`); the `dof`, `conflicts`, `set_dimension`, Undo and Redo work as
  for any other constraint or dimension.

```json
{"cmd": "sketch.add_constraint", "sketch": "F1", "constraint": {"type": "handle_horizontal", "handle": "c4:p1:after"}}
{"cmd": "sketch.add_dimension", "sketch": "F1", "dimension": {"type": "handle_angle", "handle": "c4:p2:after", "to": "c4:p1:after"}, "value": "60 deg"}
```

In the application the Dimension tool and the constraint tools
(Horizontal, Vertical, Parallel, Perpendicular, Equal) show and pick the
handles of every editable Fit Point Spline as they pick lines: one handle
gives a length, a handle and a line or another handle an angle; the
labels and glyphs sit on the handle.

## Tangent distance from a line that cuts the circle

```json
{"cmd": "sketch.add_dimension", "sketch": "F1",
 "dimension": {"type": "tangent_distance", "circle": "c3", "line": "c1", "side": "inside"},
 "value": 10}
```

## A full circle keeps its cap past the radius

- **Written** by `sketch.add_dimension` for a new one (the side away from
  the centre, where it measures when placed; a `cap` given is kept), and
  by `sketch.set_dimension` or Make Driving for one stored without it:
  the side whose depth matches the value it holds, so a depth already
  past the radius keeps the centre where it is. An arc gets none: its
  middle tells its side.

## Equal spacing in sketches

`sketch.add_dimension` with `{"type": "spacing", "constraint": "k4"}` adds
the common spacing to an existing equal spacing (measured: its first
interval), `sketch.set_dimension` changes it and `sketch.remove` removes it,
as for any dimension.

## Signed point dimensions

```json
{"cmd": "sketch.add_dimension", "sketch": "F1", "value": "r * cos(angle)",
 "dimension": {"type": "horizontal_distance", "a": "p1", "b": "p3", "signed": true}}
{"cmd": "sketch.add_dimension", "sketch": "F1", "value": "r * sin(angle)",
 "dimension": {"type": "vertical_distance", "a": "p1", "b": "p3", "signed": true}}
```

follows the parameter `angle` through all four quadrants: a value that
changes sign moves `p3` to the other side of `p1`, where an unsigned
dimension would refuse it. To dimension a point from the sketch origin,
use a fixed point at [0, 0] (`sketch.add_point` with `"fixed": true`) as
`a`.

## Tangent dimensions between circles

```json
{"cmd": "sketch.add_dimension", "sketch": "F1",
 "dimension": {"type": "tangent_circle_distance", "a": "c3", "b": "c5"}, "value": 12}
{"cmd": "sketch.add_dimension", "sketch": "F1",
 "dimension": {"type": "tangent_point_distance", "circle": "c3", "point": "p4", "side": "inside"},
 "driven": true}
```

The Sketch Dimension tool makes them from its right-click menu: Center
or Tangent for each circle or arc picked, and Driving or Driven for the
dimension (`app/COMMANDS.md`, Sketch Dimension).

## Tangent dimensions to the far side

```json
{"cmd": "sketch.add_dimension", "sketch": "F1",
 "dimension": {"type": "tangent_distance", "circle": "c5", "line": "c1", "side": "far"},
 "value": 30}
{"cmd": "sketch.add_dimension", "sketch": "F1",
 "dimension": {"type": "tangent_circle_distance", "a": "c3", "b": "c5", "side": "far"},
 "driven": true}
```

The Sketch Dimension tool makes them from its right-click menu's
**Tangent Far** (`app/COMMANDS.md`, Sketch Dimension).

## References between the entries of a command array

A plate w × h (60 × 40) with its bottom left corner at the origin, a top
side that sags 10 mm inwards (a clockwise arc of radius 50), fully
constrained, extruded by t, in one array; changing w or h afterwards
moves the corners they drive ([Point coordinates as
expressions](#point-coordinates-as-expressions-mitcad1897)):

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

- **Mixed and shared points:** `["w", 5]` holds x and leaves y free;
  nothing else is fixed or dimensioned, so the sketch's other degrees of
  freedom are the caller's to constrain. A point given by its id (`"p3"`,
  or a reference) is that existing point, with whatever holds it: only
  new points take expressions. To make an existing point follow a
  parameter, add the signed dimension (`sketch.add_dimension`).
