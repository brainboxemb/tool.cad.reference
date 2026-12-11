{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "construct.plane.at_angle — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-construct.plane.at_angle.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.at_angle.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/PlaneAxis/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/PlaneAxis/anyOf `

**0.57.0**

```json
[
  {
    "$ref": "#/$defs/AxisLine"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "edge"
          ]
        },
        {
          "required": [
            "face"
          ]
        }
      ]
    },
    "properties": {
      "curve": {
        "type": "string"
      },
      "sketch": {
        "$ref": "#/$defs/SketchRef"
      }
    },
    "required": [
      "sketch",
      "curve"
    ],
    "type": "object"
  },
  {
    "properties": {
      "type": {
        "enum": [
          "sketch_curve"
        ]
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  }
]
```

**0.61.0**

```json
[
  {
    "$ref": "#/$defs/AxisLine"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "edge"
          ]
        },
        {
          "required": [
            "face"
          ]
        },
        {
          "properties": {
            "vertex": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "vertex"
          ]
        },
        {
          "properties": {
            "point": {
              "type": "string"
            }
          },
          "required": [
            "point"
          ]
        }
      ]
    },
    "properties": {
      "curve": {
        "type": "string"
      },
      "sketch": {
        "$ref": "#/$defs/SketchRef"
      }
    },
    "required": [
      "sketch",
      "curve"
    ],
    "type": "object"
  },
  {
    "properties": {
      "type": {
        "enum": [
          "sketch_curve"
        ]
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  }
]
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component/description ` | `` "The component an extrude made with `operation: new_component`. Left out otherwise." `` | `` "The component a feature made with `operation: new_component`. Left out otherwise." `` |
| ` /properties/note/description ` | ` "An informational message when a hole's start moved to the first face." ` | ` "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302)." ` |

Native metadata comparison only; runtime compatibility is not verified.
