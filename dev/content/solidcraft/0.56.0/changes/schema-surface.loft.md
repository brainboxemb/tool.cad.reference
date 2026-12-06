{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "surface.loft — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-surface.loft.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/surface.loft.md)

[Current command](../commands/surface.loft.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/connectors ` | See value pair 1 | See value pair 1 |
| ` /properties/leave ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/connectors `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "Points the walls join (at most 64): each connector one point on every section, in the sections' order. The vertices between two connectors pair as the loft pairs them without connectors. Planar sketch sections, both ends g0.",
  "items": {
    "items": {
      "additionalProperties": false,
      "properties": {
        "at": {
          "description": "The fraction of the curve's own parameter in its drawn direction, 0 at its start and 1 at its end.",
          "maximum": 1,
          "minimum": 0,
          "type": "number"
        },
        "curve": {
          "description": "The id of a curve of the section's sketch.",
          "maxLength": 256,
          "minLength": 1,
          "type": "string"
        }
      },
      "required": [
        "curve",
        "at"
      ],
      "type": "object"
    },
    "maxItems": 50,
    "minItems": 2,
    "type": "array"
  },
  "maxItems": 64,
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 2: ` /properties/leave `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "How the loft leaves its first section and arrives at its last: two entries, each null (as without it) or {angle, strength}. Planar sketch sections, both ends g0, no rails.",
  "items": {
    "anyOf": [
      {
        "type": "null"
      },
      {
        "additionalProperties": false,
        "properties": {
          "angle": {
            "description": "Degrees the direction the loft leaves the section in turns, positive outwards. Default 0.",
            "maximum": 85,
            "minimum": -85,
            "type": "number"
          },
          "strength": {
            "description": "How strongly the loft holds that direction against the loft without it, above 0 and below 3. Default 1.",
            "exclusiveMaximum": 3,
            "exclusiveMinimum": 0,
            "type": "number"
          }
        },
        "type": "object"
      }
    ]
  },
  "maxItems": 2,
  "minItems": 2,
  "type": [
    "array",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
