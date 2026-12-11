{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sheet.flat_pattern — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sheet.flat_pattern.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.flat_pattern.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/FlatBore/properties/panel ` | **Not present** | ` {"description": "The panel it is drilled into, by number from 0.", "format": "uint", "minimum": 0, "type": "integer"} ` |
| ` /$defs/FlatBore/required ` | ` ["start", "axis", "diameter", "length"] ` | ` ["panel", "start", "axis", "diameter", "length"] ` |
| ` /$defs/FlatRoll ` | See value pair 3 | See value pair 3 |
| ` /$defs/FlatRollEdge ` | See value pair 4 | See value pair 4 |
| ` /$defs/FlatRollLine ` | See value pair 5 | See value pair 5 |
| ` /properties/roll_lines ` | **Not present** | ` {"description": "The lines across each roll: where it starts, where it ends and its middle.", "items": {"$ref": "#/$defs/FlatRollLine"}, "type": "array"} ` |
| ` /properties/roll_table ` | **Not present** | ` {"description": "Each roll's row.", "items": {"$ref": "#/$defs/FlatRoll"}, "type": "array"} ` |
| ` /properties/rolls ` | **Not present** | ` {"description": "How many of the sheet's panels are rolls.", "format": "uint", "minimum": 0, "type": "integer"} ` |
| ` /required ` | ` ["body", "rule", "thickness", "k_factor", "flat_size_mm", "blank_size_mm", "blank_angle_deg", "blank_axes", "cutout_shapes", "pockets", "bends", "unfolded", "perforations", "bend_zones"] ` | ` ["body", "rule", "thickness", "k_factor", "flat_size_mm", "blank_size_mm", "blank_angle_deg", "blank_axes", "cutout_shapes", "pockets", "bends", "roll_lines", "roll_table", "rolls", "unfolded", "perforations", "bend_zones"] ` |

#### Value pair 3: ` /$defs/FlatRoll `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "A roll of the flat (a rolled panel: part of a cylinder or a cone), as a bend has its row.",
  "properties": {
    "angle_deg": {
      "description": "How far it turns, in degrees.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "length": {
      "description": "Its length along its rulings, and how wide it lies in the flat, in mm.",
      "format": "double",
      "type": "number"
    },
    "panel": {
      "description": "Its panel, by number from 0.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "radius": {
      "description": "The inside radius, in mm; `null` for a cone, whose radius runs along it.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "roll": {
      "description": "The roll's number, from 1.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "width": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "roll",
    "panel",
    "radius",
    "angle_deg",
    "length",
    "width"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/FlatRollEdge `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "Which of a roll's lines a [`FlatRollLine`] is.",
  "oneOf": [
    {
      "const": "start",
      "description": "Where the roll starts.",
      "type": "string"
    },
    {
      "const": "end",
      "description": "Where it ends.",
      "type": "string"
    },
    {
      "const": "middle",
      "description": "Its middle.",
      "type": "string"
    }
  ]
}
```

#### Value pair 5: ` /$defs/FlatRollLine `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "A line across a roll in the flat, along its rulings, as a bend has its centre line.",
  "properties": {
    "end": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "line": {
      "$ref": "#/$defs/FlatRollEdge"
    },
    "panel": {
      "description": "The roll's panel, by number from 0.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "start": {
      "description": "The line, from `start` to `end`.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "panel",
    "line",
    "start",
    "end"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
