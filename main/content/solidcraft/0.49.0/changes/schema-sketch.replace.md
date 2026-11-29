{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "sketch.replace — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-sketch.replace.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/sketch.replace.md)

[Current command](../commands/sketch.replace.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/keep_ids ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /description `

**0.48.1**

```json
"Replace the contents of a sketch with a copy of another sketch's, in one undo step. The sketch\nkeeps its plane, its place in the timeline and the features built on it."
```

**0.49.0**

```json
"Replace the contents of a sketch with a copy of another sketch's, in one undo step. The sketch\nkeeps its plane, its place in the timeline and the features built on it. Its new curves and\npoints get new ids, so a feature that names an old curve or point (such as an extrude side\nface `<Extrude>:side:l6`) must be reselected, unless `keep_ids` is true."
```

#### Value pair 2: ` /properties/keep_ids `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "default": false,
  "description": "Give the new curves and points the ids they have in `from` (default: new ids, so nothing\nthat named the old contents finds a new, unrelated curve). Use it to bring an edited copy\nof the same sketch back, so the features built on its curves still find them.",
  "type": "boolean"
}
```

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/ids ` | **Not present** | `` {"additionalProperties": {"type": "string"}, "description": "Each curve and point id of `from` with the id its copy has in this sketch.", "type": "object"} `` |
| ` /required ` | ` ["sketch_id", "from", "curves", "points", "constraints", "sketch"] ` | ` ["sketch_id", "from", "curves", "points", "constraints", "ids", "sketch"] ` |

Native metadata comparison only; runtime compatibility is not verified.
