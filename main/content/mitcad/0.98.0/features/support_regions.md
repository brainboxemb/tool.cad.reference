{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "support_regions",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/support_regions.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/support_regions.json)

Support Regions: support\_regions

## Native reference text

## Support Regions: support_regions

A `support_regions` feature marks areas of a solid or mesh body as
**support enforcers** (the slicer adds supports there whatever its
overhang angle) or **support blockers** (it adds none there), written by
the 3MF export for a slicer as that slicer's per-triangle support
painting. The feature changes no geometry: the body stays as it is, a
solid stays a solid. Code: `core/model/src/features/support_regions.rs`
(the feature), `core/model-leaves/src/mesh_tools/support_marks.rs` (the marks
on a mesh's triangles, the outlines), `core/model/src/exchange/support_marks.rs`
(the export), `core/3mf/src/paint.rs` (the slicers' format); the panel in
[app/COMMANDS.md](../../../../app/COMMANDS.md) "Support Regions".

```json
{"cmd": "add_feature", "def": {"type": "support_regions", "body": "F2.b0",
  "regions": [
    {"state": "enforcer", "profiles": [{"sketch": "F30", "region": "r{c1}"}]},
    {"state": "enforcer", "faces": ["F5:split(...)#1"]},
    {"state": "blocker", "faces": ["F2:start(r{...})"]}]}}
```

| Field | Value |
|---|---|
| `body` | a solid or mesh body |
| `regions` | 1 to 100 regions, in order; a later region overrides an earlier one where they overlap |
| `regions[].state` | `enforcer` or `blocker` |
| `regions[].faces` | whole faces of the body by their names (they follow the design's changes as other features' faces do) |
| `regions[].profiles` | sketch profiles (`{"sketch", "region"}`, of a sketch of the body's own component; `r{t<n>}` a whole text's letters) projected along the sketch's normal onto the body |

A region needs faces, profiles or both; with both it takes what its
profiles cover of its faces (a sketch profile projected onto a face). A
profile covers the triangles of the body whose middles
lie inside it seen along the sketch's normal and that the sketch's plane
sees through it: nothing of the body lies between such a triangle and the
plane. That is the side of the body facing the plane when the plane lies
outside it (a circle sketched on or below the downward face of a part
printed upright marks that face's area under it, not the faces above it),
and the surfaces on both sides when the plane passes through the body. A
triangle on the plane is seen, and hides those behind it; one standing
across the plane is not seen.

**The build** meshes a solid as the 3MF export's Medium refinement does
(a mesh body's triangles as stored), finds the faces by their names (a
face renamed by a change is found as other features find it) and the
profiles in their sketches, and marks the triangles. It refuses in words
(the feature fails, the body as it was): a face that is not on the body
("the body has no such face", or why it is gone: "a face no longer exists
after Fillet2"), a profile that meets none of the body ("Region 1: a
sketch profile it marks meets none of the body where its sketch's plane
sees the body through it"; with faces, "none of its faces"), a region
that takes nothing, a body that is neither a solid nor a mesh body. The
definition itself is refused when it has no region, a region without
picks, or a profile of another component's sketch. The feature informs
"Marked 2 regions of the body for the slicer's supports".

**Shown in the view.** The build keeps the outlines of the marked areas
(each state's apart, the borders between a marked triangle and one not
marked alike) as the feature's inputs: `feature_inputs` answers them as
`edges` (polylines in the body's component's coordinates), which the
view draws while the feature is selected or hovered on the timeline
([Feature inputs](core.md#feature-inputs)). A preview of the
feature answers them as `support_outlines` (the same polylines; only for
a Support Regions feature), which its panel draws while it is open.

**The 3MF export** (`export` with `format` `3mf` and a `dialect`) meshes
each body as it does without marks (with each triangle's face, as for
faces coloured on their own) and marks that mesh's triangles by the
body's Support Regions features that are built and before the timeline
marker, in timeline order (a suppressed or rolled-back feature marks
nothing): the faces found by their names on the body as exported, the
profiles from their sketches as built. Each marked triangle is written
whole in its state:

| `dialect` | Attribute of the `<triangle>` | Enforcer | Blocker |
|---|---|---|---|
| `bambu_studio`, `orcaslicer`, `qidi_studio` | `paint_supports` | `4` | `8` |
| `prusaslicer` | `slic3rpe:custom_supports` (the model declares `xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06"`) | `4` | `8` |

A 3MF without a dialect, the `cura` dialect (Cura has no such painting),
OBJ and STL get no support marks; a body without marks is written without
them. Colours of faces coloured on their own stay the triangles' base
materials beside the support painting. A pick that is not there at the
export (a face a later feature took away) marks nothing, with the
export's warning "some faces or sketch profiles of support regions are
no longer on their bodies, so the slicer does not get their marks".

**The slicers' format** (`mitcad_3mf::paint`, shared with the colour
painting of faces coloured on their own: `paint_color`,
`slic3rpe:mmu_segmentation`). The value is the slicers' triangle-selector
serialization: a stream of
bits for the triangle (2 bits of how many of its sides are split, 0 for
a whole triangle, then for a state below 3 its 2 bits, else `11` and 4
bits of the state less 3), four bits to a hexadecimal digit with the
first bit the lowest, each digit written before those of the bits before
it. A whole enforcer (state 1) is `4`, a blocker (state 2) `8`, filament
3 `0C`, filament 4 `1C` (`whole_triangle`, `whole_triangle_state`).
Read from the slicers' public sources: PrusaSlicer 2.9.2
`src/libslic3r/TriangleSelector.cpp` (`TriangleSelector::serialize`),
`src/libslic3r/Model.cpp` (`FacetsAnnotation::get_triangle_as_string`,
`set_triangle_from_string`), `src/libslic3r/Format/3mf.cpp`
(`CUSTOM_SUPPORTS_ATTR`, the model's namespace); Bambu Studio
`src/libslic3r/Format/bbs_3mf.cpp` (`CUSTOM_SUPPORTS_ATTR`
`paint_supports`, `MMU_SEGMENTATION_ATTR` `paint_color`),
`src/libslic3r/TriangleSelector.cpp`, `src/libslic3r/Model.cpp` and
`src/libslic3r/Model.hpp` (`EnforcerBlockerType`: `NONE` 0, `ENFORCER` 1,
`BLOCKER` 2). A 3MF mesh carries any such painting as
`Mesh::triangle_paint` (`TrianglePaint`: the attribute and a value per
triangle, empty where it is not painted); `mitcad_3mf::write` writes it on
the painted triangles (refusing a wrong count of values, an attribute
twice, one of the triangle's own attributes or a prefix without its
namespace), `mitcad_3mf::read` and `read_for_import` read back the four
named above.

Tests: `core/model-tests/print/src/support_regions_4406_tests.rs` (a
circle split off a block's face by Split Face marked `enforcer` and
another face `blocker`: the Bambu family's `paint_supports` and
PrusaSlicer's `slic3rpe:custom_supports` on exactly those faces'
triangles, both read back by MitCad's 3MF reader; the body unchanged;
a plain 3MF, Cura, STL and OBJ without marks; the feature suppressed marks
nothing; a profile marks the bottom triangle under it and, its circle
made larger, both after the recompute; the preview's `support_outlines`;
a whole text's letters, followed as the text changes; the refusals),
`core/model-leaves/src/mesh_tools/support_marks.rs` (faces, a
later region, profiles above, below and through a box, a hole, faces
with profiles, the outlines), `core/model/src/features/support_regions.rs`
(the definition's checks and file form), `core/3mf/src/paint.rs` (the
encoding), `core/3mf/src/tests.rs`
(`triangle_paintings_are_written_on_their_triangles_and_read_back`).
