{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.rebuild_all — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-config.rebuild_all.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/config.rebuild_all.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Rebuild every configuration row on a copy of the design, one after another, and remember on\neach row the features and sketches that fail in it (the table's `failures`). The design and\nits history are unchanged.",
    "title": "ConfigRebuildAllParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ConfigTableRow": {
        "description": "One row of the table.",
        "properties": {
          "failures": {
            "description": "Features and sketches that failed: nothing built.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "Its fixed id: a rename keeps it.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "name": {
            "type": "string"
          },
          "sketches": {
            "description": "Sketches that couldn't be solved and kept their last shape, or have a warning.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "values": {
            "additionalProperties": {
              "type": "string"
            },
            "description": "Its cell for each column, by column key.",
            "type": "object"
          },
          "warnings": {
            "description": "Features that built with a warning, such as a fillet reduced to fit.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "id",
          "name",
          "values"
        ],
        "type": "object"
      },
      "ConfigTarget": {
        "description": "One column of the table.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "key": {
            "type": "string"
          },
          "label": {
            "description": "What to show for it, such as `Component: Bracket`.",
            "type": "string"
          },
          "target": {
            "description": "What it drives, as the design file saves it."
          }
        },
        "required": [
          "key",
          "label",
          "target"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `config.rebuild_all` returns: the table with each row's `failures`, `warnings` and\n`sketches`, and how many rows have failures and how many other problems only.",
    "properties": {
      "active": {
        "description": "The active row's name, or `null`.",
        "type": [
          "string",
          "null"
        ]
      },
      "columns": {
        "description": "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, `suppress_occurrence:<id>`, or a\nmaterial or appearance column's.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "failed": {
        "description": "How many rows fail to rebuild.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "matches": {
        "description": "Whether the design still has the active row's values.",
        "type": "boolean"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "rows": {
        "description": "The rows, in order.",
        "items": {
          "$ref": "#/$defs/ConfigTableRow"
        },
        "type": "array"
      },
      "rules": {
        "description": "The rules, in the order they run: `{id, name, enabled, condition, effect}` each.",
        "items": true,
        "type": "array"
      },
      "style_error": {
        "description": "Why the style columns' state couldn't be worked out.",
        "type": [
          "string",
          "null"
        ]
      },
      "style_status": {
        "description": "Each style column's state, when it could be worked out.",
        "items": true,
        "type": [
          "array",
          "null"
        ]
      },
      "targets": {
        "description": "Each column: its key, a label to show, and what it drives.",
        "items": {
          "$ref": "#/$defs/ConfigTarget"
        },
        "type": "array"
      },
      "warned": {
        "description": "How many rows build, but with feature warnings or unsolved sketches.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "columns",
      "targets",
      "rows",
      "rules",
      "active",
      "matches",
      "style_status",
      "style_error",
      "failed",
      "warned"
    ],
    "title": "ConfigRebuildAll",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
