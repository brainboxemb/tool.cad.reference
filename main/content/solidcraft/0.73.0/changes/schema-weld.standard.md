{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.standard — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.standard.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.standard.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set, clear or read the design's weld symbol standard (#24180 W42).",
    "properties": {
      "clear": {
        "default": null,
        "description": "True: remove the design's standard. Without standard or clear it is only read.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "standard": {
        "default": null,
        "description": "iso2553_2019_a, iso2553_2019_b or aws_a2_4_2020: the standard to set.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "WeldDesignStandardParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The design's weld symbol standard after the command.",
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
      "standard": {
        "description": "The standard, or null when the design has none.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "standard"
    ],
    "title": "WeldDesignStandard",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
