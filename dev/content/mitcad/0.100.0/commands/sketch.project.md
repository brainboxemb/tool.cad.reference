{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.project",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.project.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.project.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.project.json)

## Native command JSON Schema

Projects edges, faces, vertices, a whole body's outline (body without source) or another sketch's geometry into the sketch as fixed reference entities. Its reference: model\_reference \{"command": "sketch.project"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.project" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` assembly_link ` | ` boolean ` | No | While the design is edited in place: an edge, face or vertex of the assembly around it stays linked to the assembly's file (implies linked) | default: ` false ` |
| ` body ` | ` string ` | No | The body of a topological source (F2.b0), or the body to project whole |  |
| ` construction ` | ` boolean ` | No | The new curves are construction geometry | default: ` false ` |
| ` context ` | ` string ` | No | Where the active component is seen |  |
| ` keep_source ` | ` boolean ` | No | Without linked: the source is remembered, so that sketch.set\_projection\_link can link the projection later; not for a section | default: ` false ` |
| ` linked ` | ` boolean ` | No | Follows its source when the model changes | default: ` false ` |
| ` occurrence ` | ` string ` | No | Another component's geometry: the occurrence path that shows it |  |
| ` position ` | ` string ` | No | A saved assembly Position (its name or id): another component's edge, face or vertex, picked with occurrence, is seen and stays where that Position puts it (implies linked) |  |
| ` section ` | ` boolean ` | No | Where the sketch's plane cuts the source instead | default: ` false ` |
| ` source ` | ` string \| object ` | No | An edge, face or vertex name of a body before the sketch, \{"sketch": "F1", "curve": "c4"\}, \{"sketch": "F1", "point": "p3"\}, \{"sketch": "F1"\} or \{"feature": "F5"\}, or an open edge of a surface body \{"body": "F2.b0", "free\_edges": \{"opening": \{"faces": \[...\]\}, "at": \[\[x, y, z\]\]\}\} (not as a section); left out for a whole body: its outline along the sketch's normal or, with section, its section |  |
| ` unlink_if_moved ` | ` boolean ` | No | With linked, while the sketch is edited: geometry that a later feature (a joint) moves relative to the sketch's component is projected where it is shown, without the link, instead of refused; notes say so | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.project",
    "linked": true,
    "sketch": "F3",
    "source": {
      "curve": "c4",
      "sketch": "F1"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Projects edges, faces, vertices, a whole body's outline (body without source) or another sketch's geometry into the sketch as fixed reference entities. Its reference: model_reference {\"command\": \"sketch.project\"}.",
  "examples": [
    {
      "cmd": "sketch.project",
      "linked": true,
      "sketch": "F3",
      "source": {
        "curve": "c4",
        "sketch": "F1"
      }
    }
  ],
  "properties": {
    "assembly_link": {
      "default": false,
      "description": "While the design is edited in place: an edge, face or vertex of the assembly around it stays linked to the assembly's file (implies linked)",
      "type": "boolean"
    },
    "body": {
      "description": "The body of a topological source (F2.b0), or the body to project whole",
      "type": "string"
    },
    "cmd": {
      "const": "sketch.project"
    },
    "construction": {
      "default": false,
      "description": "The new curves are construction geometry",
      "type": "boolean"
    },
    "context": {
      "description": "Where the active component is seen",
      "type": "string"
    },
    "keep_source": {
      "default": false,
      "description": "Without linked: the source is remembered, so that sketch.set_projection_link can link the projection later; not for a section",
      "type": "boolean"
    },
    "linked": {
      "default": false,
      "description": "Follows its source when the model changes",
      "type": "boolean"
    },
    "occurrence": {
      "description": "Another component's geometry: the occurrence path that shows it",
      "type": "string"
    },
    "position": {
      "description": "A saved assembly Position (its name or id): another component's edge, face or vertex, picked with occurrence, is seen and stays where that Position puts it (implies linked)",
      "type": "string"
    },
    "section": {
      "default": false,
      "description": "Where the sketch's plane cuts the source instead",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "source": {
      "description": "An edge, face or vertex name of a body before the sketch, {\"sketch\": \"F1\", \"curve\": \"c4\"}, {\"sketch\": \"F1\", \"point\": \"p3\"}, {\"sketch\": \"F1\"} or {\"feature\": \"F5\"}, or an open edge of a surface body {\"body\": \"F2.b0\", \"free_edges\": {\"opening\": {\"faces\": [...]}, \"at\": [[x, y, z]]}} (not as a section); left out for a whole body: its outline along the sketch's normal or, with section, its section",
      "type": [
        "string",
        "object"
      ]
    },
    "unlink_if_moved": {
      "default": false,
      "description": "With linked, while the sketch is edited: geometry that a later feature (a joint) moves relative to the sketch's component is projected where it is shown, without the link, instead of refused; notes say so",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "sketch.project",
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
| `sketch.project` | `source`: an edge, a face (its outline seen along the sketch's normal: its boundary edges without the seams off the outline, and its silhouettes; see [Projecting a curved face](sketch-projections.md#projecting-a-curved-face)) or a vertex of the bodies before the sketch (left out for a whole `body`: its outline seen along the sketch's normal, see [Projecting a whole body](sketch-projections.md#projecting-a-whole-body), or its section), or a curve or point of an earlier sketch, `{"sketch": "F1", "curve": "c4"}` / `{"point": "p3"}`, or `{"sketch": "F1"}` for all its curves (see [Projecting another sketch](sketch-projections.md#projecting-another-sketch)), or a curve feature's curve `{"feature": "F5"}`, or an open edge of a surface body `{"body", "free_edges": {"opening", "at"}}` (see [Project and Blend Curve take open edges of surface bodies](sketch-projections.md#projecting-an-open-edge-of-a-surface-body)), or a construction plane, axis or point or an origin datum, `{"datum": "F5"}` / `{"datum": "z"}` (a guide line or a point, see [Construction planes, axes and points as sketch references](construction-measure.md#construction-planes-axes-and-points-as-sketch-references)); `body` (optional; none for a sketch's geometry or a datum); `linked` (default false); `occurrence` and `context` (optional: geometry of another component, see [Geometry of other components](sketch-projections.md#geometry-of-other-components)); `section` (default false: a face's or a body's section curves, or the crossing points of an edge or of another sketch's curves, instead; see [Section curves in sketches](sketch-projections.md#section-curves-in-sketches)); `construction` (default false: the new curves are construction geometry, see [Projected curves as construction geometry](sketch-projections.md#projected-curves-as-construction-geometry)); `keep_source` (default false: without `linked`, the source is remembered so that the projection can be linked later; not for a section; see [Projection Link of projected geometry](sketch-projections.md#projection-link-and-reused-geometry)); `unlink_if_moved` (default false: with `linked`, geometry that a later feature moves relative to the sketch's component is projected where a sketch edit shows it, without the link, instead of refused; see [Geometry a later feature moves](sketch-projections.md#geometry-a-later-feature-moves)); `assembly_link` (default false: while the design is edited in place, a pick of the assembly around it stays linked to the assembly's file; implies `linked`; see [Assembly projections and Freeze Projection](sketch-projections.md#assembly-projections-and-freeze-projection)); `position` (a saved assembly Position, by name or id: another component's geometry picked with `occurrence` is seen where that Position puts it; implies `linked`; see [Positions of an assembly](assemblies.md#positions-of-an-assembly)) | fixed reference entities, a curve or point the same as another of the source once; a planar B-spline seen edge on is the line between its extreme points, as a conic is; a linked projection follows its source when the model changes, each entity the fresh curve of its kind most like it (`by_geometry` in its record); a projection without `by_geometry` (imports, files written before it was kept) follows only a source whose curves come back of the same kinds, in the same order and joined the same way, or the same curves listed in another order or from another start, only moved or resized (each pairs with one of its kind, none is left over and nothing tears), and otherwise keeps its geometry and warns; one that cannot follow is repaired by [Project Again](sketch-projections.md#project-again); joined to the projected geometry already in the sketch, see [Projected outlines and their offsets](sketch-projections.md#projected-outlines-and-their-offsets) |

#### Feature definitions > sketch > Projections stored in a sketch

- `projections`: linked projections, `{"source": "<edge, face or
  vertex>", "body": "F2.b0", "entities": ["p7", "p8", "c9", …]}`; the
  entities follow the source when the model changes (`sketch.project`).
  - The stored positions are those of the last edit of the sketch; the
    evaluation moves them (a large move in steps of a tenth of the
    sketch's size; in steps of less than half its shortest aligned
    distance between two points only when those turn that distance
    round). The `sketch` query shows them moved and the next edit stores
    them.
  - Geometry constrained to them keeps the side it has in the stored
    sketch, whatever the size of the move: the solve takes every
    orientation choice where the stored positions have the geometry (the
    side of a `point_line_distance`, `line_distance` or
    `tangent_distance`, of an offset's distances and of a tangency, an
    angle's quadrant) and starts from the moved projection, so that a
    point 0.5 mm from a projected edge that moved 0.5 mm toward it follows
    the edge instead of ending up on its other side.
  - The entities are listed as `sketch.project` makes them, each curve
    after its points (a line's start and end in the source's direction, an
    arc's centre, start and end); a circle keeps its `start_angle` (an
    import's seam) when it follows. Each entity follows the source's
    current curve of its kind most like it (its points and sizes; in the
    order the kernel lists them when that is as good), so a projection may
    hold only some of its source's curves. An entity that finds none keeps
    its last geometry and the sketch has a warning, as does a projection
    whose source is gone. An entity the same as another of its projection
    follows the same curve.
  - `"section": true` marks section curves: where the sketch's plane cuts
    the source face, or the points where it crosses the source edge or
    another sketch's curve ([Section curves in
    sketches](sketch-projections.md#section-curves-in-sketches)).
  - `"outline": true` marks a face's outline: its entities follow the face
    as the sketch's normal sees it, its silhouettes included ([Projecting a
    curved face](sketch-projections.md#projecting-a-curved-face)).
  - `"source": {"whole_body": true}` is the whole `body`: its entities
    follow the outline of all it covers ([Projecting a whole
    body](sketch-projections.md#projecting-a-whole-body)).
  - `"chain": ["E{…}", …]` (an import's): the edges the source edge
    continues into, in order; the entities are one curve, the projection
    of the edges joined end to end into one B-spline (exactly; a line is
    raised to the splines' degree), for a curve the model splits into
    pieces, such as a thread's helix of an edge per turn. A piece gone, or
    pieces that do not meet within 1e-4 mm, lose the source.
  - `"part": [a, b]` (an import's): the part of the source's curve (or of
    the chain's joined curve) the entities follow ([Projections of a part
    of an
    edge](sketch-projections.md#projections-of-a-part-of-an-edge)).
  - `"after": "F7"` (an import's; with `body` and a face, edge or vertex
    as `source`): the source as the earlier feature F7 left the body (the
    shape the last feature up to and including F7 set), not as the
    features after it changed it before the sketch, as an imported
    document's external geometry names an element of a feature's own
    shape. A body no feature up to F7 set loses the source, and F7 must
    come before the sketch.
  - `"automatic": true` marks the face's outline the sketch got when it
    was made; its `"boundaries": ["c12", …]` are the outline's curves
    chosen to bound profiles as own curves ([Profile
    Boundary](sketch-projections.md#profile-boundary)).

### Sketch-wide behaviour > The work steps of a sketch

- **Recording.** Every `sketch.*` command whose edit makes items records
  them as one step: its `id` (`s<n>`, one more than the largest in the
  sketch), its `kind` (the command's name without `sketch.`:
  `rectangle`, `add_line`, `project`, `fillet`, `add_constraint`,
  `add_dimension`, `add_text`, `paste`, `import_svg`, `explode_text`, …;
  `intersect` for a `sketch.project` with `section`, `split` for a
  `sketch.break` with `mode` `point`) and the ids of the items, texts
  (`t<n>`) among them. The command's answer names it: `"step": "s3"`. A
  command that makes nothing (a drag, a new value) records none.

### Sketch-wide behaviour > A sketch's curves in an IGES file

A wire path through a whole body, for wire EDM, laser engraving or a
cutting table, is a sketch on the cutting plane with a whole-body section
in it, written to a DXF or an IGES file:

2. The section of the whole body: `sketch.project` with `body` and
   `section` (no `source`; linked by default in the application), the
   application's Create › Project / Intersect › Intersect with the body
   picked in the Browser. Every curve where the plane cuts the body's
   faces goes into the sketch, outlines and the contours of holes alike,
   without picking edge by edge.

### Sketch commands > Sketches on round faces

`plane` in `sketch.create` (and `sketch.redefine_plane`) takes
`{"face": "F2:side(c1)", "body": "F2.b0", "developed": {"angle": 0.5}}`
(`body` optional, `angle` radians, default 0) for a cylindrical or conical
face of the bodies before the sketch (faces that are general cones and
cylinders: [Surface Loft to a point from curves or edges; sketches on
general cones and
cylinders](sweeps-surfaces.md#sketches-on-general-cones-and-cylinders)):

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

- **Paths** (Sweep, Pipe, a sweep's guide rail, Helix, ...) and curves of
  the sketch taken into other sketches (`sketch.project` of a sketch's
  curve or point) are the curves on the face: lines along a cylinder's
  axis or a cone's generator, circles and arcs around the axis, helices,
  and B-splines through the points of other curves (within 1e-7 of the
  radius).

### Sketch commands > Blend Curve in a sketch

  The edge is projected into the sketch first, as `sketch.project` makes
  it (`Document::project_blend_end`): linked unless `linked` is false
  (then a fixed copy whose source is remembered); another component's
  edge through `occurrence1` / `occurrence2`, the occurrence path that
  shows it. An edge projected before gives the curve the sketch has
  already. `at1` / `at2` of a model edge is where it was picked, `[x, y,
  z]` in its component's coordinates; it is moved into the sketch as the
  edge is, and the blend joins the projected curve's end nearer it. Of a
  sketch curve it is `[x, y]` in sketch coordinates. The projections and
  the blend are one undo step, `Blend Curve in <sketch>`; a refusal of
  either (an edge that projects to a point, closed curves, ends that
  meet) leaves the design as it was. The answer is the blend's (`made`:
  the spline). How an open edge is projected: [Projecting an open edge of
  a surface body](sketch-projections.md#projecting-an-open-edge-of-a-surface-body).

#### Feature definitions > reference_faces, reference_edges > Names of a reference's curves

A curve a `reference_faces` copies from an edge bounds no face, so it
cannot be named by two faces as other edges are. It carries a name of its
own instead, `<F>:curve(<edge>)` (the edge as the source lists it), wrapped
by the source's instance as the source's faces are: the curve of source j
is `<F>:inst<j+1>(<F>:curve(<edge>))`, and its edge name is the pair of
that name, as a seam's is the pair of its face:

- `features::reference_geometry::curve_edge` makes it. The body's edges
  list it (a pick of the curve in the view is named so), and any input
  that takes edges of a body takes it: a sweep's, pipe's or loft's path or
  rail `{"body": "F7.b0", "edges": ["E{…}"]}`, `sketch.project` and
  Intersect with it as `source`, a selection set.

## Projections

How `sketch.project` and the edits of projected geometry behave. The
commands' fields are their rows in the Sketch commands table of
[sketch-geometry.md](sketch-geometry.md); a sketch's `projections` records
are described there too ([Projections stored in a
sketch](sketch-geometry.md#projections-stored-in-a-sketch)).

### Projections > Projecting a curved face

`sketch.project` of a face gives the face as it is seen along the sketch's
normal, its outline (`Kernel::face_outline`,
`geometry/src/face_outline.cpp`), not only its boundary edges.

### Projections > Projecting a whole body

`sketch.project` with a `body` and neither `source` nor `section` gives the
outline of the whole body as it is seen along the sketch's normal, wherever
the sketch's plane lies (`Kernel::body_outline`,
`geometry/src/body_outline.cpp`):

```json
{"cmd": "sketch.project", "sketch": "F5", "body": "F2.b0", "linked": true}
```

- The curves are closed loops round what the body covers, and one round each
  opening that a line along the normal passes through without meeting the
  body. Steps, blind pockets, seams and edges between two covered places
  give no curve. A line, circle or ellipse that other edges cut into pieces
  is one curve, and no curve comes twice.

- Lines, circles and ellipses are exact, also of a round edge seen edge on
  (the line it covers) or at an angle. The outline of a curved face is the
  one [Projecting a curved face](#projecting-a-curved-face) gives.

- `linked`, `keep_source`, `construction`, `occurrence`, `context`,
  `position` and `unlink_if_moved` as for a face. Link to Assembly
  (`assembly_link`) is refused: it takes faces, edges and vertices.

- One record in the sketch's `projections` (without a link and with
  `keep_source`, `unlinked_projections`): `"source": {"whole_body": true}`
  with the projection's `"body"`. Every evaluation works out the outline
  again from the body where it is then, and each entity follows the curve
  most like it. A curve that the outline gains later is not added: Project
  Again adds it.

- A surface body is taken too. Refused in words: a body that covers nothing
  because it is a surface seen edge on, a mesh body, and an outline that does
  not close.

- A 3D sketch's Convert does not keep such a projection linked.

### Projections > Projected outlines and their offsets

Projected geometry is joined so that an outline stays one chain, for
`sketch.offset` and Chain Selection:

- `sketch.project` joins the new entities to the projected geometry
  already in the sketch (`sketch/project.rs`, `join_existing`): a curve the
  same as one there is not added again (the result's `warnings` name it),
  and ends and loose points where an end or a loose point is are that
  point.
  - A linked projection joins only the entities of linked projections of
    the same body and link, an unlinked one only projected entities in no
    projection, so a static curve never ends on a point that follows a
    source.
  - Points of arcs are never shared between linked projections (a line
    takes either place when two sources part, an arc would not fit its
    centre then); an arc the same as one there is left out only when no
    other new curve ends on it.
  - A join that would make three non-construction curves end at one point
    is not made: a face projected beside one it shares an edge with keeps
    its own line on that edge, so that each outline stays a chain (Chain
    Selection stops where three curves meet). The curves the same as one in
    the sketch are weighed together: a face's outline projected again is
    left out whole, each curve with a warning that it is in the sketch
    already, since its neighbours that are left out too do not count as
    curves that would make three end at one point. A twin whose neighbours
    stay keeps its own line (a face beside a face projected before).
  - A projection that adds nothing gets no record. Within one projection,
    ends closer than half of 1e-7 of its size share a point (a model's
    edges meet within its tolerance), as following allows.
  - With `construction` ([Projected curves as construction
    geometry](#projected-curves-as-construction-geometry)) a new curve is
    left out as the same as one there only when both are of the same kind.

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

### Projections > Projecting another sketch

`sketch.project` takes a curve or a point of an earlier sketch as its
`source`, in the form the [references to
geometry](core.md#references-to-geometry) give sketch entities:

```json
{"cmd": "sketch.project", "sketch": "F4", "source": {"sketch": "F1", "curve": "c3"}, "linked": true}
{"cmd": "sketch.project", "sketch": "F4", "source": {"sketch": "F1", "point": "p7"}}
{"cmd": "sketch.project", "sketch": "F4", "source": {"sketch": "F1"}, "linked": true}
```

- Any entity of the source sketch: lines, arcs, circles, ellipses and
  elliptical arcs, splines (by control points and through fit points) and
  points, construction and projected ones too. `{"sketch": "F1"}` without
  `curve` or `point` (a whole sketch picked in the browser) takes every
  curve of it, each as a projection of its own; its loose points are not
  curves and are left out. [Project Sketch Again](#project-sketch-again)
  brings such a whole sketch up to date.

- The geometry is where the source sketch's last evaluation solved it, in
  model space, projected along the sketch's normal onto its plane as body
  edges are: on the same plane an exact copy, on a parallel plane the same
  shapes, on an oblique plane lines shorter, circles and arcs ellipses and
  elliptical arcs, splines with their poles projected; a curve seen edge on
  is a line, a point stays a point. The entities are fixed reference
  geometry, joined to the projected geometry already there as
  [projections of model geometry](#projected-outlines-and-their-offsets)
  are, but only to that of the same source sketch.

- Linked (`"linked": true`), each entity's projection is recorded in the
  sketch's `projections` with the entity as its `source`: `{"source":
  {"sketch": "F1", "curve": "c3"}, "entities": [...], "by_geometry":
  true}`. Entity ids stay with a sketch's entities across its edits, so the
  record follows the same curve when the source sketch is edited, solved
  again or its parameters change: at every evaluation its entities take the
  fresh geometry, each the fresh curve of its kind most like it. A source
  entity removed from its sketch makes the projection lost, as a body edge
  that is gone: its entities keep their last geometry, the `sketch` query
  marks the record `"lost": true`, and the sketch warns `the projection of
  F1/c3 does not follow it: it is gone, ...` (messages name the entity
  `F1/c3`). Unlinked, the entities are fixed copies with no record.

- Order: only a sketch before the edited one in the timeline. A later
  sketch is refused (`Sketch3 (F3) comes after Sketch2 (F2) in the
  timeline; only the curves and points of a sketch before it can be
  projected`), so no sketch follows one that follows it; a linked
  projection whose source the timeline later puts after it fails the
  sketch's check, as a reference to a later feature does. The sketch's own
  geometry is refused (`a sketch does not project its own geometry`), as is
  an entity the sketch does not have (`Sketch1 has no c99`) and a `body`
  with a sketch's geometry. With `"section": true` the entities are where
  the sketch's plane crosses the curves ([Section curves in
  sketches](#section-curves-in-sketches)).

- Another component's sketch, and a sketch of a component placed more than
  once, come through `occurrence` and `context` as its bodies' edges do
  ([Geometry of other components](#geometry-of-other-components)): the
  record keeps the link and the geometry is moved by the occurrence's
  placement. Without the occurrence such a sketch is refused (`Sketch1 is a
  sketch of A, not of …; pick it where an occurrence of A shows it`).

- In the design file the source of a projection of model geometry is the
  name's text; a sketch entity's source is the object above. A copied
  sketch's projection of a copied sketch names the copy.

### Projections > Section curves in sketches

`sketch.project` with `"section": true` adds the curves where the sketch's
plane cuts a face (`source`, a face name; every face of a name without
`#k`) instead of the face's projected boundary:

```json
{"cmd": "sketch.project", "sketch": "F5", "source": "F2:side(c3)", "body": "F2.b0",
 "linked": true, "section": true}
```

- The fields are `sketch.project`'s: `body`, `linked`, and `occurrence` and
  `context` for a face of another component ([Geometry of other
  components](#geometry-of-other-components)); the sketch's plane is moved
  into that component's coordinates, cut there, and the curves moved back.

- The kernel cuts each face by itself (`Kernel::section_curves`,
  `geometry/include/mitcad/geometry/sketch_ref.hpp`): a line, circle or
  ellipse per piece; B-spline pieces that meet end to end where no other
  piece ends (a thread's faces cut along its axis) become one B-spline,
  exactly. The curves come in as `sketch.project` makes entities: fixed
  reference geometry, ends that meet sharing a point.

- A linked section is recorded as a projection with `"section": true` in
  the sketch's `projections`; it is recomputed from the body at every
  evaluation and its entities follow it as a linked projection's do (each
  the fresh curve of its kind most like it; one that finds none keeps its
  last geometry and the sketch warns). A face the plane does not cut any
  more is a lost source.

- An edge (Intersect): `source` an edge name; the entities are points where
  the plane crosses the edge (every edge of a name without `#k`;
  `Kernel::section_points`, OCCT's section of the edge by the plane): a
  point where it passes through or touches the plane, the ends of an edge
  or a piece of it lying in the plane. Linked, the record is a projection
  with `"section": true` whose source is the edge, and its points follow
  the fresh crossings.

- Another sketch's curve or point: `source` as in [Projecting another
  sketch](#projecting-another-sketch),
  without `body`; the entities are the points where the plane crosses the
  curve where its sketch solved it (`sketch::project::plane_crossings`:
  lines and conics exactly, splines and helices by sign changes refined by
  bisection; a curve lying in the plane gives its ends, a point on the
  plane itself), in the curve's order. A single curve the plane does not
  cross is refused (`the sketch's plane does not cross c4 of Sketch1`); of
  a whole sketch, the curves it does not cross are left out. Linked, each
  is a projection with `"section": true` whose source is the curve, and its
  points follow the fresh crossings when the source sketch changes. One
  edit, one undo step (`Section Curves to Sketch2`). The application's
  Intersect sends it for another sketch's curves and points, or a whole
  sketch picked in the browser.

- A whole body (Intersect): no `source`, `body` given. The kernel cuts all
  of the body's faces (`section_curves` without a face) and the pieces come
  in grouped by the face they lie on: each face's pieces are a section of
  that face of their own (linked: one projection record per face, as a
  face's section would be), a B-spline joined across faces one of its first
  face with the others as its `chain`, and pieces on faces without names
  unlinked. One edit, one undo step (`Section Curves to Sketch1`). Each
  record follows its face; a face the body gains later in the plane adds
  nothing.

- Refused: a vertex (`a section's source is a face, an edge or a body`); a
  face or edge that is not before the sketch or that the plane does not cut
  (`the sketch's plane does not cut it (or nothing named so is before the
  sketch)`); a body the plane does not cut (`the sketch's plane does not
  cut the body`); `sketch.project` without `source` and without `body`
  (`needs a source`). A `body` without `source` and without `section` is
  [projected whole](#projecting-a-whole-body).

### Projections > Projecting an open edge of a surface body

An open edge of a surface body (an edge of one face only, a free edge) has
no topological name, so a projection keeps it as a Blend Curve end does: by
its opening and a point on it. `source` of `sketch.project` may be the free
edge in the form a Blend Curve end and a Composite Curve pick keep:

```json
{"cmd": "sketch.project", "sketch": "F3", "linked": true,
 "source": {"body": "F2.b0",
            "free_edges": {"opening": {"faces": ["F2:side(c1)"]}, "at": [[20, 0, 5]]}}}
```

- `free_edges`: `opening` (`faces`, `index`, as the surface features'
  openings) and exactly one point `at` (in the coordinates of the body's
  component; one point written bare, `[x, y, z]`, is taken too), which
  picks the opening's free edge nearest it. No `faces` narrowing; a whole
  opening (no point) is refused in words.

- The body is the source's `body` or the command's `body`; both given, they
  are the same body.

- `linked`, `keep_source`, `construction`, `occurrence` and `context` as
  for a named edge. Not as a section (`section`), not in a saved Position
  (`position`) and not with Link to Assembly: refused in words.

- The projection is stored in the sketch's `projections` (or, unlinked with
  `keep_source`, `unlinked_projections`) with `"body": "F2.b0"` and
  `"source": {"free_edges": {"opening": {...}, "at": [[x, y, z]]}}`. Each
  recompute of the sketch finds the opening again on the body (by its faces
  and index), and its free edge nearest the point
  (`Kernel::opening_curves`), so the projection follows the surface when it
  changes. An opening or edge that is gone leaves the projection with a
  warning where the sketch's last edit left it (its stored definition), as
  a named source that is gone does. Copying the sketch with the surface
  renames the opening's faces; Reorient Design turns the point. A 3D
  sketch's Convert does not keep such a projection linked (refused in
  words).

- `sketch_curve_ends` and the Blend Curve feature take this form; the
  `at` of `OpeningEdgesRef` reads one bare point too, as the application
  names a picked free edge. `sketch.blend_curve` takes such an edge (and a
  named one) as an end and projects it first ([Blend Curve in a
  sketch](sketch-geometry.md#blend-curve-in-a-sketch)).

### Projections > Projected curves as construction geometry

`sketch.project` takes `construction` (default false): the new curves are
construction geometry, guides that bound no profile, in the same edit (one
undo step) as the projection. Project sends it when the sketch's
Construction (X) mode is on.

```json
{"cmd": "sketch.project", "sketch": "F4", "source": {"sketch": "F1"}, "linked": true, "construction": true}
{"cmd": "sketch.project", "sketch": "F3", "source": "F2:top", "body": "F2.b0", "construction": true}
```

### Projections > Projection Link and reused geometry

```json
{"cmd": "sketch.project", "sketch": "F2", "source": {"sketch": "F1", "curve": "c5"},
 "linked": false, "keep_source": true}
{"cmd": "sketch.set_projection_link", "sketch": "F2", "entities": ["c9"], "linked": true}
```

- **`sketch.project` with `keep_source`** (default false): without
  `linked`, the projection is made as an unlinked one (fixed reference
  geometry, joined to the unlinked projected geometry there) and its record
  goes to the sketch's `unlinked_projections`, so that its link can be
  turned on later. Ignored with `linked`, a `position` or `assembly_link`
  (linked anyway) and for a section. Without it an unlinked projection
  records nothing.

- **`reused`** in `sketch.project`'s answer (with or without a link): the
  sketch's entities the projection used instead of new ones, the curves it
  left out as the same (`a curve is in the sketch already: not projected
  again`) and the points its new curves end on or its new points joined.
  `entities` stays the new entities only. The application's per-pick
  Project keeps them when another pick is taken back.

### Projections > Project Again

`sketch.project_again` (`sketch/again.rs`) repairs a linked projection
that did not follow its source at the last evaluation: one that kept its
geometry (`kept`: its curves do not match the source's) or has entities
that found nothing like them (`unfollowed`) or that match nothing of the
source (`stale`). Its source must be there (a `lost` one is for [Clean Up
Stale Projections](#clean-up-stale-projections)). The projection is made
anew from the source's curves as that evaluation found them, as
`sketch.project` makes it (joined to the other projections of the same
body, `by_geometry` from then on), and what the sketch tied to its old
entities goes with them where that is unambiguous:

- the old outline is laid over the new one (its bounds moved and scaled
  onto the new outline's), so that an outline that moved or was resized
  covers itself;

- an old curve goes to the new curve of its kind (a circle and an arc count
  as one kind) that covers the most of it: the new curves nearest to more
  than half of 17 points along it, new curves on one line or one circle
  counted together (an arc split in two goes to its larger piece); a curve
  no new one covers so goes nowhere;

- a point of such a curve goes to the new curve's point in the same role (a
  line's end, either way round; an arc's centre and ends), another point to
  the new point nearest to where it lies; each only within a tenth of the
  new outline's size, and the nearest only when no other new point is
  within twice its distance;

- a constraint or dimension on them moves with them when every one of its
  entities of the projection moves (one that needs an arc's ends or length,
  as Arc Length or Midpoint, stays off an arc that became a circle), and so
  do the ends of the user's curves on its points and an offset whose curves
  all go one to one to curves of their kind; constraints that then say
  nothing (two arcs Equal that became one circle) go;

- a new entity that takes the place of old ones takes the lowest of their
  ids, so that the regions keep their names where their outline is the
  same; a region whose name changes and that a later feature uses is a
  warning;

- the old entities go; one that something still needs (a constraint or a
  dimension that did not move, a pattern, an offset or a text, a curve of
  the user's ending on a point that did not move) stays outside the
  projection, a curve as a construction reference, listed in `kept` with
  what holds it, so that nothing is dropped silently; points the
  projection shares with another projection stay as they are;

- the whole is one undo step; the sketch must solve after it, or it is
  refused.

### Projections > Project Sketch Again

Brings a whole earlier sketch projected into a sketch up to date with that
sketch: a master sketch of a parent component projected into sketches of
its child components, or a sibling's sketch. A whole sketch projected
(`sketch.project` with `source: {"sketch": "F1"}`) is one linked
projection per curve. Evaluation follows a curve that changes (a dimension
of the master sketch); a curve added to the source afterwards has no
projection, and one taken out of it leaves its last geometry with a
warning.

### Projections > Project far from the sketch's origin

`sketch.project` (and every path that goes through
`Document::push_projections`: other sketches' curves, Intersection Curves,
the automatic face outline, the bodies' references that snaps and
dimensions materialize), Project Again and the following of linked
projections decide whether two projected curves or points are the same by
the size of the projected geometry, not by its distance from the sketch's
origin. The tolerance is each step's relative one (`SAME` = 1e-7 for
repeats and joins, `MATCH` = 1e-6 for following, 1e-6 for Project Again's
supports) of the diagonal of the box around the geometry (at least 1 mm),
plus a floating-point allowance of 1e-11 of its distance from the origin
(`project::tolerance`, `core/sketch/src/project.rs`). So 215 km from the
origin (a body extruded from a DXF drawing at its own coordinates, or a
sketch whose origin is there) a bore's two silhouettes 16 mm apart stay
two, the edges of an extrusion picked one at a time each come in, and short
lines stay lines:

- a line is a point when it is shorter than 1e-7 of its own length (seen
  end on), plus the allowance;

- the ends of a projection's curves share a point within 1e-9 of the
  largest curve's size plus the allowance (far from the origin the ends of
  curves that meet differ by more than 1e-9 of their size);

- a spline is seen edge on within 1e-9 of its size plus the allowance;

- the face outline's own point tolerance (`kSamePoint`,
  `geometry/src/face_outline.cpp`) has the same allowance of the points'
  distance from the model origin.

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

- Without `occurrence`, another component's body fails the sketch (`body
  F3.b0 (from Extrude2) belongs to A; …`), a construction plane of another
  component is refused, and `sketch.project` refuses a body of another
  component (`… is a body of A, not of B; pick it where an occurrence of A
  shows it`).

### Geometry of other components > Assembly projections and Freeze Projection

```json
{"cmd": "sketch.project", "sketch": "F4", "source": "F1:import(3)", "body": "F1.b0",
 "occurrence": "O5", "linked": true, "assembly_link": true}
{"cmd": "sketch.freeze_projection", "sketch": "F4", "entities": ["c7"]}
{"query": "assembly_projections", "base": "/designs", "design": "/designs/part.mitcad"}
{"query": "assembly_projection_sources", "requests": […], "check_names": false}
{"cmd": "update_assembly_projections", "assembly": "holder.mitcad",
 "file": "/designs/holder.mitcad", "sources": […], "repair": false}
```

An update goes in three steps: the design's `assembly_projections` query
says what each projection needs; the assembly's document answers it with
`assembly_projection_sources`; the design takes the answer with
`update_assembly_projections`.

- **`sketch.project` with `assembly_link`** (implies `linked`): the
  projections of the assembly around the design that the command made are
  kept as the sketch's `assembly_projections` instead of being frozen, in
  the command's undo step; the answer has `assembly_projections` (how many)
  and a line in `in_place_notices`.
  - A record holds `assembly` (the assembly's file, relative to the
    design's folder when it is in the design's project, as a link path is
    recorded; rewritten by Save As as links are), `component` (the linked
    component in the assembly that stands for the design), `edited` (the
    placement of it the design was edited in: the first one, the reference
    from then on), `occurrence`, `body` and `source` (the source's
    placement, body and face, edge or vertex by the **assembly's** names,
    found by geometry, below), `outline`, `target` (the design's occurrence
    path to the sketch's component), `transform` (from the source body into
    the design, as the last update found it), `names` (the placements'
    names, which a repair checks) and `entities`.
  - The entities are fixed reference entities: they keep their last
    geometry at every evaluation; their ids stay through updates, so
    profiles, constraints and features on them stay. A vertex's entity is a
    fixed reference point.
  - Refused in words, the projection taken back: outside the mode; a
    section (Intersect), a chain or anything but a body's edge, face or
    vertex (`only edges, faces and vertices of the assembly's bodies can be
    linked to the assembly …`); geometry of another placement of the design
    itself (a second component linked from the same file) or an assembly
    the design itself links (`linking this geometry would make a circular
    reference …`), or geometry made from the design through other designs
    (below); an assembly not saved, or outside the design's project. The
    design policy's Reference Others applies as to any linked projection: a
    Component design must allow it for the reference.
  - Without `assembly_link` a pick of the assembly is fixed.

## Body geometry in a sketch's plane

`{"query": "plane_geometry", "sketch": "F3"}`
(`document/plane_geometry.rs`) lists the edges and vertices of the visible
bodies before the sketch that lie in its plane, in sketch coordinates:
what the sketch Dimension tool picks and the drawing tools snap to, each
projected (`sketch.project`, linked) only when a dimension or a point is
made from it. The answer is an array:

```json
[{"source": "E{F2:end(r{…})|F2:side(c1[c4,c2])}", "body": "F2.b0", "kind": "line",
  "geometry": {"start": [-30, -20], "end": [30, -20]}},
 {"source": "V{F2:end(r{…})|F2:side(c1[c4,c2])|F2:side(c2[c1,c3])}", "body": "F2.b0",
  "kind": "vertex", "geometry": {"at": [30, -20]}}]
```

- `source`, `body` and `occurrence` are what `sketch.project` takes to
  project the item; `occurrence` (the occurrence path from the root, as in
  [Geometry of other components](#geometry-of-other-components)) only for a
  body of another component, which counts at each occurrence that shows it,
  moved into the sketch's coordinates, and only when the design policy lets
  the sketch reference that component's geometry. The sketch's own
  component's bodies come once, without `occurrence`.

- `kind`: `vertex` (`geometry.at`), or the sketch entity type the edge
  projects to ([Projected edges stored as
  splines](#projected-edges-stored-as-splines)), `line`, `circle`, `arc`, `ellipse`, `elliptical_arc` or
  `spline`, with `geometry` as the `sketch` query gives a curve's (a
  circle's or an arc's `center` is where a centre pick lies).

- An edge counts when every point of it is in the plane within the model's
  linear tolerance (1e-6 times the body's size, at least 1e-6 mm): a line's
  ends, a conic as a whole (an arc of a circle that leaves the plane meets
  it in two points only), a B-spline's poles. Edges the kernel names none
  for are left out. A vertex counts when its point is in the plane.

- The kernel lists a body's named edges with their curves at once, by index
  (`Kernel::named_edge_curves`: what `Kernel::curves_of` gives for each
  edge's name, without resolving the names back; a kernel without it lists
  `Kernel::edges` and asks `Kernel::curves_of` each name), and its vertices
  with their names and points (`Kernel::indexed_element`); the coplanarity
  test is the model's. A body whose bounding box does not reach the plane
  is skipped. Its enclosing box (`Kernel::enclosing_box`, cheap and kept by
  the shape) is tested first: one that stays off the plane by its own
  tolerance needs no tight box, which the kernel works out at a cost on
  first use (seconds for an assembly of hundreds of bodies); the answer is
  the same, since the tight box lies inside it (`cli.plane_geometry_bodies`
  compares both forms). For a body the plane may cross, the tight box, whose
  size the tolerance grows with, is asked for only by an edge or vertex
  farther from the plane than a 1 mm body's tolerance and no farther than
  the enclosing box's.

- Visibility is the model's (the body and every occurrence on its path
  shown, as the `instances` query's `visible`); the Sketch Palette's Above
  Sketch, cleared, only cuts what the view draws, so the edges in the
  plane stay in the answer.

- A sketch on a cylindrical or conical face ([Sketches on round
  faces](sketch-geometry.md#sketches-on-round-faces)):
  its face is its plane. An edge counts when its points (a line's ends and
  seven points between them, 25 points of another curve) lie on the face's
  (unbounded) surface within 1e-5 of the body's size, a vertex when its
  point does; each is its development, as `sketch.project` makes it (an end
  circle of a cylinder a line once around it). A body whose enclosing box,
  as a ball about its middle, stays off the surface is skipped. Out of the
  plane the others are developed as well, an edge across the face, whose
  development has no length, as `kind` `point`; `path` holds the sketch
  points of the face's points nearest to theirs with their heights above
  the face along its outward normal there (a line's nine points), `height`
  that of its middle point. An edge or vertex with a point on a cylinder's
  axis has no development and is left out. The key (`plane_geometry_key`)
  also follows the face's size and place.

### Body geometry in a sketch's plane > Out of the plane

With `"out_of_plane": true` (the sketch Dimension tool) the answer also
lists every other named edge and vertex of the same bodies, after the items
in the plane (which come first, as without it). Each is what
`sketch.project` makes of it: projected onto the plane along its normal,
`kind` and `geometry` as above (a line as its line, a circle in a parallel
plane as its circle, a tilted one as an ellipse or a line, a vertex as its
point), and an edge along the normal (seen end on: a line whose projection
has no length) as `kind` `point` with `geometry.at`. Each also has:

```json
{"source": "E{…}", "body": "F2.b0", "kind": "line",
 "geometry": {"start": [30, -20], "end": [30, 20]},
 "in_plane": false, "height": -10,
 "path": [[30, -20, -10], [30, 20, -10]]}
```

- `in_plane`: false (the items in the plane have no such field);

- `path`: where it is, for a client that picks it where the view shows it:
  its points in sketch coordinates with their height above the plane along
  its normal (negative below), from its start to its end: a line's two
  ends, 25 points of a conic, a helix or a B-spline (its poles when its
  knots do not fit), a vertex's one point;

- `height`: a vertex's height, a conic's centre's, else that of the middle
  of `path` (where a client shows a circle's centre).

### Body geometry in a sketch's plane > Where the plane cuts the bodies

With `"section": true` (`Document::plane_section`,
`document/plane_geometry/section.rs`; `out_of_plane` is then ignored) the
answer is instead the curves where the sketch's plane cuts the same visible
bodies, in sketch coordinates: what the drawing tools snap to besides the
edges in the plane (a point on a section curve, its ends, the center of a
circular or arc section), each projected only when a point is placed
there, as the section of its face (`sketch.project` with `"section": true`
and the face as `source`, linked; [Section curves in
sketches](#section-curves-in-sketches)):

```json
[{"source": "F2:side0", "body": "F2.b0", "kind": "circle",
  "geometry": {"center": [40, 0], "radius": 11.18}, "section": true}]
```

- `source` is the face the curve lies on, `body` and `occurrence` as above;
  `kind` and `geometry` as for an edge (a line, circle, arc, ellipse,
  elliptical arc or spline), one item per piece (`Kernel::section_curves`
  of the whole body, cut where the body is: the sketch's plane moved back by
  an occurrence's link, the curves moved into the sketch's coordinates).

- Only bodies whose bounding box the plane crosses (within the model's
  linear tolerance, the cheap enclosing box tested first) are cut; a body
  the kernel cannot cut gives nothing. Pieces on faces without names and
  B-splines joined across faces (no single face's section gives them) are
  left out: no section of a face could follow them.

- A sketch on a face gets the face's outline too (the plane cuts the body
  there); the client lets the edges in the plane win.

- It is read as a job that gives way: a cancel stops it between bodies,
  between the faces of one and inside a face's section (the kernel's call
  runs under the job's monitor, `Kernel::interruptible`), and the query
  answers an error. Each body's section is kept once made (a side cache
  keyed by the body, its shape's version and the plane in the body's
  coordinates), also by a read that is cancelled, so the next read cuts
  only the bodies left and a slow section completes over a few edits. A
  read drops what it does not need any more: the sections of bodies
  changed, moved against the plane, hidden or out of its reach, and of
  another plane. A section the kernel cannot make is kept as nothing.

- The kernel cannot stop inside one face's intersection with the plane, so
  a body's section goes on past the cancel: it runs over a detached copy of
  the body on a thread of its own while the read waits, the cancel fails
  the read within milliseconds, and the next read of the same body and
  plane takes the section that went on (or waits for its rest) instead of
  starting it again. A section left for a body or plane the next read does
  not ask for is given up when that read starts another. The kernel's time
  limit (`MITCAD_KERNEL_TIME_LIMIT`) counts from the section's start; a
  section given up at it is kept as nothing.

- The [key](#the-key-of-a-sketchs-body-geometry) covers this answer as
  well: the same bodies and frame, the same section. A job that reads it in
  the background stops at a cancel between bodies.

## Geometry a later feature moves

While a sketch edit holds the placements (`set_marker` with
`hold_placements`, [Where a sketch edit shows the
components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)),
a feature after the sketch, a joint or a Move, may move another component
relative to the sketch's. A linked projection of its geometry would have it
where it is before that feature, away from where it is shown. So, for the
two components' geometry only when such a feature moves one against the
other (by more than the model's tolerance):

- `sketch.project` without `linked` makes the curves where the geometry is
  shown. `keep_source` remembers no source: linked later, they would leave
  that place.

- `sketch.project` with `linked` is refused (`a later feature, such as a
  joint, moves the picked geometry relative to the sketch's component, …:
  project it without Projection Link`), as a linked end of
  `sketch.blend_curve` on a model edge is. With `unlink_if_moved` true it
  is made as without `linked`, and `notes` (`note_messages`) say so.
  `position` (a saved Position) places both components itself: no change.

```json
{"cmd": "sketch.project", "sketch": "F5", "source": "E{F2:end(…)|F2:side(…)}",
 "body": "F2.b0", "occurrence": "O1", "linked": true, "unlink_if_moved": true}
→ {"entities": ["p1", "p2", "c3"], "notes": ["projected where it is shown, …"], …}
```

The curves are then on the geometry in the finished design too. Projections
the design already has are not changed. Without held placements (the marker
moved without `hold_placements`, or at the end of the timeline)
`sketch.project` works as before.

## Projected edges stored as splines

A body may store an edge that is a circle, an arc or a straight line as a
B-spline: a sheet that a later sheet feature builds again from its regions
stores the rims of its holes and its straight sides so. A sketch takes such
an edge as what it is:

- `sketch.project` of an edge, a face or an open edge gives a `circle`, an
  `arc` (with the edge's own ends) or a `line` for an edge that runs on one
  within 1e-6 mm, whatever the body stores, as the `edges` query with
  `geometry` reads it. `plane_geometry` lists it with that `kind`.

### Feature definitions > intersection_curve

- **In another component.** The curve is in its component's coordinates,
  as sketches and construction geometry are: a feature of another
  component that names it without a link is refused (`… is in Motor; a
  feature of Frame cannot use it`). A construction plane, axis or point
  takes it through its `datum_links` (`{"F5": {"source": "O1", "target":
  "O2"}}`), and a sketch's projection through the occurrence that shows it
  (`sketch.project` with `occurrence`, and `context`): the curve is moved
  into the feature's coordinates by the placements at its point of the
  timeline and follows when the occurrences move.

- **Projected into a sketch.** `sketch.project` with `"source": {"feature":
  "F5"}` projects the curve along the sketch's normal, its ends with it;
  with `"section": true` the points where the sketch's plane crosses it
  instead. Linked (the default for Project and Intersect), the projection
  records the source `{"feature": "F5"}` and follows the curve; the curve
  comes before the sketch, in its component, or in another one through
  `occurrence` (and `context`) as another component's sketch geometry is
  (the projection records the `link`). It takes no `body`. The sketch's
  Project and Intersect pick it in the view, on its Browser row or on the
  timeline (`app/COMMANDS.md`, "Intersection Curve").

#### Feature definitions > equation_curve > An equation curve through a Move or a projection, and a Pipe's near pass

- **Where the curve comes from.** A piece of a Sweep's or a Pipe's
  `path`, a Loft's rail or `centerline` is checked as a 3D Equation Curve
  when it is made from one (`path::equation_sources`): the curve itself
  (`{"feature": "F5"}`); a Move's moved curve (`{"feature": "F7"}`, a
  Move whose `curves` list it, copy or not, a Move of a Move too: each
  moved piece from the piece of the curve it moves, in the order of
  `curves`); or a curve of a planar sketch made by a linked projection of
  either of them (`sketch.project` with `{"feature": …}`, the path
  `{"sketch": …, "curves": [...]}`), also one a 3D sketch keeps in its
  planar records after `sketch3d.convert` (the path `{"spatial_sketch":
  …}`). A 3D sketch's own reference curve of the curve (`sketch3d.include`)
  is no path piece and is refused as such (`spatial_path::not_a_piece`).
  Each piece is checked as the feature reads it (moved, projected) with
  the source curve's tolerance; any other piece is not checked.

### 3D sketch commands > Linked references of 3D sketches

A 3D sketch's points and curves are sources too: of later 3D sketches, and
of a later planar sketch's `sketch.project` (`{"sketch": "F3", "curve":
"c4"}`, linked), which follows the 3D sketch's edits. An Intersection
Curve takes a 3D sketch's curves too ([3D sketch curves as
paths](#3d-sketch-curves-as-paths)).

#### 3D sketch commands > Linked references of 3D sketches > Sources of linked references

A source of the sketch's own component comes before the sketch in the
timeline (a later one is refused; one that uses the sketch, directly or
through other features, is refused as a link cycle: `F7 (F7) uses this 3D
sketch: a reference to it would make a link cycle`). Geometry of another
component is seen through its occurrence, as a planar projection's: in a
command give `"occurrence": "O1/O3"` (and `"context"`, as `sketch.project`
takes them) in the source, and the record keeps the `link` made from them
(`{"source": "O1/O3", "target": ...}`, none for the sketch's own
component); it follows that component's changes and the occurrences'
placements. A vertex or an edge renamed by a sketch change is found again
when that is unambiguous (a warning says so); an edge name that matches
several edges is refused (name one with `#k`). A lost source (a deleted or
suppressed feature, an entity gone from its sketch, a 3D sketch that does
not solve, a face gone) fails the sketch as a `reference` failure naming
the relation, keeping its definition: no point is silently detached and no
last geometry is kept.

#### Feature definitions > construction_plane, construction_axis, construction_point > Point at Body Center of Mass

A `construction_point` may stand at the center of mass of one body:
`{"type": "construction_point", "definition": {"type": "body_center",
"body": {"body": "<body>"}}}`. The point is the body's volume centroid as
the kernel measures it (`Kernel::mass_properties`' `center`), at uniform
density: the body's material is not used, so the point is the same with
and without one. It is found again on every recompute, so it follows
upstream edits of the body and Moves before it. A body of another
component is read through the point's `links`, as a face of another
component is ([Geometry of other components](#geometry-of-other-components)):
`"links": {"<body>": {"source": "<occurrence>"}}`, and the point follows
that occurrence's placement. The point is a point like the others:
`sketch.project` takes it (`{"datum": "<uid>"}`) and the planes and axes
through points take it.

#### Feature definitions > construction_plane, construction_axis, construction_point > Construction planes, axes and points as sketch references

`sketch.project` takes a construction plane, axis or point, or an origin
datum, as its `source`: `{"datum": "F5"}`, `{"datum": "z"}`, `{"datum":
"origin"}`. No `body`. The feature is a construction plane, axis or point
(or a joint origin or coordinate system, whose datum is a plane) before
the sketch in the timeline, in the sketch's component, or in another
component through `occurrence` (and `context`), as other geometry is
projected. What it adds (`crate::sketch::datum_project::datum_curves`):

| Source | Project (`section` false) | Intersect (`section` true) |
|---|---|---|
| point | a projected point where it falls on the plane along the sketch's normal | refused: `a construction point does not cross the sketch's plane: use Project to place it on the plane` |
| axis | a guide line along its direction in the plane, 100 mm long (`GUIDE_LENGTH`), its middle where the axis's origin falls on the plane; a point there when the axis is normal to the plane | the point where it crosses the plane; refused when it is parallel to the plane (`… is parallel to the sketch's plane, so it does not cross it`) or lies in it (`… lies in the sketch's plane, so there is no single point …`) |
| plane | refused: `a construction plane is not projected: use Intersect for the line where it crosses the sketch's plane` | a guide line along the line where the planes cross, 100 mm long, its middle at the point of that line nearest the plane's origin; refused for a parallel plane (`the construction plane is parallel to the sketch's plane, so they do not cross in a line`) and for the sketch's own plane (`the construction plane lies on the sketch's plane, so there is no single line where they cross`) |

### Bodies > Linked designs without bodies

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

- Built on in this design: a 3D sketch's points attached to linked
  construction points or linked 3D sketch points (`{"datum": …}` or
  `{"sketch": …, "point": …}` with `link`), a Pipe or Sweep along that 3D
  sketch's curves, `sketch.project` of a linked curve with `occurrence`, and
  a joint's origin on a linked point follow the skeleton. Its user
  parameters come too ([A linked skeleton's
  parameters](linked-designs.md#a-linked-skeletons-parameters)).
  A Pipe, a Sweep
  or a Loft also runs along a linked curve or 3D sketch itself through its
  `datum_links` ([Paths on another
  component](linked-designs.md#paths-on-another-component)).

#### Assembly datums and patterns > Editing a linked sub-assembly in place > Projections with keep_source from a design edited in place

This concerns `sketch.project` with `keep_source`
([Projection Link of projected geometry](sketch-projections.md#projection-link-and-reused-geometry))
while a design is edited in place (`begin_edit_in_place`):

- **A pick of the assembly** around the design (its `occurrence` in the
  occurrence that shows the assembly) without `assembly_link` is fixed
  where it is and remembers no source: no record goes to the sketch's
  `unlinked_projections`, as the design, which opens on its own, has no
  such source to follow later (`Document::push_projections`).

- **A pick of the design's own geometry** keeps its source.

- **The application's** per-pick Project sends `keep_source` with
  Preferences › Sketch's *Link projected geometry by default* off.

- **Test:** `core/model-tests/api/src/assembly_projection_3496_tests.rs`
  (`an_unlinked_pick_of_the_assembly_keeps_no_source`: the plate's face
  projected unlinked with `keep_source` by the part edited in place: its
  circle where the face is, no projection record of any kind).

### Assembly poses and positions > Positions of an assembly

```json
{"cmd": "drive_joint", "joint": "Slide", "values": {"tz": 40}}
{"cmd": "capture_assembly_position", "name": "Low"}
{"cmd": "drive_joint", "joint": "Slide", "values": {"tz": 120}}
{"cmd": "capture_assembly_position", "name": "High"}
{"cmd": "sketch.project", "sketch": "F9", "source": "F4:side(c1)", "body": "F4.b0",
 "occurrence": "O2", "position": "Low"}
{"cmd": "sketch.project", "sketch": "F9", "source": "F4:side(c1)", "body": "F4.b0",
 "occurrence": "O2", "position": "High"}
{"cmd": "set_projection_position", "sketch": "F9", "projection": 0, "position": "High"}
```

#### Assembly poses and positions > Positions of an assembly > Projections in a Position

- **Project in a Position:** `sketch.project` with `position` (Project,
  with the Position picked beside the source) projects an edge, a face or
  a vertex of another component's body, picked with `occurrence` (and
  `context`), or with `section` its section, seen where the Position
  places both occurrences and as it makes the body. Always linked; the
  projection's `link` keeps the Position's id (`{"source", "target",
  "position"}`), so another projection of the same edge in another
  Position is a curve of its own. Refused for another sketch's curves,
  construction planes, axes and points, intersection curves, geometry of
  the sketch's own component and together with `assembly_link`. Its
  Position is picked again with
  [`set_projection_position`](#positions-of-an-assembly).

### Flex items > The Flex feature: flex

- `links`, `datum_links`: the occurrence links of bodies and of
  construction features, sketches or derived parts (by their mount frames,
  `{"mount": "F7:mount(end_b)"}`) of other components that nodes are
  attached to, as a construction plane's (a body's or a feature's uid to
  `{"source", "target"}` paths). A caller need not write them: a node's
  `on` or `port` may say where the geometry was picked, with
  `occurrence` (the occurrence path to its component) and `context`
  (optional: the path the item's component is seen at), as
  `sketch.project` takes them ([Geometry of other
  components](sketch-projections.md#geometry-of-other-components));
  `add_feature`, `edit_feature`, their previews and the node commands
  turn those into the links, and the stored reference is the plain one.
  The `flex.*` commands drop a link that no node uses.

### Visibility and display > Sketches hidden while features use them

A planar sketch is hidden by default while a feature uses it (a profile,
curves or points; suppressed features and those after the marker count
too) and shown while none does. A sketch or a 3D sketch that projects or
intersects another sketch's curves or points (`sketch.project`, also with
`section`, and a 3D sketch's linked projections) does not use that
sketch: the source stays shown while more of its curves are picked. 3D
sketches stay shown with their consumers.
