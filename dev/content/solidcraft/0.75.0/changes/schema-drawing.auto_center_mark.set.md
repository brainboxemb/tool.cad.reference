{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.auto_center_mark.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.auto_center_mark.set.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.auto_center_mark.set.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/KindsParams ` | See value pair 1 | See value pair 1 |
| ` /properties/inherit ` | **Not present** | ` {"default": false, "description": "Drop the view's own kinds, so it follows its parent's, then the drawing's.", "type": "boolean"} ` |
| ` /properties/kinds ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/KindsParams"}, {"type": "null"}], "description": "The kinds the view keeps, as its own: those left out keep the values it follows now."} ` |

#### Value pair 1: ` /$defs/KindsParams `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "additionalProperties": false,
  "description": "Which automatic centre marks and lines are drawn. One left out keeps its value.",
  "properties": {
    "axes": {
      "default": null,
      "description": "Centre lines of round features seen from the side.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "bolt_circles": {
      "default": null,
      "description": "Circles through holes laid evenly round one circle.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "holes": {
      "default": null,
      "description": "Marks on round holes.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "max_radius_mm": {
      "default": null,
      "description": "The largest radius that gets a mark, in model millimetres; 0 for no upper limit.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "min_arc_deg": {
      "default": null,
      "description": "The least angle an arc short of a whole circle covers to get a mark, in degrees; 360 for\nwhole circles only.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "min_radius_mm": {
      "default": null,
      "description": "The smallest radius that gets a mark, in model millimetres.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "patterns": {
      "default": null,
      "description": "Centre lines through the rows and columns of holes laid out as a rectangular grid.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "rounds": {
      "default": null,
      "description": "Marks on other round edges: bosses, rims, fillets' arcs.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "type": "object"
}
```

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
