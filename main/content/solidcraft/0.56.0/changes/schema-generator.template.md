{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "generator.template — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-generator.template.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/generator.template.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Try a field template alone: read a code into fields, or print fields as a code. Every field\nneeds its own spec, as `{length: int 40..2000}`.",
    "properties": {
      "code": {
        "description": "A code to read. Give this or `parameters`.",
        "type": [
          "string",
          "null"
        ]
      },
      "parameters": {
        "additionalProperties": true,
        "description": "Field values to print. Give this or `code`.",
        "type": [
          "object",
          "null"
        ]
      },
      "template": {
        "description": "The template, at most 256 characters.",
        "type": "string"
      }
    },
    "required": [
      "template"
    ],
    "title": "GeneratorTemplateParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `generator.template` returns: the fields of a code, or a code for fields.",
    "properties": {
      "code": {
        "type": [
          "string",
          "null"
        ]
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
      "parameters": {
        "additionalProperties": true,
        "type": [
          "object",
          "null"
        ]
      },
      "prefixes": {
        "description": "What every code of the template starts with.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "prefixes"
    ],
    "title": "GeneratorTemplateResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
