{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "view.reset_home — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-view.reset_home.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.reset_home.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/ViewEntry/properties/frame ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ViewEntryFrame"}, {"type": "null"}], "description": "The design frame the angles are in: the design's own FRONT and TOP when the view was\nsaved, or the frame its camera named. Left out: the up axis."} ` |
| ` /$defs/ViewEntryFrame ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/ViewEntryFrame `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "The design frame a named view's angles are in: two world axes at right angles.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "front": {
      "description": "Out of the FRONT face, a world axis: [x, y, z].",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "top": {
      "description": "Out of the TOP face, a world axis: [x, y, z].",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "front",
    "top"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
