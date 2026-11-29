{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "view.pick — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-view.pick.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/view.pick.md)

[Current command](../commands/view.pick.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/cloud_radius ` | **Not present** | `` {"description": "Perpendicular radius (mm) around a world ray for picking point-cloud points (default 1 mm;\n0 disables point-cloud picks for rays). Giving it turns `clouds` on.", "format": "double", "type": ["number", "null"]} `` |
| ` /properties/clouds ` | **Not present** | `` {"description": "Pick visible point-cloud points too (default: only when `cloud_radius` or `point_px` is\ngiven, so a call that names neither keeps its earlier answer).", "type": ["boolean", "null"]} `` |
| ` /properties/point_px ` | **Not present** | `` {"description": "Screen-space radius (points) around a pixel for picking point-cloud points: the running\napp's. Giving it turns `clouds` on.", "format": "double", "type": ["number", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
