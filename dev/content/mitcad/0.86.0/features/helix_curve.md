{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "helix_curve",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/helix_curve.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/helix_curve.json)

Surface extrusions of a 3D sketch's reference curves

## Native reference text

## Surface extrusions of a 3D sketch's reference curves

A surface extrusion along a `direction` of its own (see "Surface
extrusions of 3D sketch curves out of the sketch plane") also takes a 3D
sketch's listed reference curves: geometry the sketch takes in from
outside (an edge, another sketch's curve, the curve of an Intersection
Curve or a Helix Curve). Each is extruded straight along the direction
where its source's curve lies, as the sketch found it at its last
evaluation, wherever it lies (in the sketch plane too).

```json
{"cmd": "add_feature", "def": {"type": "helix_curve",
  "axis": {"origin": [5, 0, 0], "direction": [0, 0, 1]},
  "radius": 10, "pitch": 5, "revolutions": 4}}
{"cmd": "add_feature", "def": {"type": "spatial_sketch", "support": "xy",
  "points": [], "curves": [{"id": "c1", "type": "reference",
  "source": {"feature": "F1"}}], "constraints": []}}
{"cmd": "add_feature", "def": {"type": "extrude", "surface": true,
  "curves": {"sketch": "F2", "curves": ["c1"]}, "direction": [0, 0, 1],
  "extent": {"type": "distance", "distance": 2}, "operation": "new_body"}}
```

A helix stays a helix: the wall is the prism of the exact helix (its
curve built on its cylinder as every helix path is). Without a
`direction` a reference curve is still refused, as it is in every path:
it is no path piece (draw a curve on it).

The FreeCAD import uses it for a Part extrusion of a helix (a Part helix
from its sizes, or a helix edge alone or among other edges): a Helix
Curve about a fixed axis that is the helix exactly, the 3D sketch taking
its curve in, and this extrusion along FreeCAD's direction, FreeCAD's
prism of the helix; before, a line was swept along the helix. The
import's note on such walls counts them in words and leaves out what
there is none of (`walls of one helix, a surface extrusion of a 3D
sketch's curves along the direction`)
(`core/import-fcstd/docs/freecad.md`).

Code: `core/model/src/features/spatial_path.rs` (`wall_set`,
`check_wall_curves`), `core/model/src/features/path.rs`
(`SketchCurves::in_space`, `check_in_space`, `leaves_plane`),
`core/model/src/features/extrude.rs`, `core/sketch/src/spatial.rs`
(`component_reference_curve`), `core/import-fcstd/src/part.rs`
(`walls_of_pieces`, `helix_curve`, `spatial_curves`, `walls_note`).
Tests: `core/model/src/spatial_plane_curves_tests.rs`
(`a_surface_extrusion_along_a_direction_takes_a_3d_sketchs_reference_curve`),
`core/import-fcstd/src/tests.rs`
(`a_part_extrusion_of_a_helix_is_freecads_prism_of_it`,
`a_helix_curve_of_a_helix_is_the_helix_exactly`,
`the_walls_note_counts_in_words`).
