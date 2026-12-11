{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.set_dimension",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.set_dimension.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.set_dimension.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.set_dimension.json)

## Native command JSON Schema

Changes a dimension's value; a driven one becomes driving. Its reference: model\_reference \{"command": "sketch.set\_dimension"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_dimension" ` | Yes |  |  |
| ` dimension ` | ` string ` | Yes | The dimension (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` value ` | ` number \| string ` | Yes | Its value: a number, a parameter's name, an expression, or name = expression: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_dimension",
    "dimension": "k3",
    "sketch": "F1",
    "value": "w / 2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a dimension's value; a driven one becomes driving. Its reference: model_reference {\"command\": \"sketch.set_dimension\"}.",
  "examples": [
    {
      "cmd": "sketch.set_dimension",
      "dimension": "k3",
      "sketch": "F1",
      "value": "w / 2"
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
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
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
    "sketch",
    "dimension",
    "value"
  ],
  "title": "sketch.set_dimension",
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
| `sketch.set_dimension` | `dimension` (`k3`), `value` | a number or an expression changes the dimension's own parameter; a parameter name makes the dimension use that parameter; `name = expression` renames its parameter and sets it (see [Values](#values)); a value that uses the dimension's own parameter keeps that parameter as a user parameter, and its bare name only moves it there (result `user_parameters`, mitcad#1535; see [Values](#values)); a driven dimension becomes driving (its reference parameter becomes its parameter, under the same name) |

## Values

- **A sketch dimension's value that uses the dimension's own parameter**
  (mitcad#1535), by its name or through other parameters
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
  person (`…; the dimension is d7 = BuckleDiameter * 2`, mitcad#1612: a
  sketch command's `warnings` and `notes` are the agents', with ids, and
  `warning_messages` and `note_messages` beside them what the application
  shows). A parameter that another dimension of the sketch
  uses as well stays the sketch's: the dimension only gets a parameter of
  its own. `BuckleDiameter = BuckleDiameter * 2` (the own name on the
  left) names and sets the own parameter as before, so it is refused as a
  circular reference, as any parameter's own name in its own expression
  is (`set_parameter`). A 3D sketch's dimensions follow the same rule in
  `sketch3d.set_dimension`, with the same result fields (mitcad#1550).

- A driven sketch dimension has a read-only **reference parameter**
  (mitcad#231): the next free `d<n>`, commented `Sketch1 length (driven)`,
  kind `reference` in the `parameters` query, owned by the sketch. Its
  value is what the dimension measures, set each time the sketch solves;
  its expression is that value as a number. It can be renamed and used in
  expressions; `set_parameter` with a value, an expression or a unit is
  refused. `sketch.set_dimension` on the dimension makes it driving, and
  the reference becomes its model parameter under the same name;
  `sketch.set_driven` makes a driving dimension's own parameter its
  reference, keeping the name.

## Radius and diameter switched in place

- A driving dimension's value is scaled: a plain number by 2 or 0.5 (`10
  mm` becomes `20 mm`), an expression wrapped as `2 * (…)` or `0.5 * (…)`
  (`base + 2 mm` becomes `2 * (base + 2 mm)`), a bare parameter name as
  `2 * name`. The definition's `"switched": true` says the switch put the
  factor there: switching back takes off only that factor (`2 * (base + 2
  mm)` back to `base + 2 mm`), never one of the user's own (`2 * (w)` typed
  for a radius becomes `2 * (2 * (w))` and back `2 * (w)`), and never two
  stacked. A new value set for the dimension (`sketch.set_dimension`) or
  Make Driven clears it.

## One sketch dimension label per offset distance

`sketch.set_dimension` of a distance dimension sets the offset's distance
as `sketch.edit_offset` with `distance` does (the offset, every one of its
distance dimensions and a Symmetric pair's other side follow; a negative
number is refused as Edit Offset refuses it). The app draws one label per
`offset` in sketch mode and with Show Dimensions
([app/COMMANDS.md](../../../app/COMMANDS.md#one-sketch-dimension-label-per-offset-distance-mitcad3468)).

## Tangent distance from a line that cuts the circle

- **Made driving.** `sketch.set_driven` with `driven: false`, or
  `sketch.set_dimension` with a value, on such a driven dimension whose
  value is negative makes it `inside` first: it then drives the depth,
  starting from the depth it measures. Its reference parameter becomes its
  parameter as before, now reading the positive depth; when other
  parameters use it, the result's `notes` say so ("the dimension now
  measures how far the circle reaches across the line, a positive value:
  what uses its value reads that from now on"), with the parameters in the
  note's detail.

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

## 3D sketches: `spatial_sketch` and `sketch3d`

| Command | Fields | Result |
|---|---|---|
| `sketch3d.create` | `support` (default `xy`; `xz`, `yz`, a construction plane `"F5"` or a planar face `{"face", "body"}`: the face's frame is stored in it as `placed`, see [A face sketch keeps its place when the face tilts](commands.md#a-face-sketch-keeps-its-place-when-the-face-tilts)), `name` (optional) | `uid`, `name` (`3DSketch1`) |
| `sketch3d.add_point` | `at` [x, y, z] (its coordinates may be expressions, mitcad#1912), `source` (optional: a source point the point is attached to, or a source curve or a face of a body it is put on; see "Linked references" and "Points on faces" below), `fixed` (default false: a Fix where it is) | `made` the point |
| `sketch3d.add_line` | `start`, `end` (point inputs: a new point's coordinates may be expressions, see [Point coordinates as expressions in 3D sketches](#point-coordinates-as-expressions-in-3d-sketches-mitcad1912)), `construction`, `axis` (`x`, `y` or `z`: the line stays along that frame axis) and `sense` (`positive`, the default, or `negative`: from start to end), `length` (a driving true length), `offsets` ([dx, dy, dz]: driving signed offsets from start to end, `null` leaves one free), `start_source`, `end_source` (attachments, as `add_point`'s `source`) | `made` the line, `start`, `end`; a new end starts where the axis and length or the offsets put it |
| `sketch3d.add_arc` | `mode`: `three_point` (`through` [x, y, z]: a position the arc passes, not stored), `center` (`center` point input, `normal` [x, y, z], or `normal_axis` alone for an axis's direction; a new end is placed on the arc's circle) or `tangent` (`from`: the line, arc or spline whose end `start` is; the arc continues it tangentially, in the plane of that tangent and `end`, with a `tangent` relation); `start`, `end` (point inputs), `construction`, `normal_axis` and `normal_sense` (`Keep Plane`: the normal along a frame axis), `radius`, `arc_length` (driving), `start_source`, `end_source` | `made` the arc, `center`, `start`, `end`; it runs counter-clockwise about its normal from start to end |
| `sketch3d.add_circle` | `center` (point input), `radius` (value), `normal` [x, y, z] or `normal_axis` (with `normal_sense`: kept along that axis), or `plane` (`xy`, `yz` or `zx`: bound to the plane square to that axis, mitcad#1550), `through` (existing points held on it), `dimension` (default true: a driving radius dimension; false: the radius is a plain number and only starts the solve), `diameter` (the dimension and `radius` a diameter), `construction` | `made` the circle |
| `sketch3d.add_spline` | `points` (point inputs), `degree` (left out: a cubic through the points, chord-length parameters; given: a B-spline by these control points, clamped uniform knots, weights 1), `closed` (fit points only: periodic through the first point), `ends` ([start, end] of an open fit-point spline: `natural`, the default, or `free`), `construction` | `made` the spline, `spline_points` its points in order; a fit-point spline's hidden control points are the solver's, not addressable |
| `sketch3d.add_constraint` | `constraint`: as in the definition without `id`: `coincident` (`a`, `b`: points), `fix` (`point`; `at` left out: where it is now), `attach` (`point`, `source`), `align` (`line`, `axis`, `sense`), `point_on` (`point`, `curve`: a line between its ends, an arc's full circle, a spline within its range), `midpoint` (`point`, `curve`: a line or an arc), `tangent` (`a`, `b`: curves, `at`: their shared point; `sense` left out: taken from the geometry and then kept), `equal` (two lines' lengths or two arcs' or circles' radii), `normal_align` (`curve`, `axis`, `sense`: an arc's or circle's free normal), `on_sketch_plane` (`points`: their elevation groups join the sketch's one On Sketch Plane relation), and `parallel`, `perpendicular`, `symmetric`, `concentric`, `curvature` and `on_plane` (see "3D relations and dimensions" below, mitcad#1661) | `made` the relation (the On Sketch Plane relation it joined); in-plane relations are a converted sketch's only and refused |
| `sketch3d.add_dimension` | `dimension`: as in the definition without `id` and `value`: `length` (`line`), `offset` (`a`, `b`: points, `axis`: the signed `b - a`), `radius`, `diameter`, `arc_length` (`curve`), `spline_length` (`curve`: driving or driven, mitcad#1661), `angle` (`a`, `b`: two lines, or a line and an arc or circle whose normal is the direction, or two normals; radians strictly between 0 and pi, a person's value in degrees; no intersection implied, mitcad#1661), `tangent_magnitude` (`curve`: an open spline, `end`: `start` or `end`; `abs(C'(t))` in its parameter, the stored tangent's length, mm; a fit-point spline's end must be free or held by a tangency or curvature continuity, mitcad#1661); `value` (default: what it measures now), `driven` (default false; a driven one takes no `value`; it gets a read-only reference parameter `d<n>` that the features after the sketch and the sketch's own driving dimensions may use, mitcad#1661) | `made` the dimension; a driving one's value is a parameter owned by the sketch, or the named parameter given |
| `sketch3d.set_dimension` | `dimension` (`k3`), `value` | a number or expression changes its own parameter, a parameter's name binds it to that parameter, `name = expression` renames its parameter and sets it; a value that uses the dimension's own parameter keeps that parameter as a user parameter, and its bare name only moves it there (result `user_parameters` and `notes`, as `sketch.set_dimension`'s; see [Values](commands.md#values)); a driven one becomes driving; undo step `Edit Dimension in 3DSketch1` |
| `sketch3d.set_driven` | `dimension`, `driven` (default true) | driven: it only measures, its parameter goes when nothing else uses it; driving: at its measured value |
| `sketch3d.set_construction` | `curves`, `construction` (default true) | |
| `sketch3d.fix` | `points`, `fixed` (default true) | Fix where each point is now; `fixed: false` (Unfix) removes the Fix only, an attachment stays (`removed`) |
| `sketch3d.detach` | `points` | removes each point's attachment, or its Point on Curve and Midpoint relations with reference curves (a reference curve nothing uses any more goes with them); the point stays where it is, free as far as the other relations allow (`removed`) |
| `sketch3d.release_from_plane` | `points` | their elevation groups (coincident points, a plane-bound curve's points) leave the On Sketch Plane relation, which goes when it is empty; `released`: the representatives taken out |
| `sketch3d.release_plane` | `curves` (plane-bound arcs and circles, as a converted sketch has them) | `Release Plane`: the normal starts along its axis and is free from then on |
| `sketch3d.remove` | `items` (`p3`, `c4`, `k5`), `dependents` (default false) | relations and dimensions, then curves (with their own relations; their points stay where another curve or relation uses them), then points; a point that a curve or relation not listed uses is refused naming them, unless `dependents`; a relation that only lists a point in a plane (`on_sketch_plane`, `on_plane`, a plane-bound shape's) is no use of it: the point leaves its list and the others stay (mitcad#1834) |
| `sketch3d.drag` | `points` [{`point`, `to` [x, y, z]}], `tangents` [{`curve` (an open fit-point spline), `end` (`start` or `end`), `to` [x, y, z]: the wanted end tangent C'(t), the spline's parameter running from 0 to 1}] (mitcad#1526: a tangent handle's drag, at an end that is free or held by a tangency; a natural end is refused), at least one of the two; `preview` (default false) | pulls the points and the end tangents toward the targets as far as the relations allow (soft goals: no relation is stored; a tangent reached is kept with the spline as its `tangents`), one undo step `Drag in 3DSketch1`; `preview`: only `points` (every point where it would go), `curves` (each curve's `geometry` as the query gives it, where the drag would take it) and `status`, nothing changes |
