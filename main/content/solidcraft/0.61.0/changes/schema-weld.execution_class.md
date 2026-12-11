{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "weld.execution_class — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-weld.execution_class.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.execution_class.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set, clear or read the design's execution class to EN 1090-2 (#24180 W43).",
    "properties": {
      "class": {
        "default": null,
        "description": "EXC1, EXC2, EXC3 or EXC4: the class to set.",
        "type": [
          "string",
          "null"
        ]
      },
      "clear": {
        "default": null,
        "description": "True: remove the class. Without class or clear the class is only read.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "WeldExecutionClassParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The design's execution class after the command.",
    "properties": {
      "execution_class": {
        "description": "EXC1 to EXC4, or null when the design has none.",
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
      }
    },
    "required": [
      "execution_class"
    ],
    "title": "WeldExecutionClass",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
