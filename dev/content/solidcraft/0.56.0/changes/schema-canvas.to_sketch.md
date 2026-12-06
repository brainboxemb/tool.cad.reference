{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "canvas.to_sketch — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-canvas.to_sketch.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/canvas.to_sketch.md)

[Current command](../commands/canvas.to_sketch.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/TraceRegion ` | See value pair 1 | See value pair 1 |
| ` /not ` | See value pair 2 | See value pair 2 |
| ` /properties/keep_small_contours ` | **Not present** | ` {"default": null, "description": "Keep small contours when tracing explicit regions. Omitted or false keeps existing filtering.", "type": ["boolean", "null"]} ` |
| ` /properties/regions ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/TraceRegion `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "additionalProperties": false,
  "description": "One connected colour region on the canvas plane.",
  "properties": {
    "at": {
      "$ref": "#/$defs/Point2",
      "description": "Seed point on the canvas plane, in mm."
    },
    "tolerance": {
      "description": "Colour difference from the seed, from 0 to 100.",
      "format": "double",
      "maximum": 100.0,
      "minimum": 0.0,
      "type": "number"
    }
  },
  "required": [
    "at",
    "tolerance"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /not `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "properties": {
        "at": {
          "not": {
            "type": "null"
          }
        }
      },
      "required": [
        "at"
      ]
    },
    {
      "properties": {
        "tolerance": {
          "not": {
            "type": "null"
          }
        }
      },
      "required": [
        "tolerance"
      ]
    }
  ],
  "properties": {
    "regions": {
      "not": {
        "type": "null"
      }
    }
  },
  "required": [
    "regions"
  ]
}
```

#### Value pair 4: ` /properties/regions `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "Regions traced together with their own colour tolerances. Takes 1 to 64 regions.\nCannot be combined with `at` or `tolerance`.",
  "items": {
    "$ref": "#/$defs/TraceRegion"
  },
  "maxItems": 64,
  "minItems": 1,
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
