{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "surface.extrude — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-surface.extrude.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/surface.extrude.md)

[Current command](../commands/surface.extrude.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/Point3 ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/distance/$ref ` | ` "#/$defs/LengthExpr" ` | **Not present** |
| ` /properties/distance/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}] ` |
| ` /properties/distance/description ` | `` "How far: the length one way; with `direction: symmetric`, the total (per side with\n`convention: legacy_per_side`); with `distance2`, the first side's length." `` | `` "How far: the length one way; with `direction: symmetric`, the total (per side with\n`convention: legacy_per_side`); with `distance2`, the first side's length. Required\nunless `to` or `to_next` is given." `` |
| ` /properties/to ` | **Not present** | ` {"$ref": "#/$defs/Point3", "description": "End at this face, vertex or point (To Object). A curved or slanted face trims the walls\nwhere they meet its surface."} ` |
| ` /properties/to_next ` | See value pair 7 | See value pair 7 |
| ` /properties/to_offset ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "How far past `to` to go: to a point or a flat face square to the extrusion only."} `` |
| ` /required ` | ` ["distance"] ` | **Not present** |

#### Value pair 1: ` /$defs/Point3 `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "y": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
}
```

#### Value pair 2: ` /description `

**0.49.0**

```json
"Extrude a sketch's curves or profiles into a surface body: walls only, no caps.\n\nThe extent keys `solid.extrude` has beyond these (`through_all`, `extent`, `taper`, `corner`,\n`to`, `to_offset` and `from`) are left out: a surface extrude refuses the first ones as \"not\nsupported yet\" and does nothing with the others."
```

**0.50.0**

```json
"Extrude a sketch's curves or profiles into a surface body: walls only, no caps.\n\nThe extent keys `solid.extrude` has beyond these (`through_all`, `extent`, `taper`, `corner`\nand `from`) are left out: a surface extrude refuses the first ones as \"not supported yet\" and\ndoes nothing with the others."
```

#### Value pair 7: ` /properties/to_next `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "default": null,
  "description": "To Next: each wall runs on, one way as `direction` says, until it first meets a solid or\nsurface body (its faces as they are). Takes no `distance`, `distance2`, `to` or\n`to_offset`.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
