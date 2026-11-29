{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "inspect.section.show — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-inspect.section.show.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.section.show.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show a saved section in place of the one on show (`inspect.section.show`).",
    "properties": {
      "section": {
        "description": "The saved section, by name.",
        "type": "string"
      }
    },
    "required": [
      "section"
    ],
    "title": "SectionNamedParams",
    "type": "object"
  },
  "output": {
    "$defs": {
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
    "description": "What `inspect.section.show` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "hatch": {
        "description": "Whether the cut faces are hatched.",
        "type": "boolean"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "planes": {
        "description": "Every plane of the section by id, hidden ones included.",
        "items": {
          "$ref": "#/$defs/SectionPlaneState"
        },
        "type": "array"
      },
      "section": {
        "description": "The saved section now on show.",
        "type": "string"
      }
    },
    "required": [
      "section",
      "planes",
      "hatch"
    ],
    "title": "SectionShown",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
