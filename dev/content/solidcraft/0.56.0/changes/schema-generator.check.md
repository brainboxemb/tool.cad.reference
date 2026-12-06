{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "generator.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-generator.check.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/generator.check.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Run the checks a package declares (its `[[example]]` codes): each must read, print back, insert\nin a scratch design and measure as declared; refusals must refuse. The open design is not\nchanged.",
    "properties": {
      "generator": {
        "description": "The generator: an installed package's id, or the path of its folder.",
        "type": "string"
      }
    },
    "required": [
      "generator"
    ],
    "title": "GeneratorCheckParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "GeneratorCheckRow": {
        "description": "One checked code.",
        "properties": {
          "code": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "ok": {
            "type": "boolean"
          },
          "problems": {
            "description": "What was wrong; empty when `ok`.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "code",
          "ok",
          "problems"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `generator.check` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "generator": {
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "passed": {
        "type": "boolean"
      },
      "results": {
        "items": {
          "$ref": "#/$defs/GeneratorCheckRow"
        },
        "type": "array"
      }
    },
    "required": [
      "generator",
      "passed",
      "results"
    ],
    "title": "GeneratorCheckResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
