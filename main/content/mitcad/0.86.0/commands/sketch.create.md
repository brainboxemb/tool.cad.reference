{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.create",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.create.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.create.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.create.json)

## Native command JSON Schema

Adds a planar sketch at the timeline marker. Result: uid, name. Its reference: model\_reference \{"command": "sketch.create"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.create" ` | Yes |  |  |
| ` context ` | ` string ` | No | Where the active component is seen (its first occurrence path when left out) |  |
| ` frame ` | ` object ` | No | Its own frame on the plane |  |
| ` name ` | ` string ` | No | Its name; default the next Sketch\<n\> |  |
| ` occurrence ` | ` string ` | No | Where the plane was picked: the occurrence path of another component's plane |  |
| ` origin ` | ` string \| object ` | No | Its origin on the plane (mitcad#3204): "face\_center" of a planar face, \{"vertex", "body"\}, \{"edge", "body"\} (a circle's center, a line's middle) or \{"point": "F7"\}; default the plane's own |  |
| ` plane ` | ` string \| object ` | No | Its plane: xy (the default), xz, yz, a construction plane "F5", a planar face \{"face", "body"\}, or a curved face \{"face", "body", "developed": \{"angle"\}\} |  |
| ` project_face ` | ` boolean ` | No | On a planar face: its outline projected into the sketch, linked (result: projected) | default: ` false ` |
| ` upright ` | ` boolean ` | No | Without frame: the frame that shows the design upright | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.create"
  },
  {
    "cmd": "sketch.create",
    "name": "Profile",
    "plane": "xz"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a planar sketch at the timeline marker. Result: uid, name. Its reference: model_reference {\"command\": \"sketch.create\"}.",
  "examples": [
    {
      "cmd": "sketch.create"
    },
    {
      "cmd": "sketch.create",
      "name": "Profile",
      "plane": "xz"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.create"
    },
    "context": {
      "description": "Where the active component is seen (its first occurrence path when left out)",
      "type": "string"
    },
    "frame": {
      "description": "Its own frame on the plane",
      "type": "object"
    },
    "name": {
      "description": "Its name; default the next Sketch<n>",
      "type": "string"
    },
    "occurrence": {
      "description": "Where the plane was picked: the occurrence path of another component's plane",
      "type": "string"
    },
    "origin": {
      "description": "Its origin on the plane (mitcad#3204): \"face_center\" of a planar face, {\"vertex\", \"body\"}, {\"edge\", \"body\"} (a circle's center, a line's middle) or {\"point\": \"F7\"}; default the plane's own",
      "type": [
        "string",
        "object"
      ]
    },
    "plane": {
      "description": "Its plane: xy (the default), xz, yz, a construction plane \"F5\", a planar face {\"face\", \"body\"}, or a curved face {\"face\", \"body\", \"developed\": {\"angle\"}}",
      "type": [
        "string",
        "object"
      ]
    },
    "project_face": {
      "default": false,
      "description": "On a planar face: its outline projected into the sketch, linked (result: projected)",
      "type": "boolean"
    },
    "upright": {
      "default": false,
      "description": "Without frame: the frame that shows the design upright",
      "type": "boolean"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "sketch.create",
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
| `sketch.create` | `plane` (default `xy`; `xz`, `yz`, a construction plane `"F5"`, `{"face": …, "body": …}` or a curved face `{"face": …, "body": …, "developed": {"angle": …}}`, see [Sketches on cylindrical and conical faces](#sketches-on-cylindrical-and-conical-faces)), `frame`, `name` (optional), `occurrence` and `context` (optional: a plane of another component, see [Geometry of other components](commands-2.md#geometry-of-other-components)), `upright` (default false; see [An upright sketch frame](#an-upright-sketch-frame)), `project_face` (default false: on a planar face, its outline projected into the sketch, linked, in the same undo step; see [The face's outline in a sketch on a face](#the-faces-outline-in-a-sketch-on-a-face)) | result `uid`, `name`; with `project_face`, `projected` (the outline's entities) or `warnings` (why it was not projected) |

### Identities and names > A face sketch keeps its place when the face tilts

So when an edit places a sketch on a planar face (`sketch.create`,
Redefine Sketch Plane onto another face, a sketch added or pasted with a
face plane), the edit's recompute finds the frame by the default rule and
the plane stores it in the same undo step: `"plane": {"face": …, "body":
…, "placed": {"origin": [..], "x_axis": [..], "y_axis": [..]}}`, in the
sketch's component's coordinates (for another component's face, after
the move into them). At every later evaluation the placed frame is
carried onto the face as it is then, the way the face moved:

- tilted (the planes meet in a line, a draft's hinge): turned about that
  line by the angle between the two normals, so the sketch's curves go
  where the tilt takes the face, on the same side of it for a tilt of
  either sign;

- moved along its normal (parallel planes, an extrusion made longer):
  moved along the normal, the same frame the default rule gives;

- as it was placed: the placed frame itself.

- A client may give `placed` itself (`sketch.create`, Redefine Sketch
  Plane): the frame is then carried from it from the start. A developed
  plane takes none, and a frame whose axes lie along each other is
  refused.

### Feature definitions > sketch

- `frame` (optional): the sketch's own frame in the plane's frame,
  `{"origin": [x, y, z], "x_axis": [..], "y_axis": [..]}` in the plane
  frame's (x, y, normal) coordinates; imports keep a file's exact sketch
  transform this way, and Create Sketch stores an upright frame this way
  (`sketch.create` with `upright`, below).

### Feature definitions > Profile selections

The `profiles` of extrude, revolve, sweep and helix select an area of
their sketch (mitcad#199), the same in a preview and in the feature:

- The face's edges and the outline a sketch got when it was made
  (`sketch.create` with `project_face`, a projection with
  `"automatic": true`) are **automatic boundaries**: geometry the user
  neither drew nor chose, which does not split what the user drew
  (mitcad#2197). The sketch's other profile curves (drawn curves, texts,
  projections the user made) are its **own curves**, and an **own area**
  is a region of the own curves alone, with its holes. An own area is one
  profile region whatever automatic boundaries cross it, keyed as without
  them: a circle across the face's edge is one disc (`r{c5}`), a
  rectangle reaching past the face is one region with its holes, and a
  hole of the face inside it makes no hole in it. Outside every own area
  the automatic boundaries bound regions as above: the face's leftover
  around the shapes, a region closed by drawn lines and the face's edge,
  the face alone. A line across the face still splits it (a line closes no
  area), and so does an edge the user projected: a projection the user
  made is a choice. A 3D sketch on a face follows the same rule. There is
  no preference for it: the regions are part of the design. A reference to
  a piece the rule before made (a key with an automatic boundary inside an
  own area, as designs saved before mitcad#2197 have) still means that
  piece, found exactly and without a warning, so that saved designs keep
  their bodies; new picks take the own area. A face outline projected by
  hand, and the outline of a design saved before the flag existed (it
  cannot be told from a Project of the face as the sketch's first step),
  count as the user's. Curves of the automatic outline the user chose with
  `sketch.set_profile_boundary` (the projection's `boundaries`) are own
  curves too ([Profile Boundary](#profile-boundary-mitcad2551)).

#### Commands > Timeline and parameters > Feature names are not unique

Features may share a name: a sketch and the extrude made from it can both
be named `Holder` (`add_feature`, `sketch.create` and `rename_feature`
take a name in use; an empty name is refused). Default names
(`Extrude3`) still skip the names in use. The model's own references,
the timeline and the application go by uid; other names stay unique as
before (bodies, components, parameters, annotations, drawings).

## Sketch commands

Every `sketch.*` command but `sketch.create` names its sketch with
`"sketch": "F1"` and is one undo step (`Add Line to Sketch1`). An edit
works on a copy of the definition: the sketch is solved from the edited
positions with the current parameter values and the solution is stored.
An edit after which the sketch no longer solves is rejected, naming the
constraints in conflict, as is a constraint or driving dimension the
others already imply (add the dimension driven instead).

### Sketch commands > The face's outline in a sketch on a face

A sketch on a planar face of a body can start with the face's outline,
and a profile can be converted whole (mitcad#2051):

- `sketch.create` with `"project_face": true` on a planar face
  (`{"face": …, "body": …}`, also another component's with `occurrence`)
  projects the face's outline into the new sketch as `sketch.project`
  with the face as `source` and `"linked": true` does, in the undo step
  that adds the sketch (`Add Sketch2`). The result lists the outline's
  entities in `projected`; a projection that fails leaves the sketch
  empty, with the reason in `warnings`. Origin planes, construction
  planes and curved faces get nothing, and so does every call without
  the field (scripts, imports). Create Sketch in the application sets it
  from its Sketch preference. The outline is a linked projection of the
  face marked `"automatic": true` in the sketch's `projections` (saved
  with the design, mitcad#2197): like the face's own edges, its curves do
  not split an area the sketch's own curves close (see
  [Profile selections](#profile-selections)); a face outline the user
  projects with `sketch.project` has no mark and splits as any
  projection does. Project Again keeps the mark, Convert to Unlinked
  Sketch Geometry (which takes the projection away) drops it, and the converted
  curves are the user's from then on. `sketch.redefine_plane` keeps the
  projection (it stays a projection of the old face, which
  `sketch.clean_up_stale_projections` handles once that face is gone).

### Sketch commands > An upright sketch frame

`sketch.create` with `"upright": true` (and no `frame`; mitcad#692) gives
the new sketch the own frame (`frame`) that shows the design upright when
the sketch opens: the application looks along the frame's normal with the
sketch's y axis up, so the frame decides what is up on the screen. Create
Sketch in the application asks for it; scripts and other callers get the
plane's frame unless they ask.

### Sketch commands > Sketches on cylindrical and conical faces

`plane` in `sketch.create` (and `sketch.redefine_plane`) takes
`{"face": "F2:side(c1)", "body": "F2.b0", "developed": {"angle": 0.5}}`
(`body` optional, `angle` radians, default 0) for a cylindrical or conical
face of the bodies before the sketch:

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
  `placement` (`offset`, `x`, `y`, `angle`, `flip`) and a plane of
  another component (`occurrence`) are refused. A face that is neither
  cylindrical nor conical fails the sketch, its place the face.

- The `sketch` query has `surface` (null on a plane): `kind`
  (`cylinder`, `cone`), `axis` (`origin`, `direction`: a cylinder's at
  the sketch's y = 0 and along its y axis, a cone's at its apex where its
  radius grows), `radius` (a cone's at the sketch's origin), `half_angle`
  and `apex` (a cone), `internal` (the material outside: a bore's wall)
  and `frame`, the *carrier plane*: the sketch's frame (the query's
  `frame` too) is a plane parallel to the axis through the sketch's
  origin, the face's outward normal its normal; a sketch point is wrapped
  from it onto the face as Emboss wraps a sketch (the `emboss` section).
  The `profiles` query's regions and the sketch's own geometry are in
  these flat coordinates.

- **Projections** (`sketch.project`, linked or not) of edges and faces
  are their developments in the sketch: each point of the curve goes to
  the sketch point of the face's point nearest to it (the angle followed
  along the curve). A circle around a cylinder's axis, a helix on it and
  a line along it are lines; other curves are B-splines through their
  points (within 1e-7 of the radius); a point a point.

- **Body geometry** (`plane_geometry`, mitcad#3324): the face is the
  sketch's plane. The edges and vertices on it (within 1e-5 of the body's
  size: its end circles, straight edges along it) are listed as in the
  plane, as the developments `sketch.project` makes of them; with
  `out_of_plane` the others are listed developed too, with their heights
  above the face ([Out of the plane](commands-2.md#out-of-the-plane)).
  An edge or vertex with a point on a cylinder's axis has no development
  and is left out. `sketch.project` adds the developments themselves
  (`Document::push_projections`), as the evaluation then follows them; it
  used to add the projections along the carrier plane's normal, so that a
  curve whose development is another kind of curve (a cone's end circle, a
  spline) kept that projection with a warning.

## A sketch's origin on its plane

GitHub mitcad/Mitcad#775: a sketch on a face away from the design's
origin started at the origin's projection onto the face, so mirrors and
circular patterns about the face's middle needed a construction point or
plane first. A sketch keeps an `origin` chosen on its plane
(`mitcad_sketch::origin::SketchOrigin`, the sketch's definition):

```json
{"cmd": "sketch.create", "plane": {"face": "F2:end(r{c1})", "body": "F2.b0"},
 "origin": "face_center", "upright": true}
```

## Designs without bodies linked for their sketches and construction geometry

`insert_component` linked whole (no `parts`, `parameters` or `config`) of
a design whose features before its marker make no bodies (only
sketches and construction planes, axes and points; a linked design of
that kind inside it too) and that has at least one sketch or construction
feature takes it as a skeleton instead of refusing it as having no bodies
(`document/link_references.rs`):

- The link records them in `references`:
  `{"top": bool, "items": [{"occurrences": ["O2"], "source": "F1",
  "feature": "F9", "gone": bool}]}` (`occurrences` the design's path to the
  feature's component, empty for the root's or the one component's own).
  Other features pick them through the rules for geometry of other
  components (`sketch.create` and `sketch.project` with `occurrence`,
  intersections, policies).

## A sketch's curves in an IGES file

A wire path through a whole body, for wire EDM, laser engraving or a
cutting table (GitHub mitcad/Mitcad#1163), is a sketch on the cutting
plane with a whole-body section in it, written to a DXF or an IGES file:

1. A sketch on the plane that cuts the body (`sketch.create`; an offset
   or tilted construction plane where no origin plane cuts it).

## Geometry of other components

A sketch belongs to its component and lies in that component's
coordinates, but its plane and its projections may be geometry of
another component (mitcad#100, `core/model/src/links.rs`): a planar face,
a construction plane or an origin plane, and edges, faces and vertices to
project. Such geometry is named with where it was picked: `occurrence`,
the occurrence path from the root to its component (`"O1"`, `"O1/O4"`,
`""` for the root), and optionally `context`, the path the sketch's own
component is seen at (default: the first path to it). The model keeps
both as an `OccurrenceLink` (`{"source": "O1", "target": "O2"}`):

- `sketch.create` with `occurrence` stores the plane's link as the
  sketch's `plane_link`; `sketch.project` with `occurrence` moves the
  picked geometry into the sketch, and a linked projection keeps the link
  in its record (`projections[i].link`). Geometry in the sketch's own
  component needs no link, and none is stored for it.

## Redefine Sketch Plane

- `plane`: as `sketch.create` takes it (an origin plane, a construction
  plane `"F5"`, a planar face); left out, the sketch keeps its plane and
  only its placement changes. `occurrence` and `context` are as in
  `sketch.create` (mitcad#100): a plane of another component is linked
  (`plane_link`), from the sketch's component.

## Coordinate System

- **Its datum** is a plane with the frame (as a joint origin's): the
  `datum` and `datums` queries give `type` `plane`, `origin`, `x_axis`,
  `y_axis` and `normal` (Z). So everything that takes a plane with its
  frame takes it: a sketch on it (`sketch.create` with `"plane": "F5"`:
  the sketch's x and y along the frame's X and Y), a joint's or joint
  origin's geometry (the frame itself), Align's plane, and another
  coordinate system's `z_axis` (its Z).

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

### Mesh tools for reverse engineering > Mesh sections into sketches

`mesh_section` (`core/model/src/document/mesh_sections.rs`) cuts a mesh
body by a sketch's plane and puts the section into the sketch as its own
lines, arcs and circles; with `count` it makes a series of parallel
sections, a sketch each:

- `sketch`: the first section goes into it (its plane, in its frame); or
  `plane` (as `sketch.create` names one: `xy`, a construction plane
  `"F4"`, `{"face": …, "body": …}`): a new sketch on it in the active
  component. One of the two.
