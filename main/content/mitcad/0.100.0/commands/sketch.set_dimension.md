{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.set_dimension",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.set_dimension.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.set_dimension.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.set_dimension.json)

## Native command JSON Schema

Changes a dimension's value (a driven one becomes driving), its tolerance, or both; give at least one. Its reference: model\_reference \{"command": "sketch.set\_dimension"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_dimension" ` | Yes |  |  |
| ` dimension ` | ` string ` | Yes | The dimension (k\<n\>) |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` tolerance ` | ` object ` \| ` null ` | No | Its tolerance; null: none; left out: kept |  |
| ` value ` | ` number \| string ` | No | Its value: a number, a parameter's name, an expression, or name = expression: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Structure: ` tolerance `

- ` anyOf 1 ` — ` object `: A dimension's tolerance, mm for lengths and degrees for angles: \{"type": "symmetric", "value"\}, \{"type": "deviations" or "limits", "upper", "lower"\}, or \{"type": "fit", "code" (ISO 286, H7, g6), "deviations"\}
    - ` code ` — ` string `
    - ` deviations ` — ` boolean `: default: ` false `
    - ` lower ` — ` number `
    - ` type ` — ` string ` (required in this object): enum: ` ["symmetric", "deviations", "limits", "fit"] `
    - ` upper ` — ` number `
    - ` value ` — ` number `
- ` anyOf 2 ` — ` null `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_dimension",
    "dimension": "k3",
    "sketch": "F1",
    "value": "w / 2"
  },
  {
    "cmd": "sketch.set_dimension",
    "dimension": "k3",
    "sketch": "F1",
    "tolerance": {
      "code": "h6",
      "type": "fit"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a dimension's value (a driven one becomes driving), its tolerance, or both; give at least one. Its reference: model_reference {\"command\": \"sketch.set_dimension\"}.",
  "examples": [
    {
      "cmd": "sketch.set_dimension",
      "dimension": "k3",
      "sketch": "F1",
      "value": "w / 2"
    },
    {
      "cmd": "sketch.set_dimension",
      "dimension": "k3",
      "sketch": "F1",
      "tolerance": {
        "code": "h6",
        "type": "fit"
      }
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
      "const": "sketch.set_dimension"
    },
    "dimension": {
      "description": "The dimension (k<n>)",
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
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "tolerance": {
      "anyOf": [
        {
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
        {
          "type": "null"
        }
      ],
      "description": "Its tolerance; null: none; left out: kept"
    },
    "value": {
      "description": "Its value: a number, a parameter's name, an expression, or name = expression: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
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
  "title": "sketch.set_dimension",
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
| `sketch.set_dimension` | `dimension` (`k3`), `value`, `tolerance` (one of the two at least; `tolerance` `null`: none, left out: kept) | a `tolerance` alone leaves the value, the parameter and a driven dimension as they are (undo step `Change Tolerance in Sketch1`), and an offset's distance label takes none; a number or an expression changes the dimension's own parameter; a parameter name makes the dimension use that parameter; `name = expression` renames its parameter and sets it (see [Values](core.md#values)); a value that uses the dimension's own parameter keeps that parameter as a user parameter, and its bare name only moves it there (result `user_parameters`; see [Values](core.md#values)); a driven dimension becomes driving (its reference parameter becomes its parameter, under the same name); a radius or diameter's `switched` mark is cleared (see [Radius and diameter switched in place](sketch-constraints.md#radius-and-diameter-switched-in-place)); an offset's distance label sets that offset's distance (see [One sketch dimension label per offset distance](#one-sketch-dimension-label-per-offset-distance)); a value the others already fix is refused ("the new value would over-constrain the sketch: …"); undo step `Change Dimension in Sketch1` |

## Values

- **A sketch dimension's value that uses the dimension's own parameter**,
  by its name or through other parameters
  (`BuckleDiameter * 2` in the dimension of `BuckleDiameter`), keeps
  that parameter, with its name, expression and value, as a user
  parameter, and the dimension takes the value as a new parameter of its
  own (the next free `d<n>`; `Slot = BuckleDiameter * 2` names it `Slot`),
  in the same `sketch.set_dimension` and undo step. Every expression,
  configuration and comment that names the parameter keeps it. The bare
  name (`BuckleDiameter`) only moves the parameter to the user parameters
  and makes the dimension use it, at the same value. The result's
  `user_parameters` lists what moved (`name`, `dimension`, and the
  `parameter` the dimension uses now) and its `notes` say it
  (`BuckleDiameter is now a user parameter (5 mm); dimension k3 is d7 =
  BuckleDiameter * 2`), and its `note_messages` in plain words for a
  person (`…; the dimension is d7 = BuckleDiameter * 2`: a
  sketch command's `warnings` and `notes` are the agents', with ids, and
  `warning_messages` and `note_messages` beside them what the application
  shows). A parameter that another dimension of the sketch
  uses as well stays the sketch's: the dimension only gets a parameter of
  its own. `BuckleDiameter = BuckleDiameter * 2` (the own name on the
  left) names and sets the own parameter, so it is refused as a
  circular reference, as any parameter's own name in its own expression
  is (`set_parameter`). A 3D sketch's dimensions follow the same rule in
  `sketch3d.set_dimension`, with the same result fields.

- A driven sketch dimension has a read-only **reference parameter**:
  the next free `d<n>`, commented `Sketch1 length (driven)`,
  kind `reference` in the `parameters` query, owned by the sketch. Its
  value is what the dimension measures, set each time the sketch solves;
  its expression is that value as a number. It can be renamed and used in
  expressions; `set_parameter` with a value, an expression or a unit is
  refused. `sketch.set_dimension` on the dimension makes it driving, and
  the reference becomes its model parameter under the same name;
  `sketch.set_driven` makes a driving dimension's own parameter its
  reference, keeping the name.

### Parameter commands and queries > Move to User Parameters

Moves any model parameter, a feature's or a sketch dimension's, to the
user parameters as it is. A sketch dimension's own parameter also moves
with `sketch.set_dimension` and its bare name; a feature's value has only
this command (`edit_feature` with the bare own name leaves the slot as it
is; [Values](core.md#values)).

- Each parameter becomes a user parameter, in no group, with its name,
  expression, value, unit, limits and comment; its feature or sketch goes
  on using it (features refer to parameters by id), by its name as a user
  parameter, so nothing recomputes and the shape stays as it is.
  Expressions, configurations, bindings and comments that name it keep
  it. The result is what `sketch.set_dimension` with the bare own name
  makes of a dimension's parameter.

#### Sketch commands > Sketch offsets > One sketch dimension label per offset distance

An exact offset (of lines, arcs and circles) holds its distance with a
`line_distance` between each source line and its result and a `length` on
a construction helper across the gap at each arc or circle, all on the
offset's parameter. The definition keeps them all and the solve its
equations; the `sketch` query marks each of these distance dimensions
with `offset_label`:

- `sketch.set_dimension` of a distance dimension sets the offset's
  distance as `sketch.edit_offset` with `distance` does (the offset, every
  one of its distance dimensions and a Symmetric pair's other side follow;
  a negative number is refused as Edit Offset refuses it).

A derived offset (of a chain with an ellipse, an elliptical arc or a
spline, or of another derived offset's curves) has no dimension. While
the sketch solves, the `sketch` query gives the label of each such
distance in `derived_offset_labels` (left out when there is none):

- `sketch.set_dimension` with the offset's id as `dimension` sets its
  distance, as for a distance dimension above. The other dimension
  commands do not take it: the label is worked out when it is read and is
  not stored. `sketch.remove` of that id frees the offset's curves from
  their source, as for any offset.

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

### Kinds of sketch dimensions > Signed point dimensions

- A plain negative number (`-20`, `"-20 mm"`), given to
  `sketch.add_dimension` or `sketch.set_dimension`, is stored as its size
  with the direction turned around: the point goes to the other side and
  the value reads 20. An expression keeps its sign inside it (`-w`,
  `r * cos(a)`): below zero, the point lies on the other side.

### Kinds of sketch dimensions > Tangent distance from a cutting line

- **Made driving.** `sketch.set_driven` with `driven: false`, or
  `sketch.set_dimension` with a value, on such a driven dimension whose
  value is negative makes it `inside` first: it then drives the depth,
  starting from the depth it measures. Its reference parameter becomes its
  parameter, reading the positive depth; when other parameters use it,
  the result's `notes` say so ("the dimension now measures how far the
  circle reaches across the line, a positive value: what uses its value
  reads that from now on"), with the parameters in the note's detail.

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

### Kinds of sketch dimensions > Radius and diameter switched in place

- A driving dimension's value is scaled: a plain number by 2 or 0.5 (`10
  mm` becomes `20 mm`), an expression wrapped as `2 * (…)` or `0.5 * (…)`
  (`base + 2 mm` becomes `2 * (base + 2 mm)`), a bare parameter name as
  `2 * name`. The definition's `"switched": true` says the switch put the
  factor there: switching back takes off only that factor (`2 * (base + 2
  mm)` back to `base + 2 mm`), never one of the user's own (`2 * (w)` typed
  for a radius becomes `2 * (2 * (w))` and back `2 * (w)`), and never two
  stacked. A new value set for the dimension (`sketch.set_dimension`) or
  Make Driven clears it.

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

### 3D sketch commands > Relations and dimensions of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.add_constraint` | `constraint`: as in the definition without `id`: `coincident` (`a`, `b`: points), `fix` (`point`; `at` left out: where it is now), `attach` (`point`, `source`), `on_face` (`point`, `source` a face), `align` (`line`, `axis`, `sense`), `point_on` (`point`, `curve`: a line between its ends, an arc's full circle, a spline within its range), `midpoint` (`point`, `curve`: a line or an arc), `tangent` (`a`, `b`: curves, `at`: their shared point; `sense` left out: taken from the geometry and then kept), `equal` (two lines' lengths or two arcs' or circles' radii), `normal_align` (`curve`, `axis`, `sense`: an arc's or circle's free normal), `on_sketch_plane` (`points`: their elevation groups join the sketch's one On Sketch Plane relation), the [3D relations](#3d-relations-and-dimensions) `parallel`, `perpendicular`, `symmetric`, `concentric`, `curvature` and `on_plane`, a rotated plane's `align_along` and `normal_along`, and the relations of control polygon segments `segment_align`, `segment_align_along`, `segment_parallel`, `segment_perpendicular`, `segment_equal` ([sketch-constraints.md](sketch-constraints.md), "Constraints on control polygon segments") | `made` the relation (the On Sketch Plane relation it joined); `in_plane` and `in_frame` relations are a converted sketch's and the shapes' only and refused; `Add Constraint` |
| `sketch3d.add_dimension` | `dimension`: as in the definition without `id` and `value`: `length` (`line`), `offset` (`a`, `b`: points, `axis`: the signed `b - a`), `offset_along` (`a`, `b`, `direction`), `radius`, `diameter`, `arc_length` (`curve`), `major_radius`, `minor_radius` (`curve`: an ellipse), `spline_length` (`curve`: driving or driven), `angle` (`a`, `b`: two lines, or a line and an arc or circle whose normal is the direction, or two normals; radians strictly between 0 and pi, a person's value in degrees; no intersection implied), `tangent_magnitude` (`curve`: an open spline, `end`: `start` or `end`; `abs(C'(t))` in its parameter, the stored tangent's length, mm; a fit-point spline's end must be free or held by a tangency or curvature continuity), `segment_length` (`segment`), `segment_angle` (`segment`, `to` as for Parallel), `extension` (`line`, `end`: `start` or `end`, `point`: a point on the line; how far the line runs on past it, zero or more); `value` (default: what it measures now), `driven` (default false; a driven one takes no `value`; it gets a read-only reference parameter `d<n>`, [below](#driven-dimensions-of-a-3d-sketch)) | `made` the dimension; a driving one's value is a parameter owned by the sketch, or the named parameter given; `Add Dimension` |
| `sketch3d.set_dimension` | `dimension` (`k3`), `value` | a number or expression changes its own parameter, a parameter's name binds it to that parameter, `name = expression` renames its parameter and sets it; a value that uses the dimension's own parameter keeps that parameter as a user parameter, and its bare name only moves it there (result `user_parameters` and `notes`, as `sketch.set_dimension`'s; see [Values](core.md#values)); a driven one becomes driving; `Edit Dimension` |
| `sketch3d.set_driven` | `dimension`, `driven` (default true) | driven: it only measures, its parameter goes when nothing else uses it; driving: at its measured value; `Make Driven` or `Make Driving` |
| `sketch3d.set_construction` | `curves`, `construction` (default true) | `Construction` |
| `sketch3d.fix` | `points`, `fixed` (default true) | Fix where each point is now; `fixed: false` (Unfix) removes the Fix only, an attachment stays (`removed`); `Fix` or `Unfix` |
| `sketch3d.release_from_plane` | `points` | their elevation groups (coincident points, a plane-bound curve's points) leave the On Sketch Plane relation, which goes when it is empty; `released`: the representatives taken out; `Release from Plane` |
| `sketch3d.release_plane` | `curves` (plane-bound arcs and circles, as a converted sketch has them) | the normal starts along its axis and is free from then on; `Release Plane` |
