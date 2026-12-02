{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "occurrence.enable — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-occurrence.enable.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/occurrence.enable.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FoldPath": {
        "description": "A placement, by the occurrence ids from the design down.",
        "items": {
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 64,
        "minItems": 1,
        "type": "array"
      },
      "PlacementPaths": {
        "description": "Placements, each by the occurrence ids from the design down; each with its descendants.",
        "items": {
          "$ref": "#/$defs/FoldPath"
        },
        "maxItems": 10000,
        "minItems": 1,
        "type": "array"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`occurrence.enable`: turn placements on or off. A disabled placement, with everything inside\nit, is drawn see-through; a click on its faces goes through to an enabled part behind it,\nwhile its edges and vertices stay pickable. It still counts in mass, the bill of materials\nand joints. Saved with the design and undone like any other change.",
    "properties": {
      "enabled": {
        "description": "`true` turns them on, `false` off.",
        "type": "boolean"
      },
      "paths": {
        "$ref": "#/$defs/PlacementPaths",
        "description": "The placements, each by its occurrence ids from the design down."
      }
    },
    "required": [
      "paths",
      "enabled"
    ],
    "title": "OccurrenceEnableParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `occurrence.enable` returns.",
    "properties": {
      "changed": {
        "description": "How many of the placements changed (those already as asked are not counted).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "disabled_occurrences": {
        "description": "Every placement turned off now, by occurrence path.",
        "items": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "type": "array"
      },
      "enabled": {
        "description": "What was asked for.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "enabled",
      "changed",
      "disabled_occurrences"
    ],
    "title": "OccurrenceEnableResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
