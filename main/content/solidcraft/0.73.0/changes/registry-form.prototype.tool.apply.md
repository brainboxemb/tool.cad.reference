{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.tool.apply — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.prototype.tool.apply.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.tool.apply.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
""
```

**0.73.0**

```json
"No parameters. Ends the tool preview form.prototype.tool.begin opened and keeps its result as one action. Refused with no preview open, or after a repair while the replacement support preview is not refreshed and qualified → the Form editor's state: active: true, repair, placement, tool_preview, points: control points [[x,y,z]] in mm, faces, parameters, editing_feature, finish_options, parts, consumed_features, imported, hierarchy, pipe, pipe_segments, profile, matching, match_report, edge_creases, vertex_creases, symmetry, symmetry_plane, result (solid|surface|null), levels, triangles, undo and redo (how many Form edits each can step through), revision"
```

Native metadata comparison only; runtime compatibility is not verified.
