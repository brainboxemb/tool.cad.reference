{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "frame.trim — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-frame.trim.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/frame.trim.md)

[Current command](../commands/frame.trim.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Target/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/Target/description ` | ` "A member, its profile side, or a plane/planar face." ` | ` "A member, its profile side, a plane/planar face, a point, a straight line, a face or a body." ` |
| ` /description ` | ` "Trim or extend frame members to member sides, planes or planar faces." ` | ` "Trim or extend frame members to member sides, planes, planar faces, points, straight lines, faces or bodies." ` |
| ` /properties/to/description ` | ` "One or more member sides, {plane} picks or persisted {plane_ref} attachments." ` | ` "One or more member sides, {plane} picks, persisted {plane_ref} attachments, {point}, {line} or {surface} references, or {body} names." ` |

#### Value pair 1: ` /$defs/Target/anyOf `

**0.52.0**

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
    "$ref": "#/$defs/Member"
  }
]
```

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

Native metadata comparison only; runtime compatibility is not verified.
