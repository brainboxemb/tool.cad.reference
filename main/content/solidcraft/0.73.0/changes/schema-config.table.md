{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.table — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-config.table.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.table.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /description ` | ` "The configuration table: its columns, rows and rules, the active row, and whether the design\nstill matches it. Read-only." ` | ` "Read the configuration table, optionally leaving out its cell values and rules." ` |
| ` /properties ` | **Not present** | `` {"reply": {"anyOf": [{"$ref": "#/$defs/RowReplyKind"}, {"type": "null"}], "description": "`short` returns column keys, row ids and names, the row count and active row. Default: full."}} `` |
| ` /title ` | ` "ConfigTableParams" ` | ` "ConfigTableReadParams" ` |

#### Value pair 1: ` /$defs `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "RowReplyKind": {
    "description": "How configuration commands reply.",
    "oneOf": [
      {
        "const": "full",
        "description": "The command's complete result.",
        "type": "string"
      },
      {
        "const": "short",
        "description": "A compact summary of the result.",
        "type": "string"
      }
    ]
  }
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ConfigRowSummary ` | See value pair 1 | See value pair 1 |
| ` /$defs/ConfigTableReply ` | See value pair 2 | See value pair 2 |
| ` /$defs/ConfigTableRow/properties/failures ` | **Not present** | ` {"description": "Features and sketches that failed: nothing built.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/sketches ` | **Not present** | ` {"description": "Sketches that couldn't be solved and kept their last shape, or have a warning.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/warnings ` | **Not present** | ` {"description": "Features that built with a warning, such as a fillet reduced to fit.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableSummary ` | See value pair 6 | See value pair 6 |
| ` /anyOf ` | **Not present** | ` [{"$ref": "#/$defs/ConfigTableReply"}, {"$ref": "#/$defs/ConfigTableSummary"}] ` |
| ` /description ` | `` "What `config.table` and `config.rules` return." `` | `` "What `config.table` returns: the full table by default, or its row and column names." `` |
| ` /properties ` | See value pair 9 | See value pair 9 |
| ` /required ` | ` ["columns", "targets", "rows", "rules", "active", "matches", "style_status", "style_error"] ` | **Not present** |
| ` /title ` | ` "ConfigTableReply" ` | ` "ConfigTableOutput" ` |
| ` /type ` | ` "object" ` | **Not present** |

#### Value pair 1: ` /$defs/ConfigRowSummary `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A row's fixed id and name, in table order.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "type": "string"
    }
  },
  "required": [
    "id",
    "name"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/ConfigTableReply `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "What `config.table` and `config.rules` return.",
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
    "style_error"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/ConfigTableSummary `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A configuration table without cells, rules, rebuild problems or style records.",
  "properties": {
    "active": {
      "description": "The active row's name, or null.",
      "type": [
        "string",
        "null"
      ]
    },
    "columns": {
      "items": {
        "type": "string"
      },
      "type": "array"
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
    },
    "row_count": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "rows": {
      "items": {
        "$ref": "#/$defs/ConfigRowSummary"
      },
      "type": "array"
    }
  },
  "required": [
    "columns",
    "rows",
    "row_count",
    "active"
  ],
  "type": "object"
}
```

#### Value pair 9: ` /properties `

**0.61.0**

```json
{
  "active": {
    "description": "The active row's name, or `null`.",
    "type": [
      "string",
      "null"
    ]
  },
  "columns": {
    "description": "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's.",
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
  }
}
```

**0.73.0**

Not present.

Native metadata comparison only; runtime compatibility is not verified.
