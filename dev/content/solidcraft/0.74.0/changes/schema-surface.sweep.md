{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "surface.sweep — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-surface.sweep.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.sweep.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/omit_construction ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/omit_construction `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "default": null,
  "description": "Default true: a construction curve is not swept as a profile. The path and the rails are\nfollowed either way. False sweeps a construction profile curve, as surface sweeps saved\nbefore it keep.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
