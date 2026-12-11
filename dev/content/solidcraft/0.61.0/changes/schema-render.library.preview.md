{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "render.library.preview — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-render.library.preview.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/render.library.preview.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /description ` | ` "Read a library surface's original base-colour map, as PNG bytes checked against their\nrecorded hash. This is the source picture, not a render of the material. It needs a build\nwith the bundled render library." ` | ` "Preview a hash-checked bundled source. Surface previews are original base-colour PNGs;\nHDR previews are fixed-exposure equirectangular PNGs from the actual source, not CAD renders." ` |
| ` /properties/id/description ` | `` "The surface's id: `SURF-` and its number, as `render.library.list` gives it." `` | `` "The exact surface or HDR id (`SURF-…` or `HDR-…`) from `render.library.list`." `` |

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /description ` | `` "What `render.library.preview` returns: a surface's original base-colour map." `` | `` "What `render.library.preview` returns: a surface map or a bounded HDR source panorama." `` |
| ` /properties/fidelity/description ` | `` "Always `authored_base_color_source_map_not_a_render`: the source picture, not a render." `` | ` "Identifies an authored base-colour source map or a fixed-exposure HDR source panorama." ` |
| ` /properties/id/description ` | ` "The surface's id." ` | ` "The selected library resource's id." ` |

Native metadata comparison only; runtime compatibility is not verified.
