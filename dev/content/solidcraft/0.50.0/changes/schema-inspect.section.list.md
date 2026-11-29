{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "inspect.section.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-inspect.section.list.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.section.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`inspect.section.list` takes no parameters.",
    "title": "SectionListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SectionEntry": {
        "description": "One saved section, as `inspect.section.list` gives it.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "hatch": {
            "type": "boolean"
          },
          "name": {
            "type": "string"
          },
          "planes": {
            "items": {
              "$ref": "#/$defs/SectionPlaneState"
            },
            "type": "array"
          }
        },
        "required": [
          "name",
          "planes",
          "hatch"
        ],
        "type": "object"
      },
      "SectionPlaneState": {
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "hidden": {
            "type": "boolean"
          },
          "id": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "normal": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "origin": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "id",
          "origin",
          "normal",
          "hidden"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `inspect.section.list` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sections": {
        "description": "The design's saved sections, in the order they were made.",
        "items": {
          "$ref": "#/$defs/SectionEntry"
        },
        "type": "array"
      },
      "shown": {
        "description": "The saved section the planes on show are exactly those of, if any.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "sections",
      "shown"
    ],
    "title": "SectionListResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
