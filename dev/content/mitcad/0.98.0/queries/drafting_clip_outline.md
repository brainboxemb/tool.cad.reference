{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drafting_clip_outline",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/drafting_clip_outline.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/drafting_clip_outline.json)

2D drafting \> \`drafting\_clip\_outline\`

## Native reference text

### `drafting_clip_outline`

What a sketch takes of a clip, in millimeters, for the sketch's Paste
preview.

```json
{"query": "drafting_clip_outline", "clip": {"version": 1, "base": [0, 0],
 "entities": [{"type": "CIRCLE", "center": [5, 5], "radius": 2.5}]}}
```

Answer: `base`, `outline` (polylines: curves sampled, a text as its box)
and `points` of what comes as profile geometry, `construction` and
`construction_points` the same of what comes as construction geometry and
center lines, `entities` (how many the sketch would get) and
`left_out`.

Code: `core/drafting/src/sketch_interop.rs` (`kind_of_curve`,
`sketch_clip`, `clip_drawing`), `core/drafting/src/clipboard.rs`
(`from_source`), `core/model-api/src/drafting_sketch.rs`,
`core/model-api/src/sketch_clipboard.rs`,
`core/mcp/src/schemas/drafting_sketch.rs`,
`app/sketch/SketchClipboardData.cpp`, `app/sketch/SketchClipboard.cpp`,
`app/drawings/DrawingWorkspaceDraft.cpp`, `core/sketch/src/dxf.rs`
(`insert_drawing_as`, `DxfRole`). Tests:
`core/drafting/src/sketch_interop/tests.rs`,
`core/model-tests/api/src/drafting_sketch_4754_tests.rs`,
`core/sketch/src/dxf_roles_5190_tests.rs`, the app unit test
`app/tests/sketch_drafting_clip.cpp`, the UI tests
`tools/ui-scripts/drafting-sketch-interop.mitcad-ui` and
`tools/ui-scripts/drafting-sketch-construction.mitcad-ui`.
