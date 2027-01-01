{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "reference_edges",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/reference_edges.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/reference_edges.json)

Feature definitions \> reference\_faces, reference\_edges

## Native reference text

### reference_faces, reference_edges

```json
{"type": "reference_faces", "sources": [
  {"body": "F3.b0", "link": {"source": "O1"}, "whole": true},
  {"body": "F5.b0", "link": {"source": "O2"}, "faces": ["F5:end(r{...})"]},
  {"body": "F6.b0", "link": {"source": "O2"}, "edges": ["E{F6:side(...)|F6:end(...)}"]},
  {"body": "F8.b0", "faces": ["F8:end(r{...})"], "edges": ["E{...}"]}]}
{"type": "reference_edges", "sources": [
  {"body": "F3.b0", "link": {"source": "O1"}, "edges": ["E{F3:side(...)|F3:end(...)}", "..."]}]}
```

Bodies, faces and edges of the design, also of bodies of other components,
reused as geometry of the feature's component and linked to their sources
(`core/model/src/features/reference_geometry.rs`). A `reference_faces` is
the application's **Reference Geometry**: it collects whole bodies, faces
and edges as one body that follows them. A `reference_edges` joins edges
into one 3D curve.

#### Sources of a reference

`sources` lists one entry per body. Each holds the body, its picks and,
for a body of another component, its link as a Derive's (`{"source":
<occurrence path>, "target": <path>}`); a body of the feature's own
component needs none. A source of a `reference_faces` holds one of:

- **`whole`** (default false, left out when false): the body as it is, its
  solids or surfaces copied whole and moved into the feature's coordinates
  by the source's link; source j's faces are named `<F>:inst<j+1>(<face>)`.
  A whole body takes no `faces` or `edges` of it besides.
- **`faces`**: copied in place (as `offset_surface` copies them at 0) and
  moved by the link; source j's faces are named
  `<F>:inst<j+1>(<F>:offset(<face>))`.
- **`edges`** (beside or instead of `faces`): each edge copied as a free
  curve of the body (`Kernel::edge_copies`: its exact curve between its
  ends, apart from the other edges, also where they meet), moved by the
  link with the source's other members.

A source of a `reference_edges` holds `edges` only.

#### What a reference makes

- **`reference_faces`** makes one new body `<F>.b0`: every member of every
  source side by side in one compound (`Kernel::compound`), never sewn or
  fused. A whole solid, faces of two bodies that touch and single curves
  stay separate. A body of curves only is a body too (`body_kind` `empty`,
  its curves counted by `Kernel::free_curve_count`). Its solids and faces
  are picked and used as those of any body (a later Offset Surface of a
  face of the whole solid or of a copied face); its curves are drawn and
  exported with it and are picked by their names (below). The body is
  renamed with `rename_body`.
- **`reference_edges`** makes the feature's 3D curve, as an Intersection
  Curve's (`feature_curves` lists it; paths, loft rails, Project and
  Intersect take `{"feature": "F5"}`): the edges of every source joined end
  to end into one chain, its pieces `<F>:curve1`, `<F>:curve2`, ... in
  order.

#### Names of a reference's curves

A curve a `reference_faces` copies from an edge bounds no face, so it
cannot be named by two faces as other edges are. It carries a name of its
own instead, `<F>:curve(<edge>)` (the edge as the source lists it), wrapped
by the source's instance as the source's faces are: the curve of source j
is `<F>:inst<j+1>(<F>:curve(<edge>))`, and its edge name is the pair of
that name, as a seam's is the pair of its face:

```text
E{F7:inst1(F7:curve(E{F2:end(r{...})|F2:side(c3[c2,c4])}))|F7:inst1(F7:curve(E{F2:end(r{...})|F2:side(c3[c2,c4])}))}
```

- `features::reference_geometry::curve_edge` makes it. The body's edges
  list it (a pick of the curve in the view is named so), and any input
  that takes edges of a body takes it: a sweep's, pipe's or loft's path or
  rail `{"body": "F7.b0", "edges": ["E{…}"]}`, `sketch.project` and
  Intersect with it as `source`, a selection set.
- The name does not change when the source is edited or moved (it is the
  edge's name as listed, also where the source renamed the edge), so those
  features keep it through recompute, undo and redo, and saving and
  reopening.
- **Kept by the kernel.** `Kernel::edge_copies` takes the curves' names
  (`<F>:curve(<edge>)`, one per edge) and keeps each as the copy's own
  name; transforms (with an instance's name), compounds and a design's
  stored results carry it, and the edge is found by it (C++:
  `naming.hpp`'s `make_curve_name`, `Shape::name_free_curves`,
  `Shape::find_edges`).
- A detached reference keeps the names too (below).

#### Linked and detached references

- **Linked** (the default), the reference reads its sources at its point
  of the timeline: it follows their edits and their occurrences' moves. It
  refers to the source bodies' features as any feature does.
- **Detached** (`detached`, written by `detach_reference`): the definition
  keeps the shape the reference had, and the reference refers to nothing:
  its sources are kept for `link_reference` but not read, and they may
  change or be deleted.
  - Of a `reference_faces`: `{"brep": <the body's B-rep data, as a base
    feature's, its curves included>, "faces": [<its faces' names in the
    kernel's face order>], "curves": [<its curves' names>]}`. The body
    comes back with the same face names, so that later features keep their
    picks; none for a body of curves only.
  - `curves`: the own name of each free curve of the body (the `<curve>` of
    its edge name `E{<curve>|<curve>}`) in the kernel's order of its free
    curves, the order its B-rep data keeps; `null` for a curve without one.
    Left out when no curve has a name (a body without curves) and in files
    written without it: their detached curves come back without names
    (link the reference again, or pick the curve again). So a sweep or pipe
    path, a loft rail, a projection or an Intersect on a curve of the body
    still finds it after `detach_reference`, while the sources change or
    are deleted, through undo and redo, and after saving and reopening.
  - `Kernel::free_curve_names` reads the names when the reference is
    detached; `Kernel::with_free_curve_names` gives them back to the body
    read from the kept B-rep data, after its faces are named, as a new
    shape (the shape it is given is left as it is). Names that are not one
    per free curve, or a name given twice, are refused in words; the
    reference then fails with "the kept shape of this detached reference
    does not match its curve names".
  - Of a `reference_edges`: `{"curves": [<fixed curves, as a fixed
    path's>]}`.

```json
"detached": {"brep": {...}, "faces": [],
             "curves": ["F2:inst1(F2:curve(E{F1:bottom|F1:side0}))"]}
```

The link is changed by two commands, each one undo step (`Detach <name>`,
`Link <name>`):

```json
{"cmd": "detach_reference", "feature": "F5"}
{"cmd": "link_reference", "feature": "F5"}
```

| Command | Fields | Result |
| --- | --- | --- |
| `detach_reference` | `feature`: a linked `reference_faces` or `reference_edges` that built at the marker | `feature`, `linked` (false), `status`. Refused in words: another feature (`only a reference of faces or edges is detached`), a detached reference (`the reference is detached already`) and one without a result at the marker (`the reference has no shape to keep: it must build at the timeline marker`) |
| `link_reference` | `feature`: a detached `reference_faces` or `reference_edges` | `feature`, `linked` (true), `status`; the kept shape is dropped and the linked curves are named as they were. Refused in words: another feature (`only a reference of faces or edges is linked to its sources`), a linked reference (`the reference is linked to its sources already`) and a link that would fail (`the reference cannot be linked to its sources: ` with the reason the feature would give); the reference then stays detached. An `edit_feature` with new sources and no `detached` links it to them |

The `timeline` query gives each reference's `source_link`: `"linked"` or
`"detached"`. Code: `core/model-commands/src/document/reference_links.rs`,
`core/model-api/src/reference_links.rs`.

#### Refusals of a reference, and sources that cannot be read

- **Refused, in words:** no sources (a `reference_faces`: `nothing is
  selected: select bodies, faces or edges`; a `reference_edges`: `no edges
  selected`); a `reference_faces` source with nothing picked (`each body
  this reference lists needs the whole body, or faces or edges of it,
  selected`); a whole body with picks of it (`a body this reference takes
  whole needs no faces or edges of it selected as well`); a
  `reference_edges` source without edges or with faces or a whole body (`a
  reference of edges takes edges of each body it lists, and no faces`); a
  body listed twice with the same link (`a body is listed more than
  once`); a face or an edge listed twice (`a face is listed more than
  once`, `an edge is listed more than once`).
- **A source that cannot be read** fails the feature with what to select
  again: `a face this reference copies can no longer be found on its source
  body: edit the reference and select its faces again` (the same for an
  edge: `… select its edges again`), `the source body of this reference is
  no longer in the design: edit the reference and select its geometry
  again`, `the occurrence that placed the source of this reference is gone:
  ...`, `the edges do not join end to end into one chain: ...`; the detail
  names the source body and what the evaluation said.

#### Reference Geometry in exported files

- The body is written with its name (`rename_body`) to STEP, IGES and BRep,
  its curves included, alone (`bodies`) and with the whole design.
- In STEP it is a product of its own named after it, holding its solids
  (`MANIFOLD_SOLID_BREP`), its faces (`SHELL_BASED_SURFACE_MODEL`) and its
  curves (`GEOMETRIC_CURVE_SET`): a body with curves never shares the
  design's one part with other bodies. A collection of faces only is
  written as surface bodies are.
- **A lone body in a component.** A whole-design STEP export writes a named
  Reference Geometry body that is the only body of a component (not the
  design itself) as a part of its own named after the body, placed in the
  component's assembly: a body with curves, a collection of faces only, or
  of solids and faces (`ExportDefinition::body_product`,
  `geometry/io/src/xcaf.cpp` `TreeWriter::is_part`). An ordinary body alone
  in a component makes the component's part, named after the component;
  the rule is for a whole-design export of another component than the
  design itself.
- A body of curves only listed for a mesh format (STL, OBJ, 3MF, USDZ) is
  refused: `BC_1 holds only curves, which STL files cannot hold: export it
  to STEP, IGES or BRep`; with the whole design it is left out of such a
  file.

Code: `core/model/src/features/reference_geometry.rs` (`linked_faces`,
`curve_copy`, `curve_edge`, `DetachedFaces::of`, `DetachedFaces::shape`),
`core/model/src/exchange.rs` (`curves_only`, `export_bodies`),
`core/model/src/exchange/step_tree.rs`, `geometry/src/edge_copies.cpp`
(`free_curve_names`, `with_free_curve_names`), `geometry/src/shape.cpp`,
`geometry/src/import.cpp` (`compound`), `geometry/io/src/xcaf.cpp`,
`core/ffi-kernel/src/kernel/edge_copies.rs`.

Tests, `core.model-tests.links` (mock kernel):

- `reference_geometry_tests.rs`: faces of solids in two components as one
  unsewn surface body, renamed and exported by its name, following an edit
  and a move of a source; one body's faces; the refusals and a face that is
  gone; detached, the shape and a later Offset Surface of its face kept
  while the source changes and moves, saved and reopened, linked again,
  undo and redo of each change; a detached reference whose source was
  deleted refused a link; an edge chain of another component as a curve,
  detached and linked again.
- `reference_collection_3360_tests.rs`: a whole solid of one component, a
  face and an edge of two blocks of another, as one body where the
  occurrences place them; later Offset Surfaces of its faces; exported by
  name alone and with the design; following an edit and a move; saved and
  reopened; detached, kept while the sources change, saved and reopened,
  linked again, undo and redo; a body of curves only written to STEP and
  BRep, refused for OBJ when listed and left out of the design's OBJ; faces
  and edges of one body; the refusals.
- `reference_curves_3441_tests.rs`: a curve of a collection of a block's
  top face and edge as a sweep's path and a linked projection's source,
  through an edit of the block, undo and redo, and saving and reopening; a
  faces-only collection alone in a component asks for a part of its own,
  an ordinary lone body does not.
- `reference_curves_detached_3475_tests.rs`: a sweep along a curve of a
  collection of a block's top face and edge and a linked projection of it
  after Detach, a source edit, undo and redo, saving and reopening and Link
  to Source; a body of curves only; a file without the names, and names
  that do not match.

Tests on the real kernel:

- `geometry.reference_collection`
  (`geometry/tests/test_reference_collection.cpp`): edges copied as free
  curves and the refusals; a collection of a solid, a face and a circle,
  one of two faces and one of curves only, written to STEP alone and with
  their source bodies: the products, entities and names in the file, and
  read back the solid's volume, the faces' area and the curves' length; a
  copy's name carried by transforms in place and moved, a compound with a
  solid and a face and a stored shape, and found by `find_edges` and
  `curves_of` where it is; a faces-only collection and a solid-and-face
  collection alone in a component written as a product named after them,
  and without the request as the component's part; the curve names read
  and set again on the collection's B-rep data read back, and the
  refusals.
- `tools/cli/tests/reference_geometry*.json`: `cli.reference_geometry` (the
  touching tops of two blocks of two components as one surface body of two
  faces and 8 edges, not sewn, renamed `BC_PORT` and written alone to STEP;
  a chain of an edge of each block as a pipe's path; an edit of either
  block followed; detached, the body's shape and face names and the pipe
  kept while both blocks change; linked again, the updates resume; undo
  and redo of each detach and link), `cli.reference_geometry_step_read`
  (the STEP file read back: one body `BC_PORT` of two faces),
  `cli.reference_geometry_reopened` (saved linked, reopened: the shapes and
  the link kept and following an edit; detached and saved).
- `cli.reference_geometry_curves`
  (`tools/cli/ctests/reference-geometry-curves.cmake`): a sweep along a
  box's copied edge and a pipe along its linked projection follow an edit
  of the box, undo and redo; detached, they keep the kept curve while
  the box changes, through undo and redo;
  linked again, they follow.
