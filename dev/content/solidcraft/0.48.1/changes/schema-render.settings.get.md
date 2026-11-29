{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "render.settings.get — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-render.settings.get.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/render.settings.get.md)

[Current command](../commands/render.settings.get.md)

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
    "description": "Without `name`: every saved setup, by name, and the defaults a new setup starts from.",
    "properties": {
      "defaults": {
        "additionalProperties": true,
        "type": "object"
      },
      "setups": {
        "additionalProperties": {
          "additionalProperties": true,
          "type": "object"
        },
        "type": "object"
      }
    },
    "required": [
      "setups",
      "defaults"
    ],
    "type": "object"
  },
  {
    "description": "With `name`: that setup.",
    "properties": {
      "name": {
        "type": "string"
      },
      "setup": {
        "additionalProperties": true,
        "type": "object"
      }
    },
    "required": [
      "name",
      "setup"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "Without `name`: every saved setup, by name, and the defaults a new setup starts from.",
    "properties": {
      "defaults": {
        "additionalProperties": true,
        "type": "object"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "setups": {
        "additionalProperties": {
          "additionalProperties": true,
          "type": "object"
        },
        "type": "object"
      }
    },
    "required": [
      "setups",
      "defaults"
    ],
    "type": "object"
  },
  {
    "description": "With `name`: that setup.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "setup": {
        "additionalProperties": true,
        "type": "object"
      }
    },
    "required": [
      "name",
      "setup"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
