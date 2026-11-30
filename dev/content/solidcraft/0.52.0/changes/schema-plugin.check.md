{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "plugin.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-plugin.check.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/plugin.check.md)

[Current command](../commands/plugin.check.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/Entry/properties/model_group ` | **Not present** | ` {"description": "Whether this entry appears in the Model tab's default Plugins group. None follows slot placement.", "type": ["boolean", "null"]} ` |
| ` /$defs/Entry/properties/output ` | **Not present** | ` {"$ref": "#/$defs/ExportOutput", "description": "Export slots returning multiple files return a zip archive of relative paths."} ` |
| ` /$defs/Entry/required ` | ` ["name", "kind", "extensions", "effect", "input_schema", "dialog_hook", "slots", "job"] ` | ` ["name", "kind", "extensions", "output", "effect", "input_schema", "dialog_hook", "slots", "job"] ` |
| ` /$defs/ExportOutput ` | **Not present** | `` {"description": "What an export slot returns through `export-file`: one file, or a zip of relative paths.", "enum": ["file", "files"], "type": "string"} `` |
| ` /$defs/UiSlot/oneOf ` | See value pair 5 | See value pair 5 |

#### Value pair 5: ` /$defs/UiSlot/oneOf `

**0.50.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "menu",
        "type": "string"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "kind",
      "name"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "ribbon",
        "type": "string"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "kind",
      "name"
    ],
    "type": "object"
  }
]
```

**0.52.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "menu",
        "type": "string"
      },
      "label": {
        "type": [
          "string",
          "null"
        ]
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "kind",
      "name"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "ribbon",
        "type": "string"
      },
      "label": {
        "type": [
          "string",
          "null"
        ]
      },
      "model_group": {
        "type": [
          "boolean",
          "null"
        ]
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "kind",
      "name"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
