{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "config.update_from_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-config.update_from_design.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/config.update_from_design.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "RowRef": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "minimum": 0,
            "type": "integer"
          }
        ],
        "description": "A configuration row: its name, or its id as `config.table` lists it."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Take the design's current values into a configuration row: each of its cells becomes what the\ndesign has now for that column. Only the table's columns are taken; changes to features and\nparameters the table has no column for are listed, not added. One undo step.",
    "properties": {
      "row": {
        "anyOf": [
          {
            "$ref": "#/$defs/RowRef"
          },
          {
            "type": "null"
          }
        ],
        "description": "The row, by name or id; the active row when left out."
      }
    },
    "title": "ConfigUpdateParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ConfigTableRow": {
        "description": "One row of the table.",
        "properties": {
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
          "values": {
            "additionalProperties": {
              "type": "string"
            },
            "description": "Its cell for each column, by column key.",
            "type": "object"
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
    "description": "What `config.update_from_design` returns: the table after the update, and what it took.",
    "properties": {
      "active": {
        "description": "The active row's name, or `null`.",
        "type": [
          "string",
          "null"
        ]
      },
      "columns": {
        "description": "Each column's key: `param:<name>`, `suppress:<feature>`, or a material or appearance\ncolumn's.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "driven_by_rule": {
        "description": "Columns a configuration rule drives: the design's value comes from the rule, so the cell\nkeeps what it had.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "matches": {
        "description": "Whether the design still has the active row's values.",
        "type": "boolean"
      },
      "not_captured": {
        "description": "Changes the table has no column for, since a row was last activated or updated in this\nsession (or else since the design was opened or saved), as the column key that would hold each (`suppress:<feature>`,\n`param:<name>`). Every configuration shares them.",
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
      "row": {
        "description": "The row that was updated, by name.",
        "type": "string"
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
      "updated": {
        "description": "The columns whose cell changed, by column key.",
        "items": {
          "type": "string"
        },
        "type": "array"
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
      "row",
      "updated",
      "driven_by_rule",
      "not_captured"
    ],
    "title": "ConfigUpdate",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
