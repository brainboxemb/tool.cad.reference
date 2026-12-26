{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "motion.export_animation — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-motion.export_animation.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.export_animation.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/grid_base_mm ` | **Not present** | ` {"default": 1, "description": "The grid ladder's spacing at level 0, in millimetres. Default: 1. A positive finite number.", "exclusiveMinimum": 0, "type": "number"} ` |
| ` /properties/grid_factor ` | **Not present** | ` {"default": 10, "description": "How many minor spaces make the next coarser grid line, 2…10000. Default: 10.", "maximum": 10000, "minimum": 2, "type": "integer"} ` |

Native metadata comparison only; runtime compatibility is not verified.
