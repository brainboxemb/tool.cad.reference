{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.redefine_plane",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.redefine_plane.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.redefine_plane.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.redefine_plane.json)

## Native command JSON Schema

Moves the sketch to another plane or face and places it there. Its reference: model\_reference \{"command": "sketch.redefine\_plane"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.redefine_plane" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` angle ` | ` number \| string ` | No | The turn on the plane; left out: kept: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` context ` | ` string ` | No | As in sketch.create |  |
| ` flip ` | ` boolean ` | No | Flipped |  |
| ` occurrence ` | ` string ` | No | As in sketch.create |  |
| ` offset ` | ` number \| string ` | No | The offset from the plane; left out: kept, a plain zero: none: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` origin ` | ` string \| object ` | No | Its origin on the plane, as sketch.create takes it, or "plane" for the plane's own; left out: kept on the same plane, dropped on another |  |
| ` plane ` | ` string \| object ` | No | The new plane, as sketch.create takes it; the sketch's own when left out |  |
| ` upright ` | ` boolean ` | No | On a new plane: the frame that shows the design upright | default: ` false ` |
| ` x ` | ` number \| string ` | No | The place along x; left out: kept: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` y ` | ` number \| string ` | No | The place along y; left out: kept: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.redefine_plane",
    "offset": 5,
    "plane": "xz",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves the sketch to another plane or face and places it there. Its reference: model_reference {\"command\": \"sketch.redefine_plane\"}.",
  "examples": [
    {
      "cmd": "sketch.redefine_plane",
      "offset": 5,
      "plane": "xz",
      "sketch": "F1"
    }
  ],
  "properties": {
    "angle": {
      "description": "The turn on the plane; left out: kept: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "cmd": {
      "const": "sketch.redefine_plane"
    },
    "context": {
      "description": "As in sketch.create",
      "type": "string"
    },
    "flip": {
      "description": "Flipped",
      "type": "boolean"
    },
    "occurrence": {
      "description": "As in sketch.create",
      "type": "string"
    },
    "offset": {
      "description": "The offset from the plane; left out: kept, a plain zero: none: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "origin": {
      "description": "Its origin on the plane, as sketch.create takes it, or \"plane\" for the plane's own; left out: kept on the same plane, dropped on another",
      "type": [
        "string",
        "object"
      ]
    },
    "plane": {
      "description": "The new plane, as sketch.create takes it; the sketch's own when left out",
      "type": [
        "string",
        "object"
      ]
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "upright": {
      "default": false,
      "description": "On a new plane: the frame that shows the design upright",
      "type": "boolean"
    },
    "x": {
      "description": "The place along x; left out: kept: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "y": {
      "description": "The place along y; left out: kept: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "sketch.redefine_plane",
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
| `sketch.redefine_plane` | `plane` (optional, as `sketch.create`; left out: the sketch keeps its plane), `occurrence`, `context` (as `sketch.create`), `offset`, `x`, `y`, `angle` (values: numbers or expressions, kept as the sketch's own parameters; left out: kept, a plain zero: none), `flip` (left out: kept), `upright` (on a new plane: the upright frame), `origin` (as `sketch.create`, or `"plane"` for the plane's own; left out: kept on the same plane, dropped on another) | the sketch moved to another plane or face and placed there, its 2D coordinates kept; a plane or origin made at or after the sketch, or one the sketch does not find, is refused and the document is unchanged; result `uid`, `name`, `plane`, `plane_link`, `placement`, `plane_changed`, `label`, `parameters`, `warnings`, `frame`, `origin`, and `failed_features`; one undo step `Redefine Plane of Sketch1` (see [Redefine Sketch Plane](#redefine-sketch-plane)) |

### Sketch commands > An upright sketch frame

- The frame is stored only when it differs from the plane's: a sketch on
  XY or a top face has none. The sketch keeps it as any own frame, also
  when its plane moves later. A stored own frame is never replaced by
  this rule: an existing or imported sketch keeps its own (an XZ sketch
  whose stored frame is x = -X, y = +Z, normal +Y opens from BACK, and
  its extrudes keep +Y). The command stays one undo step (`Add Sketch2`).
  `sketch.redefine_plane` with `upright` gives a sketch moved to a new
  plane the same frame, XZ's seen from FRONT too.

- Planes that keep their own frame: a coordinate system and
  a joint origin say their in-plane X and Y themselves, so `upright` is
  not applied on them, by `sketch.create` or `sketch.redefine_plane`: the
  sketch's x, y and normal are the frame's X, Y and Z, and no own frame is
  stored. The upright turn is applied on the origin planes, construction
  planes and faces as above; a developed face's sketch is upright already.

### Sketch commands > A sketch's origin on its plane

A sketch keeps an `origin` chosen on its plane
(`mitcad_sketch::origin::SketchOrigin`, the sketch's definition), so that
mirrors and circular patterns about a face's middle need no construction
point or plane first; left out, the plane's own origin (the design
origin's projection onto a face):

- `sketch.redefine_plane` takes `origin` too ([Redefine Sketch
  Plane](#redefine-sketch-plane)): an origin as above, or `"plane"` for
  the plane's own. Left out, the sketch keeps its origin on the same
  plane; on another plane the old one is dropped with the old own frame
  and the new plane's origin is chosen anew (give `origin` with `plane`).
  The sketch's own 2D coordinates stay; the features built on it and its
  linked projections follow at the recompute, as for any Redefine Sketch
  Plane. An origin made after the sketch is refused (`Sketch2 cannot take
  its origin from Point1: Point1 comes after Sketch2 in the timeline, …`),
  and one the sketch does not find (`Sketch2 cannot use this plane and
  origin: …`); the document is then unchanged. The result has `origin`
  (null without one). One undo step.

### Sketch commands > Redefine Sketch Plane

`sketch.redefine_plane` moves a sketch to another plane or planar face
and places it there: an offset along the plane's normal, a move in the
plane, a rotation about the normal and a flip. The sketch's geometry
keeps its own 2D coordinates; only its frame moves, and the features
built on it (extrudes, revolves, holes, sweeps, …) follow at the
recompute. One undo step, `Redefine Plane of Sketch1`.

```json
{"cmd": "sketch.redefine_plane", "sketch": "F1",
 "plane": {"face": "F2:end(r{c1})", "body": "F2.b0"}, "occurrence": "",
 "offset": "5 mm", "x": 10, "y": "Gap * 2", "angle": "30 deg", "flip": false,
 "upright": true}
```

- `offset`, `x`, `y` and `angle` are values (numbers or expressions with
  units, parameters by name): the sketch keeps them as its own parameters
  in `placement` (slots `placement.offset`, `placement.x`, `placement.y`,
  `placement.angle`), so a parameter moves the sketch and a later
  `sketch.redefine_plane` or the parameters table changes them. A value
  left out stays; a plain zero (`0`, `"0 mm"`, an expression without
  parameters that is zero) takes it away with its parameter. `flip` (left
  out: kept) turns the sketch over.

### Sketch commands > Sketches on round faces

`plane` in `sketch.create` (and `sketch.redefine_plane`) takes
`{"face": "F2:side(c1)", "body": "F2.b0", "developed": {"angle": 0.5}}`
(`body` optional, `angle` radians, default 0) for a cylindrical or conical
face of the bodies before the sketch (faces that are general cones and
cylinders: [Surface Loft to a point from curves or edges; sketches on
general cones and
cylinders](sweeps-surfaces.md#sketches-on-general-cones-and-cylinders)):

- **Where the sketch lies** is found again from the face at every
  evaluation, so it follows the face's radius, length, place and angle as
  a sketch on a planar face follows its face. The sketch's y axis runs
  along the face's axis, counted towards the design's +Z (else +Y, else
  +X, as Emboss's Along Axis counts); its origin is at the face's low end
  along that direction (a cone's at its other end when the low end is
  the apex), at `angle` about the axis from the reference direction
  across it (the design's X axis across the axis, else its Y axis),
  turned right-handed about the sketch's y axis. Its x axis runs to the
  right as the face is seen from outside the material (from the axis for
  a bore's wall), so a text reads the right way on the face.

- `upright` is ignored (the sketch is upright on the face); a `frame`, a
  `placement` (`offset`, `x`, `y`, `angle`, `flip`), an `origin` and a
  plane of another component (`occurrence`) are refused; a developed
  plane takes no `placed` frame. A face that is neither cylindrical nor conical fails the
  sketch, its place the face.

- The `sketch` query has `surface` (null on a plane): `kind`
  (`cylinder`, `cone`), `axis` (`origin`, `direction`: a cylinder's at
  the sketch's y = 0 and along its y axis, a cone's at its apex where its
  radius grows), `radius` (a cone's at the sketch's origin), `half_angle`
  and `apex` (a cone), `internal` (the material outside: a bore's wall)
  and `frame`, the *carrier plane*: the sketch's frame (the query's
  `frame` too) is a plane parallel to the axis through the sketch's
  origin, the face's outward normal its normal; a sketch point is wrapped
  from it onto the face as Emboss wraps a sketch
  ([emboss](sweeps-surfaces.md#emboss)). The `profiles` query's regions
  and the sketch's own geometry are in these flat coordinates. The
  `sketch_surface` query maps sketch points onto the face and back
  ([Sketch queries](#sketch-queries)).

- **Projections** (`sketch.project`, linked or not) of edges and faces
  are their developments in the sketch: each point of the curve goes to
  the sketch point of the face's point nearest to it (the angle followed
  along the curve). A circle around a cylinder's axis, a helix on it and
  a line along it are lines; other curves are B-splines through their
  points (within 1e-7 of the radius); a point a point.

- **Body geometry** (`plane_geometry`): the face is the sketch's plane.
  The edges and vertices on it (within 1e-5 of the body's size: its end
  circles, straight edges along it) are listed as in the plane, as the
  developments `sketch.project` makes of them; with `out_of_plane` the
  others are listed developed too, with their heights above the face
  ([Out of the plane](sketch-projections.md#out-of-the-plane)). An edge
  or vertex with a point on a cylinder's axis has no development and is
  left out. `sketch.project` adds the developments themselves
  (`Document::push_projections`), which the evaluation then follows.

### Sketch commands > Paste a sketch as a new sketch

`paste_sketch` copies a planar sketch and pastes it as a sketch of its
own, which Redefine Sketch Plane can then move to another plane while
the source stays where it is:

- **Its own parameters:** the parameters the source owns (its dimensions,
  the placement's values) are copied with their expressions: dimensions
  get the next free `d<n>` names, other own names the first free
  `name_1`, `name_2`…; an expression that uses another own parameter of
  the source uses the copy's. Driven dimensions stay reference
  parameters. The design's parameters the source uses (user parameters,
  another feature's dimensions) are shared. So editing a dimension of the
  copy, moving the copy with `sketch.redefine_plane`, or deleting it
  leaves the source, its parameters and the features that use it as they
  are; nothing uses the copy until a feature takes it.

### Projections > The face's outline in a sketch on a face

A sketch on a planar face of a body can start with the face's outline, and
a profile can be converted whole:

- The outline is a linked projection of the face marked `"automatic":
  true` in the sketch's `projections`, saved with the design: like the
  face's own edges, its curves do not split an area the sketch's own curves
  close (see [Profile selections](#profile-selections)); a face outline the
  user projects with `sketch.project` has no mark and splits as any
  projection does. Project Again keeps the mark, Convert to Unlinked Sketch
  Geometry (which takes the projection away) drops it, and the converted
  curves are the user's from then on. `sketch.redefine_plane` keeps the
  projection (it stays a projection of the old face, which
  `sketch.clean_up_stale_projections` handles once that face is gone).
