{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "body.repair — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-body.repair.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/body.repair.md)

[Current command](../commands/body.repair.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/RepairDone/properties/heal_failed ` | **Not present** | ` {"description": "That heal failed inside the kernel, and why: the repair went on from the part as it was.", "type": ["string", "null"]} ` |
| ` /$defs/RepairDone/properties/healed ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/RepairDone/properties/healed `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "The tolerance-scale defects SMLib's check fails that were healed first (edges shorter\nthan their tolerance, sliver faces between coincident edges, curve pieces of no length),\nin a line; face indices in the rest of the report are the healed part's.",
  "type": [
    "string",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
