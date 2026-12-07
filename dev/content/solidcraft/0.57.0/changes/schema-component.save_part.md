{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "component.save_part — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-component.save_part.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/component.save_part.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ComponentRef": {
        "description": "A component's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Move a component's history to a part file (`.scprt`) and link the component to it, as\n`component.extract` does. One undo step; the file written stays.",
    "properties": {
      "component": {
        "$ref": "#/$defs/ComponentRef",
        "description": "The component, by id or name."
      },
      "path": {
        "default": null,
        "description": "The part file to write (default: the component's name with `.scprt`, in the design's folder).",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "component"
    ],
    "title": "SavePartParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CopyInfo": {
        "description": "A component, by id and name.",
        "properties": {
          "component": {
            "description": "The component, by id.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "component",
          "name"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `component.extract` returns.",
    "properties": {
      "bodies": {
        "description": "The component's bodies, by name.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "component": {
        "description": "The component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "copies": {
        "description": "Components that build the same bodies (see `component.replace_with_link`).",
        "items": {
          "$ref": "#/$defs/CopyInfo"
        },
        "type": "array"
      },
      "feature": {
        "description": "The Import feature that now holds its bodies, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "file": {
        "description": "The file written.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "notices": {
        "description": "What stays behind in this design.",
        "items": {
          "type": "string"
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
      "path": {
        "description": "The file as the link stores it.",
        "type": "string"
      },
      "warnings": {
        "description": "Joints to check.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "component",
      "feature",
      "path",
      "file",
      "bodies",
      "notices",
      "warnings",
      "copies"
    ],
    "title": "ExtractResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
