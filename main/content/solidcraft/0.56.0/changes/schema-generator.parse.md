{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "generator.parse — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-generator.parse.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/generator.parse.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Read an ordering code with a generator and say what it means, without changing the design. A\ncode the generator refuses is an answer (`ok` false), not an error.",
    "properties": {
      "code": {
        "description": "The ordering code, at most 128 characters. Case and separators are ignored.",
        "type": "string"
      },
      "generator": {
        "description": "The generator: an installed package's id, or the path of its folder (or its\n`generator.toml`).",
        "type": "string"
      },
      "options": {
        "additionalProperties": true,
        "description": "Choices the code does not carry (the caps a rail is ordered with, say), as an object. They\nreach the generator's script as `fields.options`.",
        "type": [
          "object",
          "null"
        ]
      }
    },
    "required": [
      "generator",
      "code"
    ],
    "title": "GeneratorParseParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "GeneratorProvenance": {
        "description": "Where a configuration row's numbers come from.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "note": {
            "type": "string"
          },
          "page": {
            "type": [
              "string",
              "null"
            ]
          },
          "row": {
            "description": "The configuration row.",
            "type": "string"
          },
          "source": {
            "description": "The source document or catalogue.",
            "type": "string"
          },
          "status": {
            "description": "`verified`, `needs_review` or `not_modelled`.",
            "type": "string"
          }
        },
        "required": [
          "row",
          "source",
          "status"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `generator.parse` returns.",
    "properties": {
      "code": {
        "description": "The code in the template's own spelling (as typed when refused).",
        "type": "string"
      },
      "configuration": {
        "description": "The configuration row to select.",
        "type": [
          "string",
          "null"
        ]
      },
      "description": {
        "description": "The part's description.",
        "type": [
          "string",
          "null"
        ]
      },
      "fields": {
        "additionalProperties": true,
        "description": "What the code says, field by field.",
        "type": [
          "object",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "generator": {
        "description": "The generator's id.",
        "type": "string"
      },
      "message": {
        "description": "When refused: the generator's own words.",
        "type": [
          "string",
          "null"
        ]
      },
      "ok": {
        "description": "Whether the code was accepted.",
        "type": "boolean"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "parameters": {
        "additionalProperties": {
          "type": "string"
        },
        "description": "The values for the design's parameters, as expressions.",
        "type": "object"
      },
      "provenance": {
        "anyOf": [
          {
            "$ref": "#/$defs/GeneratorProvenance"
          },
          {
            "type": "null"
          }
        ]
      },
      "reason": {
        "description": "When refused: `invalid`, `not_modelled`, `limit` or `error`.",
        "type": [
          "string",
          "null"
        ]
      },
      "template": {
        "description": "The template that read it, as written.",
        "type": [
          "string",
          "null"
        ]
      },
      "warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "ok",
      "generator",
      "code"
    ],
    "title": "GeneratorParseResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
