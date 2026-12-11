{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.tab_slot — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-solid.tab_slot.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.tab_slot.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/PlateParam/anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/next_plate_key ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/PlateParam/anyOf `

**0.57.0**

```json
[
  {
    "description": "The body's name.",
    "type": "string"
  },
  {
    "description": "The body, and a point near the contact plane to use.",
    "properties": {
      "body": {
        "type": "string"
      },
      "near": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ]
      }
    },
    "required": [
      "body"
    ],
    "type": "object"
  }
]
```

**0.61.0**

```json
[
  {
    "description": "The body's name.",
    "type": "string"
  },
  {
    "description": "The body, and a point near the contact plane to use.",
    "properties": {
      "body": {
        "type": "string"
      },
      "key": {
        "default": null,
        "description": "The plate's key, a whole number from 1 that names its tabs or slots and is kept on an\nedit. Default: the next free key.",
        "format": "uint32",
        "minimum": 1,
        "type": [
          "integer",
          "null"
        ]
      },
      "near": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ]
      }
    },
    "required": [
      "body"
    ],
    "type": "object"
  }
]
```

#### Value pair 2: ` /properties/next_plate_key `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "The lowest key a new plate may get. The feature stores it, and Edit Feature sends it back,\nso an edit never hands out a removed plate's key again. Default: 1.",
  "format": "uint32",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component/description ` | `` "The component an extrude made with `operation: new_component`. Left out otherwise." `` | `` "The component a feature made with `operation: new_component`. Left out otherwise." `` |
| ` /properties/note/description ` | ` "An informational message when a hole's start moved to the first face." ` | ` "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302)." ` |

Native metadata comparison only; runtime compatibility is not verified.
