{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "panelize",
  "type": "reference",
  "url": "/mitcad/0.83.0/features/panelize.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.83.0/features/panelize.json)

Panelize

## Native reference text

## Panelize

A feature that splits planar faces of a body off as panels of one
thickness (mitcad#2005, GitHub mitcad/Mitcad#423), for cabinetry, with
`add_feature` and `edit_feature`, ordinary parameters, preview, Undo and
persistence. The definition is `core/model/src/features/panelize.rs`, what
the document adds (materials, components, names)
`core/model/src/document/panelize.rs`. It has no kernel family of its own:
each slab is the geometry kernel's extrusion of a body face
(`Kernel::extrude_face`) and booleans.

```json
{"type": "panelize", "body": "F1.b0", "faces": ["F1:side3", "F1:side1"], "thickness": "18 mm"}
{"type": "panelize", "body": "F1.b0", "faces": ["F1:top", "F1:bottom"], "thickness": "t",
 "result": "components", "remove_remainder": true}
```

- `body`, `faces`: planar faces of the body (a face that is not planar
  fails: `a face to panelize is not planar: panels are made of planar
  faces`, the face in its places), each listed once, at least one.
- `thickness` (a slot, mm, > 0; `the panel thickness must be greater than
  zero` otherwise): each face's slab is the face extruded this far into
  the body, intersected with it. Each slab is a body of its own,
  `<feature>.b<i>` for the i-th face; several solids of one slab are one
  body.
- What is left of the body (the slabs cut off) stays the body, with its
  id, so the next Panelize works on it: panels made in an earlier step run
  through the corners, and the order of the steps decides the joints.
  Nothing left removes the body.
- `remove_remainder` (default false): the body left after this step is
  removed (the block inside a cabinet, on the last step).
- `sheet_parts` (default false) and `rules`: each panel a sheet part, see
  [Panelize's Sheet Parts](commands.md#panelizes-sheet-parts-mitcad3337).
- The slabs of one step must not overlap: faces that meet at an edge go in
  separate steps. Otherwise the feature fails: `the panels of two faces
  overlap: faces that meet at an edge are panelized in separate steps, the
  first one running through the corner`, both faces in its places, its
  detail naming them (`Kernel::overlap_volumes` of the slabs, 1e-6 mm³).
- `result`: `bodies` (default) or `components`. With `components` the
  document adds a `component_from_bodies` feature right after the
  Panelize for each panel, in the same undo step: each panel moves into a
  component of its own, placed where it is. An edit keeps those in step
  (new faces get one, faces gone and a change to `bodies` remove them; a
  component that has features, occurrences or drawings of its own
  refuses that: `Left has features, occurrences or drawings of its own;
  delete them first, or keep Result Components`). They use the panels, so
  the Panelize is deleted with its dependents.
- Names: after the recompute, a panel without a name is named by its
  face's outward normal in the component's axes, `Left` (−X), `Right`
  (+X), `Front` (−Y), `Back` (+Y), `Bottom` (−Z), `Top` (+Z), else `Panel
  <n>` (the face's place in `faces`), unique among the bodies of its
  component (`Left (2)`); the component made for it takes the same name.
- Materials: when the Panelize is added or edited, each panel without
  looks of its own takes the body's material and appearance (with
  `components` also the default material of the body's component, which
  its own component would not give it).

A cabinet of a box is three steps: the sides, the back, then the top and
bottom with `remove_remainder`. A 600 × 400 × 300 box with 18 mm panels
gives sides of 2 160 000 mm³, a back of 3 045 600 mm³ and a top and bottom
of 3 878 064 mm³ each, and no remainder.

Tests: `core/model-tests/features-surface/src/panelize_tests.rs` (the mock
kernel's box booleans: that cabinet, two faces at an edge refused, Result
Components and back to Bodies, a thickness parameter changed),
`tools/ui-panelize-test.sh`, `app.ui-windows-panelize` and
`app.ui-macos-panelize` (the shared `tools/ui-scripts/panelize.mitcad-ui`
on `tools/ui-scripts/panelize.json`: the cabinet's three steps on OCCT,
each panel's volume).
