{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "parts.fastener — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-parts.fastener.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/parts.fastener.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/BorePick ` | See value pair 1 | See value pair 1 |
| ` /$defs/BorePickKind ` | **Not present** | ` {"enum": ["edge", "face"], "type": "string"} ` |
| ` /properties/picks ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/BorePick `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "properties": {
    "body": {
      "type": "string"
    },
    "index": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "point": {
      "$ref": "#/$defs/Point3"
    },
    "type": {
      "$ref": "#/$defs/BorePickKind"
    }
  },
  "required": [
    "type",
    "body",
    "index",
    "point"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /properties/picks `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "Structured face or edge selections on bore walls, countersinks, their rims, or flat faces\n(at most 1000). Preserves the exact picked surface when coordinates would be ambiguous.\nMutually exclusive with `at`.",
  "items": {
    "$ref": "#/$defs/BorePick"
  },
  "maxItems": 1000,
  "minItems": 1,
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
