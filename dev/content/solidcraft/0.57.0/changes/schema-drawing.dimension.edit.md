{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.dimension.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-drawing.dimension.edit.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/drawing.dimension.edit.md)

[Current command](../commands/drawing.dimension.edit.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/DimensionSet/properties/tolerance ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ToleranceParam"}, {"type": "null"}], "description": "Tolerance or ISO 286 fit code (`{plus, minus}`, `{upper, lower}`, or `{fit: \"H7\"}`), or\n`null` to remove it."} `` |
| ` /$defs/FitToleranceParam ` | **Not present** | `` {"additionalProperties": false, "description": "An ISO 286 fit code, e.g. `\"H7\"`.", "properties": {"fit": {"type": "string"}}, "required": ["fit"], "type": "object"} `` |
| ` /$defs/LimitsToleranceParam ` | See value pair 3 | See value pair 3 |
| ` /$defs/PlusMinusToleranceParam ` | See value pair 4 | See value pair 4 |
| ` /$defs/ToleranceParam ` | See value pair 5 | See value pair 5 |

#### Value pair 3: ` /$defs/LimitsToleranceParam `

**0.56.0**

Not present.

**0.57.0**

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

#### Value pair 4: ` /$defs/PlusMinusToleranceParam `

**0.56.0**

Not present.

**0.57.0**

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

#### Value pair 5: ` /$defs/ToleranceParam `

**0.56.0**

Not present.

**0.57.0**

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

Native metadata comparison only; runtime compatibility is not verified.
