{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "drawing.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-drawing.export.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/drawing.export.md)

[Current command](../commands/drawing.export.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/ExportText ` | See value pair 1 | See value pair 1 |
| ` /properties/text ` | **Not present** | ` {"$ref": "#/$defs/ExportText", "description": "PDF only: how its text is written (text when not given)."} ` |

#### Value pair 1: ` /$defs/ExportText `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "description": "How a sheet PDF carries its text.",
  "oneOf": [
    {
      "const": "text",
      "description": "Real text in an embedded font, with a map back to Unicode: it looks as outlines do, and a\nviewer selects, searches and copies it.",
      "type": "string"
    },
    {
      "const": "outlines",
      "description": "Glyph outlines only, as earlier versions wrote: the file holds no text.",
      "type": "string"
    }
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/SheetAnnotationFailure ` | See value pair 1 | See value pair 1 |
| ` /properties/annotation_failures ` | **Not present** | `` {"description": "Centre annotations omitted and why, as `drawing.scene` reports them.", "items": {"$ref": "#/$defs/SheetAnnotationFailure"}, "type": "array"} `` |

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
