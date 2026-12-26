{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.view.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.view.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.edit.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ArrowSide ` | **Not present** | ` {"description": "The side of the line, walked from its first point, its arrows point to: the side kept and seen.", "enum": ["left", "right"], "type": "string"} ` |
| ` /$defs/CuttingLineParam ` | See value pair 2 | See value pair 2 |
| ` /$defs/DrawingViewId/description ` | ` "A view's id: 13 characters of lowercase Crockford base32." ` | ` "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |
| ` /$defs/DrawingViewId/pattern ` | ` "^[0-9a-hjkmnp-tv-z]{13}$" ` | **Not present** |
| ` /$defs/FlatAlignment ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FlatEdgeAlignment"}, {"$ref": "#/$defs/FlatBendAlignment"}], "description": "A flat view's resolve-once alignment. No flat reference is saved."} ` |
| ` /$defs/FlatAlignmentAxis ` | **Not present** | ` {"enum": ["horizontal", "vertical"], "type": "string"} ` |
| ` /$defs/FlatBendAlignment ` | See value pair 7 | See value pair 7 |
| ` /$defs/FlatEdgeAlignment ` | **Not present** | ` {"enum": ["longest_edge"], "type": "string"} ` |
| ` /$defs/SectionKind ` | **Not present** | ` {"description": "full: one straight cut; half: a cut to the middle that turns away from its arrows; offset: a stepped cut; aligned is refused as not supported yet.", "enum": ["full", "half", "offset", "aligned"], "type": "string"} ` |
| ` /$defs/ViewSet/description ` | See value pair 10 | See value pair 10 |
| ` /$defs/ViewSet/properties/align ` | **Not present** | ` {"$ref": "#/$defs/FlatAlignment", "description": "Resolve a current flat bend or its longest straight outer edge once, saving only rotation."} ` |
| ` /$defs/ViewSet/properties/hatch_thin_faces ` | **Not present** | ` {"default": null, "description": "Hatch thin faces in this section view instead of painting them solid. Not available for offset sections.", "type": "boolean"} ` |
| ` /$defs/ViewSet/properties/line ` | **Not present** | `` {"$ref": "#/$defs/CuttingLineParam", "description": "A section view's cutting line, as `drawing.view.section` takes it: the cut moved or reshaped."} `` |
| ` /$defs/ViewSet/properties/name ` | **Not present** | ` {"default": null, "description": "What it is called wherever the app names it (#24734): one line, printed as its label's name\nline when the label has none of its own; \"\" for the name the app gives it.", "type": "string"} ` |
| ` /properties/view/description ` | **Not present** | ` "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |

#### Value pair 2: ` /$defs/CuttingLineParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "A section view's cutting line, as the drawing saves it.",
  "properties": {
    "arrows": {
      "$ref": "#/$defs/ArrowSide"
    },
    "kind": {
      "$ref": "#/$defs/SectionKind"
    },
    "points": {
      "description": "2 to 32 points on the parent view's plane, in model millimetres from its origin: full 2, half\nand aligned 3, offset an even number from 4.",
      "items": {
        "$ref": "#/$defs/Point2"
      },
      "maxItems": 32,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "kind",
    "points",
    "arrows"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /$defs/FlatBendAlignment `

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

#### Value pair 10: ` /$defs/ViewSet/description `

**0.61.0**

```json
"The settings `drawing.view.edit` changes, each only when given. For those that can follow\nthe view's parent, `null` means follow it (a base view's scale can't: it has no parent; a base\nview's line group follows its sheet's, then its drawing's)."
```

**0.73.0**

```json
"The settings `drawing.view.edit` changes, each only when given. For those that can follow\nthe view's parent, `null` means follow it (a base\nor flat pattern view's scale follows its sheet's, and can't when the sheet has none; a base view's\nline group follows its sheet's, then its drawing's)."
```

Native metadata comparison only; runtime compatibility is not verified.
