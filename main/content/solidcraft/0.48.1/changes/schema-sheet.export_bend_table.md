{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sheet.export_bend_table — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sheet.export_bend_table.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sheet.export_bend_table.md)

[Current command](../commands/sheet.export_bend_table.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "The table went to `path`.",
    "properties": {
      "bends": {
        "description": "How many rows the table has: one per bend, or per stretch of a bend that cut-outs split.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "format": {
        "$ref": "#/$defs/BendTableFormat"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "type": "string"
      }
    },
    "required": [
      "path",
      "format",
      "bends"
    ],
    "type": "object"
  },
  {
    "description": "No `path`: the table's text.",
    "properties": {
      "bends": {
        "description": "How many rows the table has: one per bend, or per stretch of a bend that cut-outs split.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "format": {
        "$ref": "#/$defs/BendTableFormat"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "text": {
        "type": "string"
      }
    },
    "required": [
      "format",
      "text",
      "bends"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "The table went to `path`.",
    "properties": {
      "bends": {
        "description": "How many rows the table has: one per bend, or per stretch of a bend that cut-outs split.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "format": {
        "$ref": "#/$defs/BendTableFormat"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "type": "string"
      }
    },
    "required": [
      "path",
      "format",
      "bends"
    ],
    "type": "object"
  },
  {
    "description": "No `path`: the table's text.",
    "properties": {
      "bends": {
        "description": "How many rows the table has: one per bend, or per stretch of a bend that cut-outs split.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "format": {
        "$ref": "#/$defs/BendTableFormat"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "text": {
        "type": "string"
      }
    },
    "required": [
      "format",
      "text",
      "bends"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
