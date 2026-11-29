{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.template.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.template.list.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.template.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the templates a new drawing can start from.",
    "title": "TemplateListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "TemplateEntry": {
        "description": "One template a drawing can start from.",
        "properties": {
          "assembly": {
            "description": "Whether it is an assembly's: the general tolerances it carries are an assembly's.",
            "type": "boolean"
          },
          "default": {
            "description": "Whether `drawing.create` starts from it for this design when no template is named.",
            "type": "boolean"
          },
          "name": {
            "description": "Its name, as `drawing.create`'s `template` takes it.",
            "type": "string"
          },
          "title": {
            "description": "What the app calls it.",
            "type": "string"
          }
        },
        "required": [
          "name",
          "title",
          "assembly",
          "default"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.template.list` returns: the built-in templates, ISO A4 to A0 for a part and for\nan assembly.",
    "properties": {
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "templates": {
        "items": {
          "$ref": "#/$defs/TemplateEntry"
        },
        "type": "array"
      }
    },
    "required": [
      "templates"
    ],
    "title": "TemplateListResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
