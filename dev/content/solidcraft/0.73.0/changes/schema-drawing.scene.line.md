{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.scene.line — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.scene.line.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.scene.line.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/prefer_hidden ` | **Not present** | ` {"default": false, "description": "Prefer a hidden model edge in the band. The ordinary nearest line wins by default.", "type": "boolean"} ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FlatHitResult ` | See value pair 1 | See value pair 1 |
| ` /properties/flat ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FlatHitResult"}, {"type": "null"}], "description": "On a flat pattern view, which draws no model lines: the place of its flat the point names."} ` |

#### Value pair 1: ` /$defs/FlatHitResult `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A place of a flat pattern view's flat a point names (#19754): a straight edge, a bend line or a\nround cut-out.",
  "properties": {
    "body": {
      "description": "The sheet metal body whose flat the view draws.",
      "type": "string"
    },
    "distance_mm": {
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "place": {
      "description": "`{edge: [x, y]}`, `{bend: [x, y]}` or `{hole: [x, y]}`: a point on it (a hole's centre) in the\nflat's own millimetres, as `drawing.dimension.add`'s flat kinds take a place."
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "view",
    "body",
    "place",
    "distance_mm"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
