{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "component.split_all — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-component.split_all.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/component.split_all.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Every component at the top of the design that isn't linked yet to a part file of its own.",
    "properties": {
      "folder": {
        "default": null,
        "description": "Where the part files go (default: the design's folder).",
        "type": [
          "string",
          "null"
        ]
      },
      "overwrite": {
        "default": null,
        "description": "Replace part files that are already there (default false: refused, nothing written).",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "SplitAllParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "KeptComponent": {
        "description": "A component that stays in the design, and why.",
        "properties": {
          "component": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "why": {
            "type": "string"
          }
        },
        "required": [
          "component",
          "name",
          "why"
        ],
        "type": "object"
      },
      "SplitPart": {
        "description": "A component saved as a part file.",
        "properties": {
          "component": {
            "description": "The component, by id: linked to its part file now.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "path": {
            "description": "The part file written.",
            "type": "string"
          }
        },
        "required": [
          "component",
          "name",
          "path"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `component.split_all` returns.",
    "properties": {
      "assembly": {
        "description": "The `.scasm` file to save this design as (`file.save_as`).",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kept": {
        "items": {
          "$ref": "#/$defs/KeptComponent"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "parts": {
        "items": {
          "$ref": "#/$defs/SplitPart"
        },
        "type": "array"
      },
      "warnings": {
        "description": "Joints to check, each after its component's name.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "parts",
      "kept",
      "assembly",
      "warnings"
    ],
    "title": "SplitAllResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
