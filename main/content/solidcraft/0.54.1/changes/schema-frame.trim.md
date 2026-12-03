{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "frame.trim — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-frame.trim.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/frame.trim.md)

[Current command](../commands/frame.trim.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/Target/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/Target/anyOf `

**0.53.0**

```json
[
  {
    "properties": {
      "member": {
        "$ref": "#/$defs/Member"
      },
      "side": {
        "anyOf": [
          {
            "$ref": "#/$defs/Side"
          },
          {
            "type": "null"
          }
        ]
      }
    },
    "required": [
      "member"
    ],
    "type": "object"
  },
  {
    "properties": {
      "plane": true
    },
    "required": [
      "plane"
    ],
    "type": "object"
  },
  {
    "properties": {
      "plane_ref": true
    },
    "required": [
      "plane_ref"
    ],
    "type": "object"
  },
  {
    "description": "A point reference: the end is cut square to the member through it.",
    "properties": {
      "point": true
    },
    "required": [
      "point"
    ],
    "type": "object"
  },
  {
    "description": "A straight line reference: the end is cut in the plane through it nearest square to the member.",
    "properties": {
      "line": true
    },
    "required": [
      "line"
    ],
    "type": "object"
  },
  {
    "description": "A face reference: the end is run on past it and cut by its surface, extended.",
    "properties": {
      "surface": true
    },
    "required": [
      "surface"
    ],
    "type": "object"
  },
  {
    "description": "A body's name (not a member's): the end is run on past it and coped to it.",
    "properties": {
      "body": {
        "type": "string"
      }
    },
    "required": [
      "body"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/Member"
  }
]
```

**0.54.1**

```json
[
  {
    "properties": {
      "member": {
        "$ref": "#/$defs/Member"
      },
      "side": {
        "anyOf": [
          {
            "$ref": "#/$defs/Side"
          },
          {
            "type": "null"
          }
        ]
      }
    },
    "required": [
      "member"
    ],
    "type": "object"
  },
  {
    "properties": {
      "plane": true
    },
    "required": [
      "plane"
    ],
    "type": "object"
  },
  {
    "properties": {
      "plane_ref": true
    },
    "required": [
      "plane_ref"
    ],
    "type": "object"
  },
  {
    "description": "A point reference: the end is cut square to the member through it.",
    "properties": {
      "point": true
    },
    "required": [
      "point"
    ],
    "type": "object"
  },
  {
    "description": "A straight line reference: the end is cut in the plane through it nearest square to the member.",
    "properties": {
      "line": true
    },
    "required": [
      "line"
    ],
    "type": "object"
  },
  {
    "description": "A face reference: the end is run on past it and cut by its surface, extended.",
    "properties": {
      "surface": true
    },
    "required": [
      "surface"
    ],
    "type": "object"
  },
  {
    "description": "A body's name (a member's too): the end is run on past it and coped to its real shape.",
    "properties": {
      "body": {
        "type": "string"
      }
    },
    "required": [
      "body"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/Member"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
