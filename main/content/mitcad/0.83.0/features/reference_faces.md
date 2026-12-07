{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "reference_faces",
  "type": "reference",
  "url": "/mitcad/0.83.0/features/reference_faces.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.83.0/features/reference_faces.json)

Reference Faces and Reference Edges

## Native reference text

## Reference Faces and Reference Edges

Faces or an edge chain of bodies of the design, also of bodies of other
components, reused as 3D geometry of the feature's component and linked
to their sources (`features/reference_geometry.rs`). Each source is one
body with its picks and, for a body of another component, its link as a
Derive's (`{"source": <occurrence path>, "target": <path>}`, mitcad#324):

```json
{"type": "reference_faces", "sources": [
  {"body": "F3.b0", "link": {"source": "O1"}, "faces": ["F3:end(r{...})"]},
  {"body": "F7.b0", "link": {"source": "O2"}, "faces": ["F7:end(r{...})"]}]}
{"type": "reference_edges", "sources": [
  {"body": "F3.b0", "link": {"source": "O1"}, "edges": ["E{F3:side(...)|F3:end(...)}", "..."]}]}
```

- **`reference_faces`** makes one new surface body `<F>.b0`: each
  source's faces copied in place (as `offset_surface` copies them at 0)
  and moved into the feature's coordinates by its link. Source j's faces
  are named `<F>:inst<j+1>(<F>:offset(<face>))`. The copies of several
  sources stay separate faces of one body (a compound): faces of two
  bodies that touch are never sewn into a solid. The body is renamed with
  `rename_body` and exported with that name as one body (STEP writes the
  body's name).
- **`reference_edges`** makes the feature's 3D curve, as an Intersection
  Curve's (`feature_curves` lists it; paths, loft rails, Project and
  Intersect take `{"feature": "F5"}`): the edges of every source joined
  end to end into one chain, its pieces `<F>:curve1`, `<F>:curve2`, ...
  in order.
- **Linked** (the default), the reference reads its sources at its point
  of the timeline: it follows their edits and their occurrences' moves.
  It refers to the source bodies' features as any feature does.
- **Detached** (`detached`, written by `detach_reference`): the
  definition keeps the shape the reference had: for faces `{"brep": <the
  surface body's B-rep data, as a base feature's>, "faces": [<its faces'
  names in the kernel's face order>]}`, the body coming back with the
  same face names so that later features keep their picks (since
  mitcad#3475 also `"curves"`, its curves' own names: [Reference Geometry
  curves kept through Detach](#reference-geometry-curves-kept-through-detach-mitcad3475)); for edges
  `{"curves": [<fixed curves, as a fixed path's>]}`. Its sources are kept
  for `link_reference` but not read, and it refers to nothing: the
  sources may change or be deleted.
- **Refused, in words:** no sources ("no edges selected"; a
  `reference_faces` since mitcad#3360 "nothing is selected: select
  bodies, faces or edges"), a `reference_edges` source without edges or
  with faces or a whole body ("a reference of edges takes edges of each
  body it lists, and no faces"), a body listed twice with the same link,
  a face or edge listed twice. Since mitcad#3360 a `reference_faces`
  source may also be a whole body or hold edges ([Reference Geometry
  collections](#reference-geometry-collections-mitcad3360)).
- **A source that cannot be read** fails the feature with what to select
  again: "a face this reference copies can no longer be found on its
  source body: edit the reference and select its faces again" (the same
  for edges), "the source body of this reference is no longer in the
  design: edit the reference and select its geometry again", "the
  occurrence that placed the source of this reference is gone: ...",
  "the edges do not join end to end into one chain: ..."; the detail
  names the source body and what the evaluation said.

The link is changed by two commands, each one undo step (`Detach <name>`,
`Link <name>`):

```json
{"cmd": "detach_reference", "feature": "F5"}
{"cmd": "link_reference", "feature": "F5"}
```

| Command | Fields | Result |
| --- | --- | --- |
| `detach_reference` | `feature`: a linked `reference_faces` or `reference_edges` that built at the marker | `feature`, `linked` (false), `status` |
| `link_reference` | `feature`: a detached `reference_faces` or `reference_edges` | `feature`, `linked` (true), `status` |

`detach_reference` refuses another feature ("only a reference of faces
or edges is detached"), a detached reference and one without a result at
the marker. `link_reference` refuses a linked reference, and a link that
would fail: "the reference cannot be linked to its sources: " with the
reason the feature would give; it then stays detached (an `edit_feature`
with new sources and no `detached` links it to them). The `timeline`
query gives each reference's `source_link`: `"linked"` or `"detached"`.

Code: `core/model/src/features/reference_geometry.rs`,
`core/model/src/document/reference_links.rs`,
`core/model-api/src/reference_links.rs`. Tests:
`core.model-tests.links` (`reference_geometry_tests.rs`, mock kernel:
faces of solids in two components as one unsewn surface body, renamed
and exported by its name, following an edit and a move of a source; one
body's faces; the refusals and a face that is gone; detached, the shape
and a later Offset Surface of its face kept while the source changes and
moves, saved and reopened, linked again, undo and redo of each change;
a detached reference whose source was deleted refused a link; an edge
chain of another component as a curve, detached and linked again). On
the real kernel (mitcad#3444, `tools/cli/tests/reference_geometry*.json`):
`cli.reference_geometry` (the touching tops of two blocks of two
components as one surface body of two faces and 8 edges, not sewn,
renamed `BC_PORT` and written alone to STEP; a chain of an edge of each
block as a pipe's path; an edit of either block followed; detached, the
body's shape and face names and the pipe kept while both blocks change;
linked again, the updates resume; undo and redo of each detach and link),
`cli.reference_geometry_step_read` (the STEP file read back: one body
`BC_PORT` of two faces), `cli.reference_geometry_reopened` (saved linked,
reopened: the shapes and the link kept and following an edit; detached
and saved), `cli.reference_geometry_detached_reopened` (saved detached,
reopened: the kept shapes, not the changed source; linked again; undo
and redo) and `cli.reference_geometry_source_deleted` (a detached
reference's source block deleted, the reference and the pipe kept, Link
to Source refused; `mitcad-cli` prints the refusal's detail for agents,
`ReferenceFaces1: source 1 (body F2.b0): feature F2 does not exist`,
and the message for a person, "... select its geometry again", is
checked in the message band by the UI test).
