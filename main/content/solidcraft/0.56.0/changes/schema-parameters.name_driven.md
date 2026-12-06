{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "parameters.name_driven — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-parameters.name_driven.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/parameters.name_driven.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Give a driven dimension that has no name one, so it is listed as a parameter (#25214). Works\noutside sketch editing. One undo step.",
    "properties": {
      "constraint": {
        "description": "The driven dimension's constraint id.",
        "minLength": 1,
        "type": "string"
      },
      "name": {
        "description": "The name to give it, as for a new parameter. Spaces at either end are dropped.",
        "minLength": 1,
        "type": "string"
      },
      "sketch": {
        "description": "The sketch feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "sketch",
      "constraint",
      "name"
    ],
    "title": "ParamNameDrivenParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `parameters.name_driven` returns.",
    "properties": {
      "constraint": {
        "description": "The driven dimension's constraint id.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "The name it now has.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sketch": {
        "description": "The sketch feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "sketch",
      "constraint",
      "name"
    ],
    "title": "ParamDrivenNamed",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
