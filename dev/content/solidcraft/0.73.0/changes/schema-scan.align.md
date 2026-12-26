{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "scan.align — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-scan.align.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/scan.align.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/origin/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/origin/description `

**0.61.0**

```json
"Explicit source frame origin `[x, y, z]` (or `\"origin\"` for `[0, 0, 0]`), projected\northogonally onto the primary plane."
```

**0.73.0**

```json
"Explicit source frame origin `[x, y, z]` (or `\"origin\"` for `[0, 0, 0]`), or\n`{\"points\": [[x,y,z], ...]}` for the average of several points (points spread evenly\nround a hole or a ring give its middle), projected orthogonally onto the primary plane."
```

Native metadata comparison only; runtime compatibility is not verified.
