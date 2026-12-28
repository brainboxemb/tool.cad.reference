{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.auto_center_mark.exclude — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.auto_center_mark.exclude.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.auto_center_mark.exclude.md)

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/GridLineResult ` | See value pair 1 | See value pair 1 |
| ` /properties/bolt_circles/description ` | ` "The bolt circles the view's holes make, read before exclusions: each is drawn while any of\nits holes keeps its mark." ` | ` "The bolt circles the view's holes make, while its kinds draw them, read before exclusions:\neach is drawn while any of its holes' marks isn't hidden." ` |
| ` /properties/grid_lines ` | See value pair 3 | See value pair 3 |
| ` /properties/kinds ` | **Not present** | `` {"description": "The kinds the view draws now, while its marks are on, as `KindsParams` names them."} `` |
| ` /properties/own_kinds ` | **Not present** | ` {"description": "Whether the view keeps kinds of its own; false: it follows its parent's, then the drawing's.", "type": "boolean"} ` |

#### Value pair 1: ` /$defs/GridLineResult `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "description": "A centre line through one row or one column of a hole grid.",
  "properties": {
    "ends": {
      "description": "Its ends, the centres of the first and the last hole on it, in model millimetres.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "marks": {
      "description": "How many automatic marks it passes through.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "ends",
    "marks"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /properties/grid_lines `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "description": "The centre lines through the rows and columns of the view's hole grids, while its kinds draw\nthem, read before exclusions: each is drawn while any of its holes' marks isn't hidden.",
  "items": {
    "$ref": "#/$defs/GridLineResult"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
