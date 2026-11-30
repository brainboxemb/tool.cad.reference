{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.mirror — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.mirror.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.mirror.md)

[Current command](../commands/solid.mirror.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/bodies/description ` | ` "The bodies to mirror, by name as the viewport shows them: a further instance's copy goes\nwhere that instance is." ` | `` "The bodies to mirror, by name as the viewport shows them (or explicitly qualified as\n`NAME (Occ:1)`): a further instance's copy goes where that instance is." `` |
| ` /properties/placements ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/placements `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "default": null,
  "description": "Optional per-body occurrence paths from the root (`[]` for a root body), one per entry in\n`bodies`, matching the stored feature definition (`timeline.inspect` / `timeline.edit`).\nOmit to resolve placements from `bodies` names.",
  "items": {
    "items": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "type": "array"
  },
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
