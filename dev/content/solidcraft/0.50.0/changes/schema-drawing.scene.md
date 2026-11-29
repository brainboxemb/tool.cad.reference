{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "drawing.scene — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-drawing.scene.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/drawing.scene.md)

[Current command](../commands/drawing.scene.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/SheetAnnotationFailure ` | See value pair 1 | See value pair 1 |
| ` /$defs/SheetPaperScene/properties/groups/items/properties/kind/enum ` | ` ["drawing_border", "sheet_image", "view", "dimension", "note", "view_label", "balloon", "parts_list", "revision_table", "fill", "sketch", "revision_tag", "title_block"] ` | ` ["drawing_border", "sheet_image", "view", "dimension", "note", "view_label", "centre_mark", "centre_line", "balloon", "parts_list", "revision_table", "fill", "sketch", "revision_tag", "title_block"] ` |
| ` /properties/annotation_failures ` | **Not present** | ` {"description": "Centre annotations omitted and why.", "items": {"$ref": "#/$defs/SheetAnnotationFailure"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/SheetAnnotationFailure `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "description": "A centre annotation omitted from the scene and why.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kind": {
      "type": "string"
    },
    "object": {
      "type": "string"
    },
    "reason": {
      "type": "string"
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "object",
    "view",
    "kind",
    "reason"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
