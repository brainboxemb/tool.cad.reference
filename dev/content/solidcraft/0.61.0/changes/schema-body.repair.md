{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "body.repair — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-body.repair.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/body.repair.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/RepairDone/properties/cusp_healed ` | **Not present** | `` {"description": "B-spline curve cusps and spurious UV trim curvature failures (`SmBSplineCurve::Test #13`\nand `#14`) healed without raising tolerances, in a line.", "type": ["string", "null"]} `` |
| ` /$defs/RepairDone/properties/seam_healed ` | **Not present** | `` {"description": "Periodic-surface seam defects (`SmFace::Test #36`, `#29`, `#31`, `SmVertexuse::Test #5`)\nhealed without growing tolerances, in a line.", "type": ["string", "null"]} `` |
| ` /properties/warning/description ` | `` "A warning from the evaluation (a hole left open), or `null`." `` | `` "A warning from the evaluation (a hole left open, refused faces, or remaining SMLib check failures), or `null`." `` |

Native metadata comparison only; runtime compatibility is not verified.
