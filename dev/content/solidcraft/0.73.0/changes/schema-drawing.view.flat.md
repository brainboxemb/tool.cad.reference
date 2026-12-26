{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.view.flat — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.view.flat.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.flat.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FlatAlignment ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FlatEdgeAlignment"}, {"$ref": "#/$defs/FlatBendAlignment"}], "description": "A flat view's resolve-once alignment. No flat reference is saved."} ` |
| ` /$defs/FlatAlignmentAxis ` | **Not present** | ` {"enum": ["horizontal", "vertical"], "type": "string"} ` |
| ` /$defs/FlatBendAlignment ` | See value pair 3 | See value pair 3 |
| ` /$defs/FlatEdgeAlignment ` | **Not present** | ` {"enum": ["longest_edge"], "type": "string"} ` |
| ` /properties/align ` | **Not present** | ` {"$ref": "#/$defs/FlatAlignment", "description": "Resolve a current flat bend or its longest straight outer edge once; cannot be combined with turn."} ` |
| ` /properties/position_mm/description ` | See value pair 6 | See value pair 6 |

#### Value pair 3: ` /$defs/FlatBendAlignment `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "bend": {
      "description": "A current bend number from sheet.flat_pattern, numbered from 1, not a persistent reference.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "to": {
      "$ref": "#/$defs/FlatAlignmentAxis"
    }
  },
  "required": [
    "bend",
    "to"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /properties/position_mm/description `

**0.61.0**

```json
"Where its centre goes, in paper millimetres from the sheet's lower-left corner (the sheet's\ncentre when not given)."
```

**0.73.0**

```json
"Where its centre goes, in paper millimetres from the sheet's lower-left corner (when not given,\nthe sheet's centre; with its scale fitted, the middle of the room above, below or beside the\ntitle block when that holds it at a larger preset)."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/warnings ` | **Not present** | ` {"description": "A projected view lined up on the other side of its parent than the one asked for, or a flat pattern\nview whose perforations have more holes than a sheet draws.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
