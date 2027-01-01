{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.add_dimension",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.add_dimension.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.add_dimension.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.add_dimension.json)

## Native command JSON Schema

Adds a dimension, driving (with a parameter) or driven. Its reference: model\_reference \{"command": "sketch.add\_dimension"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.add_dimension" ` | Yes |  |  |
| ` dimension ` | ` object ` | Yes | What the dimension measures, as in the sketch definition, without id, value and driven; model\_reference \{"feature": "sketch"\} gives each type's fields |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` driven ` | ` boolean ` | No | Only measures | default: ` false ` |
| ` scale_sketch ` | ` boolean ` | No | The first driving dimension scales the sketch to itself | default: ` false ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` text ` | ` array ` of (` number `) | No | Where its value is shown: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` tolerance ` | ` object ` | No | A dimension's tolerance, mm for lengths and degrees for angles: \{"type": "symmetric", "value"\}, \{"type": "deviations" or "limits", "upper", "lower"\}, or \{"type": "fit", "code" (ISO 286, H7, g6), "deviations"\} |  |
| ` value ` | ` number \| string ` | No | Its value; left out: what it measures now: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` dimension `

- ` type ` — ` string ` (required in this object): enum: ` ["distance", "horizontal_distance", "vertical_distance", "point_line_distance", "line_distance", "length", "tangent_distance", "concentric_distance", "angle", "radius", "diameter", "arc_length", "major_radius", "minor_radius", "linear_diameter", "spacing", "tangent_circle_distance", "tangent_point_distance", "arc_angle", "handle_length", "handle_angle", "segment_length", "segment_angle"] `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Structure: ` text `

- ` Array item ` — ` number `

### Structure: ` tolerance `

- ` code ` — ` string `
- ` deviations ` — ` boolean `: default: ` false `
- ` lower ` — ` number `
- ` type ` — ` string ` (required in this object): enum: ` ["symmetric", "deviations", "limits", "fit"] `
- ` upper ` — ` number `
- ` value ` — ` number `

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
            "handle_angle",
            "segment_length",
            "segment_angle"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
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
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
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
    "tolerance": {
      "additionalProperties": false,
      "description": "A dimension's tolerance, mm for lengths and degrees for angles: {\"type\": \"symmetric\", \"value\"}, {\"type\": \"deviations\" or \"limits\", \"upper\", \"lower\"}, or {\"type\": \"fit\", \"code\" (ISO 286, H7, g6), \"deviations\"}",
      "properties": {
        "code": {
          "type": "string"
        },
        "deviations": {
          "default": false,
          "type": "boolean"
        },
        "lower": {
          "type": "number"
        },
        "type": {
          "enum": [
            "symmetric",
            "deviations",
            "limits",
            "fit"
          ],
          "type": "string"
        },
        "upper": {
          "type": "number"
        },
        "value": {
          "type": "number"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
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
    "dimension"
  ],
  "title": "sketch.add_dimension",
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
| `sketch.add_dimension` | `dimension`: as in the definition, without `id`, `value`, `driven`; `value` (a number, a parameter's name or an expression; default: what it measures), `driven` (default false), `text` [x, y] (a position only: where the value is shown), `scale_sketch` (default false: the first driving dimension scales the sketch to itself, see [Scaling a sketch](#scaling-a-sketch)), `tolerance` (see [Tolerances of dimensions](sketch-constraints.md#tolerances-of-dimensions)) | adds the dimension, driving (with a parameter of its own) or driven; the result's `dimensions` has its id; undo step `Add Dimension to Sketch1`. A driving dimension the others already imply is refused ("the new dimension would over-constrain the sketch: … (it can be added as a driven dimension)"); one that conflicts is refused naming what blocks it (see [Sketch conflict messages as whole messages](#sketch-conflict-messages-as-whole-messages)). The point slots of `distance`, `horizontal_distance`, `vertical_distance` and `point_line_distance` take a line's or an arc's midpoint `c<n>:mid` (see [Sketch dimensions from midpoints](#sketch-dimensions-from-midpoints)) |

## References within a command array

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

- **Mixed and shared points:** `["w", 5]` holds x and leaves y free;
  nothing else is fixed or dimensioned, so the sketch's other degrees of
  freedom are the caller's to constrain. A point given by its id (`"p3"`,
  or a reference) is that existing point, with whatever holds it: only
  new points take expressions. To make an existing point follow a
  parameter, add the signed dimension (`sketch.add_dimension`).

#### Feature definitions > sketch > Texts of a sketch

- `texts`: `{"id": "t9", "text": "…", "at": [x, y], "height": h,
  "angle": a, "font": "…", "bold": false, "italic": false}`, and optional:
  - `align` (`left`, `center`, `right`), `valign` (`baseline`, `bottom`,
    `middle`, `top`), `spacing` (extra character spacing, % of the
    height). Multi-line text breaks at `\n`.
  - `frame` (three point ids: a corner and its neighbours along the
    text's x and y, the corners of a construction rectangle the text
    fills; `at` and `angle` follow it).
  - `path` (`{"curve": "c4", "above": true, "fit": false}`): the text runs
    along the curve, fitted to its length when `fit`. `above` puts its
    baseline on the curve, on the curve's left; `false` hangs it on the
    right from its top (the capitals' top with `cap_height`, else the
    ascender). `valign` in the path (`baseline`, `top`, `middle`,
    `bottom`) says instead which height of the text is on the curve,
    `middle` centring it there (see [Text on a path across the
    curve](#text-on-a-path-across-the-curve)). `align` places it
    from the curve's start, a circle's `start_angle`.
  - `flip_x`, `flip_y`. On a path the flips act in the curve's own frame:
    `flip_y` mirrors the text across the curve, so its baseline, or a
    hanging text's top, stays on the curve and the text moves to the
    curve's other side; `flip_x` mirrors it along the curve about the
    middle of the text block; both turn it half round about that middle
    point, reading from the curve's other end, with `fit`, `align` and
    closed curves alike.
  - `no_kerning`: the characters advance by their own widths, without the
    font's kerning of pairs (the `.f3d` import sets it for a text on a
    path).
  - `cap_height`: `height` is the capital letters' height, measured at the
    top of an A; a frame aligns the first line's capitals to its top and
    the last baseline to its bottom, a line aligns by its outlines, and
    lines are one ascender plus descender apart; several lines in a frame
    align with each other by their advances, and the block by the outlines
    of those of its lines that fit the frame's width.
  - `wrap`: a text in a frame breaks its lines at spaces to the frame's
    width; with `cap_height` and without `pen_align` a line is measured by
    its outlines and kept whole while they overrun the frame by at most a
    twentieth of the em. The `.f3d` import sets `cap_height` and `wrap`.
  - `line_spacing` (mm from one baseline to the next; 0, the default, for
    the font's), `pen_align` (lines align by their pens, from the first pen
    to the end of the last advance, also with `cap_height`) and `ink_top`
    (the top of the lines, a frame's top or `valign` top or middle, is the
    first line's highest outline point instead of the capitals' top or the
    ascender); the `.ipt` import sets all three, Edit Text's Line Spacing
    sets `line_spacing`.
  - `width_scale` (percent of the font's width, default 100 and left out
    of the file at 100): each glyph and its advance scaled along the
    baseline; the wrap, the alignment, `fit` on a path and `spacing` take
    the scaled widths.
  - `frame_margin` (mm, default 0): a text in a frame wraps and aligns in
    the frame less this on each of its four sides; a margin that leaves no
    room is refused in words.
  - `fit_frame`: a text in a frame that is taller than the frame less its
    margin, or has a line wider than it (as the wrap measures lines), is
    laid out smaller until it fits: its `height` and `line_spacing` by the
    same factor, the largest that fits, never more than its own; the
    `sketch` query's text then has `height_used` (mm), the height it is
    laid out at.
  - A driving angle dimension (`sketch.add_dimension`, type `angle`) on a
    side of a text's frame turns the frame and the text: where the frame's
    sides are held Horizontal and Vertical (a frame drawn with
    `{"corner", "diagonal"}` at angle 0), those four constraints become
    three Perpendicular ones first, so the frame stays square and the
    dimension takes its turn.

### Sketch commands > Sketch dimensions from midpoints

- **Where.** `distance` (`a`, `b`), `horizontal_distance` and
  `vertical_distance` (`a`, `b`, signed or not) and `point_line_distance`
  (`point`) in `sketch.add_dimension` and in the sketch (`{"type":
  "distance", "a": "c9:mid", "b": "c11:mid"}`). Nothing else: not the
  other dimension types (`tangent_point_distance`'s `point`,
  `linear_diameter`'s `entity`), and a plain id never reads as a
  midpoint. Written as read; the sketch query lists them so.

### Sketch commands > Partly implied and redundant constraints

- **A constraint implied only in part is kept.** `sketch.add_constraint`
  (and `sketch.add_dimension`, `sketch.set_driven`, `sketch.set_active`
  and the holds of Move/Copy) refuse what the others imply in full: it
  raises the solve's redundant count and takes no degree of freedom away
  (`SketchEdit::require_needed` with `edit::Freedom`). A person reads one
  whole message for each kind of change (`conflict::implied`): "the new
  constraint would over-constrain the sketch: it takes no freedom away,
  the others already fix all it constrains", "the new dimension … (it can
  be added as a driven dimension)"; the agents' detail is "the new
  constraint would over-constrain the sketch: it takes no freedom away,
  the others already fix all it constrains (a dimension can be added as
  driven)". A constraint that contradicts the others is refused by what
  blocks it ("… can't hold with the new constraint", [Conflicting
  constraints](sketch-constraints.md#conflicting-constraints)). One that
  raises the count but takes at least one degree of freedom away is
  added: the centre of an arc tangent to two parallel offset lines slides
  along the corner's bisector (its radius is free); a `coincident` of the
  centre with the corner is two equations of which one (the centre on the
  bisector) follows from the tangents, and it fixes the radius. Where
  removing earlier geometric constraints brings the count back, they go in
  its favour first ([A constraint replacing a redundant
  one](sketch-constraints.md#a-constraint-replacing-a-redundant-one));
  else its redundant part is listed in `redundant` like any other, and
  undo, the constraint list and the sketch's status show it as any
  constraint.

### Sketch commands > Scaling a sketch

**The first dimension scales the sketch.** `sketch.add_dimension` with `"scale_sketch": true` (default false; the
application sends it while the preference *Scale the sketch to its first
dimension* is on, its default) applies the first-dimension rule to a
driving dimension: when the sketch was drawn out of proportion, its
geometry is first scaled uniformly about the sketch origin by the
dimension's value over what it measures, as `sketch.scale` does, so that
the dimension holds; then the dimension is added as usual. Both are one
undo step, `Add Dimension to <sketch>`.

### Sketch commands > Linked and edited Convert to Curve

- a drag or a move of it (or of one of its inner control points with
  others, in a Move) moves the points of all its pieces, each once, with
  their constraints; a drag of an inner control point alone, Insert
  Point, Remove Point and Spline Tangent are refused, and so are a
  constraint or a dimension that names the spline or an inner control
  point (`sketch.add_constraint`, `sketch.add_dimension`, also at the
  edit's end): "the spline follows its original pieces: edit them, or
  unlink it". Its end points are the pieces' and take constraints as any
  points do; measuring works;

# Sketch constraints and dimensions

The commands that add, change and remove constraints and dimensions
(`sketch.add_constraint`, `sketch.add_dimension`, `sketch.set_dimension`,
`sketch.set_driven`, `sketch.set_signed`, `sketch.set_diameter`,
`sketch.set_active`, `sketch.remove`) and the `sketch` query that reports
the degrees of freedom have their entries in
[sketch-geometry.md](sketch-geometry.md). This file has the rules those
commands follow, the kinds of constraints and dimensions with more to say
than a line of the definition, and the entries of Equal Spacing, Auto
Constrain and Show Dimensions.

### Kinds of sketch constraints > Constraints on control polygon segments

- `sketch.add_constraint`, `sketch.add_dimension`, their 3D forms,
  `dof`, `conflicts`, `set_dimension`, Undo, Redo, saving and opening
  work as for any other constraint or dimension
  (`"dimension": {"type": "segment_length", "segment": "c5:p2-p3"},
  "value": 25`). Conflict texts name them "the Horizontal on a control
  polygon segment", "between two control polygon segments", "between a
  control polygon segment and a line".

### Kinds of sketch constraints > Constraints on Fit Point Spline handles

- `sketch.add_constraint` and `sketch.add_dimension` take them as any
  other (`"dimension": {"type": "handle_length", "handle": "c4:p1:after"},
  "value": 5`); the `dof`, `conflicts`, `set_dimension`, Undo and Redo work as
  for any other constraint or dimension.

```json
{"cmd": "sketch.add_constraint", "sketch": "F1", "constraint": {"type": "handle_horizontal", "handle": "c4:p1:after"}}
{"cmd": "sketch.add_constraint", "sketch": "F1", "constraint": {"type": "coincident", "point": "c4:p2:after", "entity": "p9"}}
{"cmd": "sketch.add_constraint", "sketch": "F1", "constraint": {"type": "handle_equal", "a": "c4:p3:before", "b": "c7"}}
{"cmd": "sketch.add_dimension", "sketch": "F1", "dimension": {"type": "handle_angle", "handle": "c4:p2:after", "to": "c4:p1:after"}, "value": "60 deg"}
```

In the application the Dimension tool and the constraint tools
(Horizontal/Vertical, Parallel, Perpendicular, Equal, Collinear, Tangent,
Coincident) show and pick the handles of every editable Fit Point Spline
as they pick lines, or their tips as points: one handle gives a length, a
handle and a line or another handle an angle or the tip's distance, a
handle and a point the tip's distance; the labels and glyphs sit on the
handle.

### Kinds of sketch dimensions > Arc sweep dimensions

```json
{"cmd": "sketch.add_dimension", "sketch": "F1",
 "dimension": {"type": "arc_angle", "arc": "c1"}, "value": "270 deg"}
```

Center Point Arc (`sketch.arc_center` in the app) keeps a typed Angle as
this dimension, below 180 degrees and at 180 degrees and more, in the
arc's one undo step. A sketch whose arc is held instead by an angle
dimension between construction lines from the arc's centre keeps it; that
one measures up to 180 degrees.

### Kinds of sketch dimensions > Signed point dimensions

```json
{"cmd": "sketch.add_dimension", "sketch": "F1", "value": "r * cos(angle)",
 "dimension": {"type": "horizontal_distance", "a": "p1", "b": "p3"}}
{"cmd": "sketch.add_dimension", "sketch": "F1", "value": "r * sin(angle)",
 "dimension": {"type": "vertical_distance", "a": "p1", "b": "p3"}}
```

follows the parameter `angle` through all four quadrants, its x with the
sign of `cos(angle)`, its y with the sign of `sin(angle)` (drawn there
first, at a small `angle`). To dimension a point from the sketch origin,
use a fixed point at [0, 0] (`sketch.add_point` with `"fixed": true`) as
`a`.

- A plain negative number (`-20`, `"-20 mm"`), given to
  `sketch.add_dimension` or `sketch.set_dimension`, is stored as its size
  with the direction turned around: the point goes to the other side and
  the value reads 20. An expression keeps its sign inside it (`-w`,
  `r * cos(a)`): below zero, the point lies on the other side.

### Kinds of sketch dimensions > Tangent dimensions between circles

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

### Kinds of sketch dimensions > Tangent dimensions to the far side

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

### Kinds of sketch dimensions > Tangent distance from a cutting line

```json
{"cmd": "sketch.add_dimension", "sketch": "F1",
 "dimension": {"type": "tangent_distance", "circle": "c3", "line": "c1", "side": "inside"},
 "value": 10}
```

### Kinds of sketch dimensions > A full circle's cap past the radius

- **Written** by `sketch.add_dimension` for a new one (the side away from
  the centre, where it measures when placed; a `cap` given is kept), and
  by `sketch.set_dimension` or Make Driving for one stored without it:
  the side whose depth matches the value it holds, so a depth already
  past the radius keeps the centre where it is. An arc gets none: its
  middle tells its side.

### Kinds of sketch dimensions > Tolerances of dimensions

`sketch.add_dimension` and `sketch.set_dimension` take it; `null` in the
second takes it off. It never moves the sketch, and the distance label of
an offset has none. Copies, pasted dimensions and blocks keep it, a radius
and diameter switch scales it with the value ([Radius and diameter
switched in place](#radius-and-diameter-switched-in-place)), and a
conversion to a 3D sketch leaves it out and says so. The `sketch` query
gives it with `tolerance_text`, its words in the design's length unit, and
a drawing view that retrieves the dimension writes it ([The model's items
in drawing views](drawing-views.md#the-models-items-in-drawing-views)).
A view retrieves `distance`, `horizontal_distance`, `vertical_distance`,
`length`, `radius` and `diameter`, and, only with a tolerance,
`linear_diameter` (`Ø`, to the mirror image across the axis),
`line_distance` and `point_line_distance`. It retrieves no other kind, with
a tolerance or without (angles, `arc_length`, `tangent_distance` and the
other tangent distances, `concentric_distance`, `major_radius`,
`minor_radius`, `spacing`, those of spline handles and polygon segments).

### Kinds of sketch dimensions > Placed values follow translated geometry

A dimension's placed value (`text`, set by `sketch.add_dimension` or
`sketch.set_dimension_text`) moves with its geometry in every
`sketch.drag` and `sketch.move`:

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

- A rotation (`sketch.move` with `rotate`) turns placed values too: when
  the geometry a dimension measures turns and moves as one rigid motion
  (its points keep their places among themselves within 1e-5 mm), the
  value goes with that motion, about the same centre by the same angle,
  so it keeps its place beside the geometry, also a value dragged by
  hand. As with an offset, the motion is the one the solve made. A
  dimension of a single point (a circle's diameter or radius) turns its
  value by the rotation when its point is among the moved ones and went
  where the rotation puts it, also when the circle turns about its own
  centre; held elsewhere, the value moves by the point's offset. A
  dimension to geometry that stays, or whose geometry changes shape,
  keeps its value where it is, as for an offset. `copy` leaves the
  original geometry and its values as they are; the copies get no
  dimensions.

- Other drags and moves only translate placed values: a drag that
  happens to turn a line about one of its ends leaves its value in
  place.

- A linear diameter to a point (a circle's centre) follows the span it
  draws its arrows on instead of its points: the point and its mirror
  image across the axis. When that span moves by one offset (or, in a
  rotation, as one rigid motion), the value goes with it, also when the
  axis and the point moved by different offsets: a circle slid along its
  centre line, a centre line pulled aslant while the dimension holds the
  circle's centre at its distance. A centre line slid along itself leaves
  the span, and so the value, in place. A linear diameter to a parallel
  line goes by its points as above.

## Equal spacing in sketches

- The common spacing is free unless one `spacing` dimension
  (`dimensions[k5].spacing`, positive, a value or an expression like any
  dimension) drives it: every interval is that value; no interval is a
  master and no other interval has a dimension. A driven `spacing`
  dimension measures it. At most one per constraint; removing it leaves the
  intervals equal with a free size; removing the constraint removes it too.
  `sketch.add_dimension` with `{"type": "spacing", "constraint": "k4"}`
  adds it to an existing equal spacing (measured: its first interval),
  `sketch.set_dimension` changes it and `sketch.remove` removes it, as for
  any dimension.

### Drawing sketches > The design sketch's commands on a drawing sketch

```json
{"cmd": "sketch.add_line", "drawing_sketch": {"drawing": "Drawing1", "view": 1, "sketch": 1},
 "start": [5, 5], "end": [15, 6]}
{"cmd": "sketch.add_dimension", "drawing_sketch": {"drawing": "Drawing1", "view": 1, "sketch": 1},
 "dimension": {"type": "length", "line": "c3"}, "value": "10 mm"}
{"query": "drawing_sketch", "drawing": "Drawing1", "view": 1, "sketch": 1, "form": "sketch"}
```
