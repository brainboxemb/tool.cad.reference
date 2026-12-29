{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "surface.trim — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-surface.trim.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.trim.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/stitch/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/stitch/description `

**0.75.0**

```json
"Mutual trim only (with `with`), default false: the kept pieces are sewn into `body`, and\n`with` is then gone; refused where they share no edge."
```

**0.76.0**

```json
"Mutual trim only (with `with`), default false: the kept pieces are sewn into `body`, and\n`with` is then gone, the body a Stitch of the kept pieces makes: an edge joins two faces, so\nwhere a piece ends on the middle or a seam of another the faces are not all joined there, and\nthe warning says so. Refused where they meet along no edge."
```

Native metadata comparison only; runtime compatibility is not verified.
