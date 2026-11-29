{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "surface.extend — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-surface.extend.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/surface.extend.md)

[Current command](../commands/surface.extend.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/stays_surface ` | **Not present** | ` {"default": null, "description": "A result whose shells close stays a surface body, which Stitch makes a solid. Default:\ntrue. False makes a solid of it, as features saved before it keep.", "type": ["boolean", "null"]} ` |
| ` /properties/up_to/anyOf ` | See value pair 2 | See value pair 2 |
| ` /properties/up_to/description ` | `` "Extend up to this instead of by `distance`: `bounds`, back to the surface's own bounds (natural mode only); a face, its surface extended; or a plane." `` | `` "Extend up to this instead of by `distance`: `bounds`, back to the surface's own bounds (natural mode only); a face, its surface extended; a whole body, where the surface first runs into any of its faces (natural mode only); or a plane." `` |

#### Value pair 2: ` /properties/up_to/anyOf `

**0.49.0**

```json
[
  {
    "const": "bounds"
  },
  {
    "additionalProperties": false,
    "properties": {
      "body": {
        "description": "The body, by name.",
        "type": "string"
      },
      "point": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "body",
      "point"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/Plane"
  }
]
```

**0.50.0**

```json
[
  {
    "const": "bounds"
  },
  {
    "additionalProperties": false,
    "properties": {
      "body": {
        "description": "The body, by name.",
        "type": "string"
      },
      "point": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "body",
      "point"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "body": {
        "description": "The body, by name.",
        "type": "string"
      }
    },
    "required": [
      "body"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/Plane"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
