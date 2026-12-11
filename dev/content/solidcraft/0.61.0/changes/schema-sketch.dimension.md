{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.dimension — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.dimension.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.dimension.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/FitToleranceParam ` | **Not present** | `` {"additionalProperties": false, "description": "An ISO 286 fit code, e.g. `\"H7\"`.", "properties": {"fit": {"type": "string"}}, "required": ["fit"], "type": "object"} `` |
| ` /$defs/LimitsToleranceParam ` | See value pair 2 | See value pair 2 |
| ` /$defs/PlusMinusToleranceParam ` | See value pair 3 | See value pair 3 |
| ` /$defs/ToleranceParam ` | See value pair 4 | See value pair 4 |
| ` /properties/far ` | See value pair 5 | See value pair 5 |
| ` /properties/tolerance ` | **Not present** | `` {"$ref": "#/$defs/ToleranceParam", "description": "The dimension's tolerance or ISO 286 fit code (RFC 0025): `{plus, minus}` deviations or\n`{upper, lower}` limits in the design's units (degrees for an angle), or `{fit: \"H7\"}`."} `` |

#### Value pair 2: ` /$defs/LimitsToleranceParam `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "additionalProperties": false,
  "description": "Absolute upper and lower limits, in the drawing's units (degrees for an angle).",
  "properties": {
    "lower": {
      "format": "double",
      "type": "number"
    },
    "upper": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "upper",
    "lower"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/PlusMinusToleranceParam `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "additionalProperties": false,
  "description": "Symmetric or asymmetric deviations from the nominal, in the drawing's units (degrees for an angle).",
  "properties": {
    "minus": {
      "description": "Lower deviation below nominal (`-minus`, e.g. `0.1` for `±0.1`).",
      "format": "double",
      "type": "number"
    },
    "plus": {
      "description": "Upper deviation above nominal (`+plus`).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "plus",
    "minus"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/ToleranceParam `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/PlusMinusToleranceParam"
    },
    {
      "$ref": "#/$defs/LimitsToleranceParam"
    },
    {
      "$ref": "#/$defs/FitToleranceParam"
    }
  ],
  "description": "Tolerance or fit code on a single drawing dimension: `{plus, minus}` deviations,\n`{upper, lower}` limits, or `{fit: \"H7\"}`."
}
```

#### Value pair 5: ` /properties/far `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "Ids from `entities` of circles or arcs to measure to their far edge, the side that faces\naway from the other entity (#26202): from a line, the distance to the far edge; between\ntwo circles, the far edge of each one named (both: the overall extent); a slot's two caps\nboth named: the slot's overall length. Default: none, the near edges.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
