{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "boundary_fill",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/boundary_fill.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/boundary_fill.json)

Feature definitions \> boundary\_fill

## Native reference text

### boundary_fill

```json
{"type": "boundary_fill", "tools": ["F2.b0", "F4.b0"], "cells": [[15, 15, 15], [5, 5, 5]],
 "operation": "new_body", "remove_tools": false}
{"type": "boundary_fill", "tools": ["F2.b0", "F4.b0", "F6.b0", "F8.b0"], "planes": ["F9", "xy"],
 "cells": [[10, 10, 15]], "operation": "new_body"}
```

Solids made of the cells that tool bodies (and planes) enclose
(`features/boundary_fill.rs`, `Kernel::boundary_cells`,
`geometry/src/boundary_fill.cpp`), with `add_feature` and
`edit_feature`, preview, Undo and persistence; the application's Boundary
Fill command makes and edits it
([app/COMMANDS.md](../../../../app/COMMANDS.md), "Boundary Fill").

- `tools`: solids and surface bodies (untrimmed and overlapping); with
  `planes`, `tools` may be left out.
- `planes`: plane references written as Split Body's plane tool is
  (origin planes `"xy"`, construction planes `"F9"`, planar faces `{"body",
  "face"}` as their whole plane, fixed planes `{"origin", "normal"}`);
  planes alone need four or more.
- `cells`: a point inside each cell to fill, in the coordinates of the
  feature's component. Two points in one cell fill it once, with a
  warning.
- With solid tools only, the tools' faces divide space into cells; a cell
  is all of the space inside every tool that holds its point and outside
  every other tool (several solids where that space falls apart).
- With a plane or a surface body among the tools, a cell is the closed
  region around its point that the faces of all the tools and the planes
  bound together (`Kernel::boundary_regions`: the faces divided once by
  OCCT's `BOPAlgo_MakerVolume`, every part of space they close off all
  round a region, faces that close nothing off left out). A plane is cut
  to a square reaching past the box of the tools and the points (with
  planes alone, of the points where three planes cross); the pieces of
  the i-th plane are named `<feature>:plane<i>`. A point in a region the
  tools leave open fails in words, `the tools do not close off the region
  of a cell: it is open where the surfaces end; …`, its places the point
  and points along the tools' free edges where the region leaks out
  (found by dividing the faces again inside a box that closes the region
  off); a point on a face fails too (`a point of the cells lies on a face
  of the tools: pick it inside …`).
- The preview's tool (`Evaluate::preview_tool`) is every closed region,
  which the panel draws see-through.
- `operation`: `new_body` (a body per cell, in the order of the points,
  `<feature>.b<i>`), `new_component` (the same in a new component), or
  `join`, `cut` and `intersect`: the cells together are one tool that
  works on `participants` as an extrusion's tool does (none: all bodies
  of the component, the tools that stay among them; a cut that splits a
  body makes bodies of the pieces, [Body ids of a split's
  pieces](solid-features.md#body-ids-of-a-splits-pieces)).
- `remove_tools` takes the tools out of the design before the operation;
  a removed tool cannot be a participant. Without it the tools stay as
  they are.
- `keep_appearances` (default false, left out when false; the panel's
  Keep Appearances): a cell's faces keep the looks of the
  tools they are pieces of, in the new bodies or the bodies the cells
  change ([Faces that keep their tools'
  appearances](solid-features.md#faces-that-keep-their-tools-appearances)).
- Names: a cell's faces are pieces of the tools' faces and keep their
  names (`F2:top`, pieces of one face side by side merged again, others
  numbered `#k`), as a boolean keeps them; the fill gives no names of its
  own.
- Refused: no tools and no planes (`no tool bodies or planes selected`),
  a tool or a plane listed twice, a plane reference that is not a plane,
  fewer than four planes alone (`planes alone close off a region only
  with four or more`), no points (`no cells picked: a point inside each
  cell to fill`), participants of a new body. Failures: a point inside no
  tool (`the point (50, 50, 50) is inside no tool body: no enclosed cell
  there`) or on a tool's boundary, a point in an open region, a mesh body
  as a tool, a join, cut or intersection that reaches no participant
  (`the filled cells do not … any participant body`).
- The `.solidcraft` import maps the file's boundary fills onto it.

#### Boundary regions query

| Query | Fields | Result |
|---|---|---|
| `boundary_regions` | `tools`, `planes`, `points` (as the feature's) | `regions` [{`point`, `min`, `max`}], `places` (one per point): `{"region": i}`, `{"on_face": true}` or `{"open": true, "gap": [...]}` |

The closed regions of tools and planes for the panel, at the timeline
marker, with points placed among them
(`core/model-api/src/boundary_regions.rs`):

```json
{"query": "boundary_regions", "tools": ["F2.b0", "F4.b0"], "planes": ["F9"], "points": [[10, 10, 15]]}
→ {"regions": [{"point": [10, 10, 15], "min": [0, 0, 5], "max": [20, 20, 25]}],
   "places": [{"region": 0}]}
```

Each region has a point inside it (its centre of mass where that is
inside), in the order of the points (x, then y, then z). The regions are
those of the faces (as with a surface or a plane among the tools) also
for solids alone, whose cell holding such a point may be larger.

Tests: `core/model/src/boundary_fill_tests.rs` (mock kernel: surfaces and
planes as tools, the open region with its gap, the refusals, solid tools
alone), `geometry.boundary_fill` (`geometry/tests/test_boundary_fill.cpp`,
OCCT: four untrimmed, overlapping surfaces and two planes enclose one
box; a surface across a solid, the chosen cell cut out; a region open on
one side; planes alone), `cli.boundary_fill`
(`tools/cli/tests/boundary_fill.json`, a plane across a body too), the
`.solidcraft` test
design `boundary-fill` (`cli.import_solidcraft`), and the panel's UI test
`tools/ui-boundary-fill-test.sh` (`app.ui-windows-boundary-fill`,
`app.ui-macos-boundary-fill`).
