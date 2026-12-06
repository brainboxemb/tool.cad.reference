{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "generator.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-generator.list.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/generator.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the generator packages installed for this user.",
    "title": "GeneratorListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "GeneratorSummary": {
        "description": "One installed generator.",
        "properties": {
          "author": {
            "type": "string"
          },
          "description": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "type": "string"
          },
          "license": {
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "path": {
            "description": "The package folder.",
            "type": "string"
          },
          "prefixes": {
            "description": "What every code starts with, for an index.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "templates": {
            "description": "Its ordering-code templates, as written.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "id",
          "name",
          "description",
          "license",
          "author",
          "path",
          "templates",
          "prefixes"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `generator.list` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "generators": {
        "items": {
          "$ref": "#/$defs/GeneratorSummary"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "skipped": {
        "description": "Folders that are not valid packages, with why.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "generators",
      "skipped"
    ],
    "title": "GeneratorListResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
