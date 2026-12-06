{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "generator.code — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-generator.code.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/generator.code.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Print parameters as an ordering code.",
    "properties": {
      "generator": {
        "description": "The generator: an installed package's id, or the path of its folder.",
        "type": "string"
      },
      "parameters": {
        "additionalProperties": true,
        "description": "The field values, by name (the `fields` a parse gives): text, numbers or true/false.",
        "type": "object"
      },
      "template": {
        "description": "Print with this template (its pattern as written); default: the first that can say them.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "generator",
      "parameters"
    ],
    "title": "GeneratorCodeParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `generator.code` returns.",
    "properties": {
      "code": {
        "type": "string"
      },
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
      "template": {
        "description": "The template that printed it, as written.",
        "type": "string"
      }
    },
    "required": [
      "code",
      "template"
    ],
    "title": "GeneratorCodeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
