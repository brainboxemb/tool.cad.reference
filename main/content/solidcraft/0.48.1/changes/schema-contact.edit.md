{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "contact.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-contact.edit.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/contact.edit.md)

[Current command](../commands/contact.edit.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "The set was deleted.",
    "properties": {
      "deleted": {
        "description": "Always true.",
        "type": "boolean"
      }
    },
    "required": [
      "deleted"
    ],
    "type": "object"
  },
  {
    "description": "The set was changed.",
    "properties": {
      "set": {
        "description": "The set's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "set"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "The set was deleted.",
    "properties": {
      "deleted": {
        "description": "Always true.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "deleted"
    ],
    "type": "object"
  },
  {
    "description": "The set was changed.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "set": {
        "description": "The set's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "set"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
