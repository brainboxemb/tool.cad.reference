{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.include_3d — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.include_3d.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.include_3d.md)

[Current command](../commands/sketch.include_3d.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.54.1**

```json
"Include model edges, vertices, and other sketches' curves and points in the active sketch as\nlinked geometry; curves out of the sketch plane are flattened onto it. Takes the references of\n`sketch.project`, and always keeps the link. One undo step."
```

**0.56.0**

```json
"Include model edges, faces, vertices, and other sketches' curves and points in the active\nsketch as linked geometry; references off the sketch plane stay in 3D space. Takes the\nreferences of `sketch.project`, and always keeps the link. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
