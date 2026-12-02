{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "mesh.section_stack — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-mesh.section_stack.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/mesh.section_stack.md)

[Current command](../commands/mesh.section_stack.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/SketchPlane/anyOf ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/Direction3 `

**0.52.0**

Not present.

**0.53.0**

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
  "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
}
```

#### Value pair 2: ` /$defs/SketchPlane/anyOf `

**0.52.0**

```json
[
  {
    "type": "string"
  },
  {
    "maximum": 18446744073709551615,
    "minimum": 0,
    "type": "integer"
  },
  {
    "properties": {
      "body": {
        "description": "Goes with `index`: give both or neither.",
        "minLength": 1,
        "type": "string"
      },
      "face": {
        "$ref": "#/$defs/Point3"
      },
      "fixed": {
        "type": "boolean"
      },
      "index": {
        "description": "Goes with `body`: give both or neither.",
        "minimum": 0,
        "type": "integer"
      },
      "path": {
        "items": {
          "minimum": 1,
          "type": "integer"
        },
        "maxItems": 64,
        "type": "array"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "face"
      ]
    },
    "properties": {
      "origin": {
        "anyOf": [
          {
            "$ref": "#/$defs/PointExpr3"
          },
          {
            "type": "null"
          }
        ]
      },
      "x_dir": {
        "$ref": "#/$defs/Point3"
      },
      "y_dir": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "x_dir",
      "y_dir"
    ],
    "type": "object"
  }
]
```

**0.53.0**

```json
[
  {
    "type": "string"
  },
  {
    "maximum": 18446744073709551615,
    "minimum": 0,
    "type": "integer"
  },
  {
    "properties": {
      "body": {
        "description": "Goes with `index`: give both or neither.",
        "minLength": 1,
        "type": "string"
      },
      "face": {
        "$ref": "#/$defs/Point3"
      },
      "fixed": {
        "type": "boolean"
      },
      "index": {
        "description": "Goes with `body`: give both or neither.",
        "minimum": 0,
        "type": "integer"
      },
      "path": {
        "items": {
          "minimum": 1,
          "type": "integer"
        },
        "maxItems": 64,
        "type": "array"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "face"
      ]
    },
    "properties": {
      "origin": {
        "anyOf": [
          {
            "$ref": "#/$defs/PointExpr3"
          },
          {
            "type": "null"
          }
        ]
      },
      "x_dir": {
        "$ref": "#/$defs/Direction3"
      },
      "y_dir": {
        "$ref": "#/$defs/Direction3"
      }
    },
    "required": [
      "x_dir",
      "y_dir"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
