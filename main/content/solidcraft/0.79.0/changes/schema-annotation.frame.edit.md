{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.frame.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-annotation.frame.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.frame.edit.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/DatumRefParam/properties/material/default ` | **Not present** | ` null ` |
| ` /$defs/FrameSet/properties/filters ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/FrameSet/properties/filters `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": null,
  "description": "Replace the filter declarations. An empty list clears them.",
  "items": {
    "additionalProperties": false,
    "properties": {
      "kind": {
        "enum": [
          "gaussian"
        ],
        "type": "string"
      },
      "owner": {
        "enum": [
          "feature",
          "tolerance"
        ],
        "type": "string"
      },
      "parameters": {
        "description": "Cut-off length first. Keep subsequent length and count parameters in order.",
        "items": {
          "additionalProperties": false,
          "maxProperties": 1,
          "minProperties": 1,
          "properties": {
            "count": {
              "maximum": 4294967295,
              "minimum": 1,
              "type": "integer"
            },
            "mm": {
              "exclusiveMinimum": 0,
              "type": "number"
            },
            "um": {
              "exclusiveMinimum": 0,
              "type": "number"
            }
          },
          "type": "object"
        },
        "maxItems": 8,
        "minItems": 1,
        "type": "array"
      }
    },
    "required": [
      "kind",
      "owner",
      "parameters"
    ],
    "type": "object"
  },
  "maxItems": 2,
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
