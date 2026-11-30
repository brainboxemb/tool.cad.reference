{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "appearance.pick_up — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-appearance.pick_up.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/appearance.pick_up.md)

[Current command](../commands/appearance.pick_up.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/ChainTarget/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/ChainTarget/anyOf `

**0.50.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "body": {
        "maxLength": 4096,
        "minLength": 1,
        "type": "string"
      }
    },
    "required": [
      "body"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "body": {
        "maxLength": 4096,
        "minLength": 1,
        "type": "string"
      },
      "face": {
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "body",
      "face"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "component": {
        "anyOf": [
          {
            "maxLength": 4096,
            "minLength": 1,
            "type": "string"
          },
          {
            "minimum": 0,
            "type": "integer"
          }
        ]
      }
    },
    "required": [
      "component"
    ],
    "type": "object"
  }
]
```

**0.52.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "body": {
        "maxLength": 4096,
        "minLength": 1,
        "type": "string"
      }
    },
    "required": [
      "body"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "body": {
        "maxLength": 4096,
        "minLength": 1,
        "type": "string"
      },
      "face": {
        "anyOf": [
          {
            "minimum": 0,
            "type": "integer"
          },
          {
            "maxLength": 512,
            "minLength": 1,
            "type": "string"
          }
        ]
      }
    },
    "required": [
      "body",
      "face"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "component": {
        "anyOf": [
          {
            "maxLength": 4096,
            "minLength": 1,
            "type": "string"
          },
          {
            "minimum": 0,
            "type": "integer"
          }
        ]
      }
    },
    "required": [
      "component"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
