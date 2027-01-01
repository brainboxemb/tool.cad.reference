{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "selection.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-selection.delete.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/selection.delete.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/to_marker ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/to_marker `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": null,
  "description": "With the history rolled back, check only the features before the marker: the ones after it\nare not built, and `unchecked` names them. Default: false, the whole history is checked.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/lost_canvases ` | **Not present** | ` {"description": "The names of the canvases that take their size and place from a sketch that would go or\nwent. They stay in the design, at the size and place set by hand. Left out when none.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/unchecked ` | **Not present** | `` {"description": "The features after the marker that `to_marker` left unchecked. Left out when none.", "items": {"type": "string"}, "type": "array"} `` |

Native metadata comparison only; runtime compatibility is not verified.
