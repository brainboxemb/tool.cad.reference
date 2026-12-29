{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sketch.create",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/sketch.create.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/sketch.create.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/sketch.create.json)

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
| ` project_face_construction ` | ` boolean ` | No | With project\_face: the outline's curves are construction geometry, bounding no profile | default: ` false ` |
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
    "project_face_construction": {
      "default": false,
      "description": "With project_face: the outline's curves are construction geometry, bounding no profile",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.create` | `plane` (default `xy`; `xz`, `yz`, a construction plane `"F5"`, a planar face `{"face": …, "body": …}` (`body` optional; `placed`, a frame carried with the face, may be given, see [A face sketch keeps its place when the face tilts](core.md#a-face-sketch-keeps-its-place-when-the-face-tilts)) or a cylindrical or conical face `{"face": …, "body": …, "developed": {"angle": …}}`, see [Sketches on cylindrical and conical faces](#sketches-on-cylindrical-and-conical-faces)), `frame` (its own frame on the plane), `name` (optional; default the next `Sketch<n>`), `occurrence` and `context` (optional: a plane of another component, linked as `plane_link`, see [Geometry of other components](sketch-projections.md#geometry-of-other-components)), `upright` (default false; without `frame`: the frame that shows the design upright, see [An upright sketch frame](#an-upright-sketch-frame)), `origin` (optional: `"face_center"`, a vertex, an edge's centre or middle, or a construction point, see [A sketch's origin on its plane](#a-sketchs-origin-on-its-plane)), `project_face` (default false: on a planar face, its outline projected into the sketch, linked, in the same undo step; see [The face's outline in a sketch on a face](sketch-projections.md#the-faces-outline-in-a-sketch-on-a-face)), `project_face_construction` (default false: with `project_face`, the outline's curves are construction geometry, bounding no profile; see [The face's outline as construction geometry](sketch-projections.md#the-faces-outline-as-construction-geometry)) | adds a planar sketch at the timeline marker; one undo step `Add Sketch2`; result `uid`, `name`; with `project_face`, `projected` (the outline's entities) or `warnings` (why it was not projected); refusals of a plane or an origin as in [A sketch's origin on its plane](#a-sketchs-origin-on-its-plane) and [Sketches on cylindrical and conical faces](#sketches-on-cylindrical-and-conical-faces) |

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

#### Commands > Timeline and parameters > Feature names are not unique

Features may share a name: a sketch and the extrude made from it can both
be named `Holder` (`add_feature`, `sketch.create` and `rename_feature`
take a name in use; an empty name is refused). Default names
(`Extrude3`) skip the names in use. The model's own references,
the timeline and the application go by uid; other names are unique
(bodies, components, parameters, annotations, drawings).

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

#### Feature definitions > sketch > Plane, origin and frame of a sketch

- `frame` (optional): the sketch's own frame in the plane's frame,
  `{"origin": [x, y, z], "x_axis": [..], "y_axis": [..]}` in the plane
  frame's (x, y, normal) coordinates. Imports keep a file's exact sketch
  transform this way, and Create Sketch stores an upright frame this way
  (`sketch.create` with `upright`).

### Sketch-wide behaviour > A sketch's curves in an IGES file

A wire path through a whole body, for wire EDM, laser engraving or a
cutting table, is a sketch on the cutting plane with a whole-body section
in it, written to a DXF or an IGES file:

1. A sketch on the plane that cuts the body (`sketch.create`; an offset
   or tilted construction plane where no origin plane cuts it).

## Sketch commands

Every `sketch.*` command but `sketch.create` names its sketch with
`"sketch": "F1"` and is one undo step (`Add Line to Sketch1`). An edit
works on a copy of the definition: the sketch is solved from the edited
positions with the current parameter values and the solution is stored.
An edit after which the sketch does not solve is rejected, naming the
constraints in conflict, as is a constraint or driving dimension the
others already imply (add the dimension driven instead).

### Sketch commands > An upright sketch frame

`sketch.create` with `"upright": true` (and no `frame`) gives the new
sketch the own frame (`frame`) that shows the design upright when the
sketch opens: the application looks along the frame's normal with the
sketch's y axis up, so the frame decides what is up on the screen. Create
Sketch in the application asks for it; scripts and other callers get the
plane's frame unless they ask.

- Planes that keep their own frame: a coordinate system and
  a joint origin say their in-plane X and Y themselves, so `upright` is
  not applied on them, by `sketch.create` or `sketch.redefine_plane`: the
  sketch's x, y and normal are the frame's X, Y and Z, and no own frame is
  stored. The upright turn is applied on the origin planes, construction
  planes and faces as above; a developed face's sketch is upright already.

```json
{"cmd": "sketch.create", "plane": "F5", "upright": true,
 "frame": {"origin": [0, 0, 0], "x_axis": [0, 1, 0], "y_axis": [0, 0, 1]}}
```

Tests: `upright_frames_put_the_design_z_up` and
`a_plane_seen_from_a_side_turns_its_normal_there` (`core/sketch/src/def.rs`);
`sketch_coordinate_system_5469_tests.rs` (`core/model-tests/sketch`: a
coordinate system's and a joint origin's frame kept, its YZ and XZ planes
following it), `cli.coordinate_system_sketch_reported` (a reported design)
and `tools/ui-coordinate-system-sketch-test.sh` (the triad's lines).

### Sketch commands > A sketch's origin on its plane

A sketch keeps an `origin` chosen on its plane
(`mitcad_sketch::origin::SketchOrigin`, the sketch's definition), so that
mirrors and circular patterns about a face's middle need no construction
point or plane first; left out, the plane's own origin (the design
origin's projection onto a face):

```json
{"cmd": "sketch.create", "plane": {"face": "F2:end(r{c1})", "body": "F2.b0"},
 "origin": "face_center", "upright": true}
```

### Sketch commands > Redefine Sketch Plane

- `plane`: as `sketch.create` takes it (an origin plane, a construction
  plane `"F5"`, a planar face, a cylindrical or conical face with
  `developed`); left out, the sketch keeps its plane and only its
  placement changes. `occurrence` and `context` are as in `sketch.create`:
  a plane of another component is linked (`plane_link`), from the
  sketch's component. Moved onto another face, the sketch stores the
  face's frame as `placed` ([A face sketch keeps its place when the face
  tilts](core.md#a-face-sketch-keeps-its-place-when-the-face-tilts)).

### Sketch commands > Sketches on cylindrical and conical faces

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

## One sketch per DXF layer

`sketch.import_dxf_layers` (Insert DXF's **One sketch per layer**) brings the chosen layers of a DXF drawing into new sketches, one
sketch per layer, each named as its layer, in one command:

| Field | Meaning |
| --- | --- |
| `plane`, `occurrence`, `context` | the plane of every new sketch, as `sketch.create`'s: an origin plane, a construction plane, a planar face (`{"face", "body"}`), and where it was picked |
| `path` | the `.dxf` file |
| `unit` | the unit of a drawing that names none: `mm` (default), `cm`, `m`, `in`, `ft`; a drawing's own unit wins |
| `at` | where the drawing's origin goes, in sketch coordinates, the same for every sketch (default [0, 0]); the application works it out once from the box of all the checked layers (Lower left corner, Center) |
| `layers` | the layers, one sketch each, in this order (required; a layer named twice makes one sketch). The reader's layer `0` is the layer of an entity whose file names none |

### Profiles > Profile selections

The `profiles` of extrude, revolve, sweep and helix select an area of
their sketch, the same in a preview and in the feature:

- The face's edges and the outline a sketch got when it was made
  (`sketch.create` with `project_face`, a projection with `"automatic":
  true`) are **automatic boundaries**: geometry the user neither drew nor
  chose, which does not split what the user drew. The sketch's other
  profile curves (drawn curves, texts, projections the user made) are its
  **own curves**, and an **own area** is a region of the own curves alone,
  with its holes.
  - An own area is one profile region whatever automatic boundaries cross
    it, keyed as without them: a circle across the face's edge is one disc
    (`r{c5}`), a rectangle reaching past the face is one region with its
    holes, and a hole of the face inside it makes no hole in it.
  - Outside every own area the automatic boundaries bound regions as above:
    the face's leftover around the shapes, a region closed by drawn lines
    and the face's edge, the face alone. A line across the face splits it
    (a line closes no area), and so does an edge the user projected: a
    projection the user made is a choice. A 3D sketch on a face follows the
    same rule. There is no preference for it: the regions are part of the
    design.
  - A key with an automatic boundary inside an own area (a piece of the own
    area that the boundary cuts, as some saved designs store) means that
    piece, found exactly and without a warning, so that those designs keep
    their bodies; new picks take the own area.
  - A face outline without the `automatic` mark counts as the user's: one
    projected by hand, and the outline of a design saved without the mark
    (it cannot be told from a Project of the face as the sketch's first
    step). Curves of the automatic outline the user chose with
    `sketch.set_profile_boundary` (the projection's `boundaries`) are own
    curves too ([Profile Boundary](#profile-boundary)).

### Projections > The face's outline in a sketch on a face

A sketch on a planar face of a body can start with the face's outline, and
a profile can be converted whole:

- `sketch.create` with `"project_face": true` on a planar face (`{"face":
  …, "body": …}`, also another component's with `occurrence`) projects the
  face's outline into the new sketch as `sketch.project` with the face as
  `source` and `"linked": true` does, in the undo step that adds the sketch
  (`Add Sketch2`). The result lists the outline's entities in `projected`;
  a projection that fails leaves the sketch empty, with the reason in
  `warnings`. Origin planes, construction planes and curved faces get
  nothing, and so does every call without the field (scripts, imports).
  Create Sketch in the application sets it from its Sketch preference.

### Projections > The face's outline as construction geometry

`sketch.create` takes `"project_face_construction": true` beside
`"project_face": true`: the outline of the planar face ([The face's outline
in a sketch on a face](#the-faces-outline-in-a-sketch-on-a-face)) is
projected, linked, marked `"automatic": true` and in the undo step that
adds the sketch, but its curves are construction geometry, as
`sketch.project` with `"construction": true` makes them: the same
`construction` flag of the entities, saved with the design, no new kind of
geometry. Its points stay points. The curves follow the face when the body
changes and keep the flag; they bound no profile, so the sketch's profiles
are those the face's own edges and the sketch's curves bound (face-bounded
regions), as with the normal outline, whose curves do not split an area the
sketch's own curves close either. Without `project_face` the field adds
nothing; left out or `false`, the outline is normal geometry. The
application sends it while Project's saved Geometry Type is Construction
(app/COMMANDS.md, "Project's face outline and Geometry Type settings").

## Geometry of other components

A sketch belongs to its component and lies in that component's
coordinates, but its plane and its projections may be geometry of another
component (`core/model/src/links.rs`): a planar face, a construction plane
or an origin plane, and edges, faces and vertices to project. Such
geometry is named with where it was picked: `occurrence`, the occurrence
path from the root to its component (`"O1"`, `"O1/O4"`, `""` for the
root), and optionally `context`, the path the sketch's own component is
seen at (default: the first path to it). The model keeps both as an
`OccurrenceLink` (`{"source": "O1", "target": "O2"}`):

- `sketch.create` with `occurrence` stores the plane's link as the sketch's
  `plane_link`; `sketch.project` with `occurrence` moves the picked
  geometry into the sketch, and a linked projection keeps the link in its
  record (`projections[i].link`). Geometry in the sketch's own component
  needs no link, and none is stored for it.

### Feature definitions > coordinate_system

- **Its datum** is a plane with the frame (as a joint origin's): the
  `datum` and `datums` queries give `type` `plane`, `origin`, `x_axis`,
  `y_axis` and `normal` (Z). So everything that takes a plane with its
  frame takes it: a sketch on it (`sketch.create` with `"plane": "F5"`:
  the sketch's x and y along the frame's X and Y, also with `upright`, and
  its YZ and XZ planes as own frames: [An upright sketch
  frame](sketch-geometry.md#an-upright-sketch-frame)), a joint's or joint
  origin's geometry (the frame itself), Align's plane, and another
  coordinate system's `z_axis` (its Z).

### Bodies > Designs without bodies linked for their sketches and construction geometry

`insert_component` linked whole (no `parts`, `parameters` or `config`) of a
design whose features before its marker make no bodies (only sketches, 3D
sketches, Curve Through Points curves and construction planes, axes and
points; a linked design of that kind inside it too) and that has at least
one of them takes it as a skeleton:

- The link records them in `references`: `{"top": bool, "items":
  [{"occurrences": ["O2"], "source": "F1", "feature": "F9", "gone":
  bool}]}` (`occurrences` the design's path to the feature's component,
  empty for the root's or the one component's own). Other features pick
  them through the rules for geometry of other components (`sketch.create`
  and `sketch.project` with `occurrence`, intersections, policies).

## Insert Sheet Parts

Insert Sheet Parts (the Sheet Parts tab's **Insert Sheet Parts…**) makes
sheet parts, each in a component of its own, from a 2D drawing (DXF, DWG or
SVG) of flat parts: a cut sheet of a laser, a router's or a boat builder's
panels. It is two commands, so that the closed profiles can be chosen by
hand in between, as Extrude's profiles are picked in a sketch:

| Command | Fields | Result |
| --- | --- | --- |
| `sheet.insert_source` | `path` (a `.dxf`, `.dwg` or `.svg` file), `plane`, `occurrence`, `context` (as `sketch.create`'s), `unit` (of a DXF or DWG drawing that names none: `mm` by default, `cm`, `m`, `in`, `ft`), `scale` (an SVG drawing's, 1 by default), `at` (where the drawing's origin goes in the sketch, [0, 0] by default), `layers` (the layers read; all when left out), `bend_layers` (layers of bend lines: read as construction lines), `gap_tolerance` (mm, 0 to 10, 0.01 by default), `name` (the sketch's; `<file> Sheet` by default) | `sketch`, `name`, `format`, `unitless`, `curves`, `record`, `layers`, `regions`, `automatic`, `bend_lines`, `texts`, `open_ends`, `duplicates_removed`, `gaps_closed`, `warnings`; undo step `Insert Sheet Parts from <file>` |
| `sheet.parts_from_sketch` | `sketch` (the source sketch), `profiles`, `layers`, `thickness`, `material`, `process`, `bend_radius`, `bend_lines`, `texts`, `keep_layout` (false), `layout_margin` (mm, 10), `same_shapes` (true), `with_source_step` (false) | `components`, `parts`, `parameters`, `layout`, `source`, `warnings`; undo step `Insert Sheet Parts` (with `with_source_step` the source step's) |

## When components were made and copied

```json
{"cmd": "copy_occurrence", "occurrence": "O1"}
{"cmd": "copy_occurrence", "occurrence": "O1"}
{"query": "timeline"}
→ {"marker": 3, "marker_entries": 3, "entries": [
     {"occurrence": "O1", "kind": "new_component", "name": "Bolt:1", "component": "C1",
      "parent": "C0", "position": 3, "before_marker": true},
     {"occurrence": "O2", "kind": "paste", "name": "Bolt:2", …},
     {"occurrence": "O3", "kind": "paste", "name": "Bolt:3", …}], "features": […]}
{"cmd": "set_marker", "position": 3, "entries": 2}
{"cmd": "sketch.create"}
```

The new sketch is after Bolt:2's entry and before Bolt:3's.

### Mesh tools for reverse engineering > Mesh sections into sketches

`mesh_section` (`core/model/src/document/mesh_sections.rs`) cuts a mesh
body by a sketch's plane and puts the section into the sketch as its own
lines, arcs and circles; with `count` it makes a series of parallel
sections, a sketch each:

- `sketch`: the first section goes into it (its plane, in its frame); or
  `plane` (as `sketch.create` names one: `xy`, a construction plane
  `"F4"`, `{"face": …, "body": …}`): a new sketch on it in the active
  component.
