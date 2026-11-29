{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "parameters.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-parameters.add.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/parameters.add.md)

[Current command](../commands/parameters.add.md)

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
    "description": "A text parameter.",
    "properties": {
      "text": {
        "description": "Its text.",
        "type": "string"
      },
      "unit": {
        "description": "Always `text`.",
        "type": "string"
      },
      "value": {
        "description": "Always `null`: a text has no number.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "unit",
      "text",
      "value"
    ],
    "type": "object"
  },
  {
    "description": "A number.",
    "properties": {
      "display_value": {
        "description": "Its value in its own unit; `null` if it can't be worked out.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "unit": {
        "description": "Its unit; `\"\"` for none.",
        "type": [
          "string",
          "null"
        ]
      },
      "value": {
        "description": "Its value in mm for a length and degrees for an angle, as in every reply; `null` if\nit can't be worked out.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "unit",
      "value",
      "display_value"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "A text parameter.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "text": {
        "description": "Its text.",
        "type": "string"
      },
      "unit": {
        "description": "Always `text`.",
        "type": "string"
      },
      "value": {
        "description": "Always `null`: a text has no number.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "unit",
      "text",
      "value"
    ],
    "type": "object"
  },
  {
    "description": "A number.",
    "properties": {
      "display_value": {
        "description": "Its value in its own unit; `null` if it can't be worked out.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "unit": {
        "description": "Its unit; `\"\"` for none.",
        "type": [
          "string",
          "null"
        ]
      },
      "value": {
        "description": "Its value in mm for a length and degrees for an angle, as in every reply; `null` if\nit can't be worked out.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "unit",
      "value",
      "display_value"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
