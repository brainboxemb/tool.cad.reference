{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "view.render_select — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-view.render_select.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/view.render_select.md)

[Current command](../commands/view.render_select.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /oneOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /oneOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "id": {
        "type": "null"
      },
      "kind": {
        "enum": [
          "nothing",
          "environment",
          "lighting",
          "output",
          "wear",
          "sampling",
          "effects",
          "check"
        ],
        "type": "string"
      }
    },
    "required": [
      "kind"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "id": {
        "description": "A nonblank identity, at most 1024 UTF-8 bytes.",
        "maxLength": 1024,
        "minLength": 1,
        "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
        "type": "string"
      },
      "kind": {
        "enum": [
          "light",
          "shot"
        ],
        "type": "string"
      }
    },
    "required": [
      "kind",
      "id"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "type": "null"
      },
      "kind": {
        "enum": [
          "nothing",
          "environment",
          "lighting",
          "output",
          "wear",
          "sampling",
          "effects",
          "check"
        ],
        "type": "string"
      }
    },
    "required": [
      "kind"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "description": "A nonblank identity, at most 1024 UTF-8 bytes.",
        "maxLength": 1024,
        "minLength": 1,
        "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
        "type": "string"
      },
      "kind": {
        "enum": [
          "light",
          "shot"
        ],
        "type": "string"
      }
    },
    "required": [
      "kind",
      "id"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
