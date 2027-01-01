{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "joint.origin — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-joint.origin.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.origin.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/past_chamfer ` | **Not present** | `` {"description": "With `circle` on a hole's cylindrical wall: reach the flat end over widening internal\ncones. Default false.", "type": ["boolean", "null"]} `` |
| ` /properties/point/description ` | See value pair 2 | See value pair 2 |
| ` /properties/slot_faces ` | **Not present** | `` {"description": "With `point`, follow the middle of a straight slot by the names of the face around\nthe opening and the two round walls.", "items": {"type": "string"}, "maxItems": 3, "minItems": 3, "type": "array"} `` |

#### Value pair 2: ` /properties/point/description `

**0.77.0**

```json
"A point: the frame's origin there, z along `z` (default: the world's z), x along `x`. It is\nfixed in the part and does not follow a hole or a face that moves: use `circle` for a hole.\nOr with `sketch`, a sketch point id (e.g. `c1.center`, `p1`, `origin`), which follows the\nsketch."
```

**0.79.0**

```json
"A point: the frame's origin there, z along `z` (default: the world's z), x along `x`. It is\nfixed in the part unless `slot_faces` names a slot opening. Use `circle` for a hole.\nOr with `sketch`, a sketch point id (e.g. `c1.center`, `p1`, `origin`), which follows the\nsketch."
```

Native metadata comparison only; runtime compatibility is not verified.
