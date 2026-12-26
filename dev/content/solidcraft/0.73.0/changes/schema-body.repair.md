{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "body.repair — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-body.repair.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/body.repair.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/RepairDone/properties/loop_healed ` | **Not present** | `` {"description": "Face loops that ran the wrong way or enclosed no area (`SmTrimmingTools::Test #3`, `#4`)\nfixed without moving geometry, in a line.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
