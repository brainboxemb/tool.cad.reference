{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.constraint.coincident — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.constraint.coincident.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.constraint.coincident.md)

[Current command](../commands/sketch.constraint.coincident.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/CoincidentOperand/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/CoincidentOperand/anyOf `

**0.54.1**

```json
[
  {
    "type": "string"
  },
  {
    "anyOf": [
      {
        "required": [
          "edge"
        ]
      },
      {
        "required": [
          "vertex"
        ]
      }
    ],
    "properties": {
      "body": {
        "type": "string"
      },
      "edge": {
        "$ref": "#/$defs/Point3"
      },
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "type": "object"
  },
  {
    "properties": {
      "midpoint": {
        "type": "string"
      }
    },
    "required": [
      "midpoint"
    ],
    "type": "object"
  },
  {
    "properties": {
      "midpoint": {
        "properties": {
          "body": {
            "type": "string"
          },
          "edge": {
            "$ref": "#/$defs/Point3"
          }
        },
        "required": [
          "edge"
        ],
        "type": "object"
      }
    },
    "required": [
      "midpoint"
    ],
    "type": "object"
  }
]
```

**0.56.0**

```json
[
  {
    "type": "string"
  },
  {
    "anyOf": [
      {
        "required": [
          "edge"
        ]
      },
      {
        "required": [
          "vertex"
        ]
      },
      {
        "required": [
          "sketch",
          "curve"
        ]
      },
      {
        "required": [
          "sketch",
          "point"
        ]
      },
      {
        "required": [
          "axis"
        ]
      }
    ],
    "properties": {
      "axis": {
        "enum": [
          "X",
          "Y",
          "Z"
        ],
        "type": "string"
      },
      "body": {
        "type": "string"
      },
      "curve": {
        "type": "string"
      },
      "edge": {
        "$ref": "#/$defs/Point3"
      },
      "point": {
        "type": "string"
      },
      "sketch": {
        "$ref": "#/$defs/SketchKey"
      },
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "type": "object"
  },
  {
    "properties": {
      "midpoint": {
        "type": "string"
      }
    },
    "required": [
      "midpoint"
    ],
    "type": "object"
  },
  {
    "properties": {
      "midpoint": {
        "anyOf": [
          {
            "required": [
              "edge"
            ]
          },
          {
            "required": [
              "sketch",
              "curve"
            ]
          }
        ],
        "properties": {
          "body": {
            "type": "string"
          },
          "curve": {
            "type": "string"
          },
          "edge": {
            "$ref": "#/$defs/Point3"
          },
          "sketch": {
            "$ref": "#/$defs/SketchKey"
          }
        },
        "type": "object"
      }
    },
    "required": [
      "midpoint"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
