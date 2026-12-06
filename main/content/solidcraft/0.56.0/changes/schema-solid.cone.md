{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "solid.cone — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-solid.cone.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/solid.cone.md)

[Current command](../commands/solid.cone.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/all_bodies_touched ` | **Not present** | `` {"description": "True with no `targets`: a Join, Cut or Intersect takes every body it touches each time\nthe model rebuilds, hidden or not, without a default of its own: the window's All.", "type": "boolean"} `` |
| ` /properties/references ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/references `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "default": null,
  "description": "Placed as `solid.cylinder` is: up to two straight edges of the face it stands on, each\n`{edge: [x, y, z], distance: expr}`, or one `{circle: [x, y, z], offset?: [x, y]}` whose\ncentre it takes. With a numeric `base` only.",
  "items": true,
  "type": [
    "array",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
