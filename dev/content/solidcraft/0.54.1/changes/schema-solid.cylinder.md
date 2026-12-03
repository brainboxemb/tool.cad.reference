{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "solid.cylinder — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-solid.cylinder.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/solid.cylinder.md)

[Current command](../commands/solid.cylinder.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/references/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/references/description `

**0.53.0**

```json
"Up to two straight edges of the face it stands on, each `{edge: [x, y, z], distance: expr}`\n(as `solid.hole`'s): the base centre goes that far from each edge's line, in the face's\nplane, and follows the edges. With a numeric `base` only."
```

**0.54.1**

```json
"Up to two straight edges of the face it stands on, each `{edge: [x, y, z], distance: expr}`\n(as `solid.hole`'s): the base centre goes that far from each edge's line, in the face's\nplane, and follows the edges. Or one circle or arc edge square to the axis,\n`{circle: [x, y, z], offset?: [x, y]}`: the base centre goes on its centre, moved by the\noffset. With a numeric `base` only."
```

Native metadata comparison only; runtime compatibility is not verified.
