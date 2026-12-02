{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "body.repair — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-body.repair.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/body.repair.md)

[Current command](../commands/body.repair.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/RepairDone/properties/gap_repaired ` | **Not present** | `` {"description": "Bad edge/surface, vertex/edge, and vertex/face gaps (`SmBrep::Test #0–#4`) certified and\nrepaired within `gap`, in a line.", "type": ["string", "null"]} `` |
| ` /$defs/RepairDone/properties/reoriented ` | **Not present** | ` {"description": "The part was a closed solid inside out (negative volume) and its faces were turned over.", "type": "boolean"} ` |

Native metadata comparison only; runtime compatibility is not verified.
