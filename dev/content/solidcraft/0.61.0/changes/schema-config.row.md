{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "config.row — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-config.row.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.row.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/RowReplyKind ` | See value pair 1 | See value pair 1 |
| ` /properties/reply ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/RowReplyKind `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "How `config.row` replies.",
  "oneOf": [
    {
      "const": "full",
      "description": "The whole table, as `config.table` gives it.",
      "type": "string"
    },
    {
      "const": "short",
      "description": "An acknowledgment of the row edited.",
      "type": "string"
    }
  ]
}
```

#### Value pair 2: ` /properties/reply `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RowReplyKind"
    },
    {
      "type": "null"
    }
  ],
  "description": "What the edit replies with: `full`, the whole table as `config.table` gives it, or\n`short`, an acknowledgment of the one row whose size doesn't grow with the table (for a\nscript that adds many rows). Default: full."
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/ConfigRowReply ` | See value pair 1 | See value pair 1 |
| ` /$defs/ConfigTableReply ` | See value pair 2 | See value pair 2 |
| ` /anyOf ` | **Not present** | `` [{"$ref": "#/$defs/ConfigTableReply", "description": "The whole table (the default)."}, {"$ref": "#/$defs/ConfigRowReply", "description": "`reply: short`: the row edited."}] `` |
| ` /description ` | `` "What `config.table` and `config.rules` return." `` | `` "What `config.row` returns: the whole table, or with `reply: short` an acknowledgment of the row." `` |
| ` /properties ` | See value pair 5 | See value pair 5 |
| ` /required ` | ` ["columns", "targets", "rows", "rules", "active", "matches", "style_status", "style_error"] ` | **Not present** |
| ` /title ` | ` "ConfigTableReply" ` | ` "ConfigRowOutput" ` |
| ` /type ` | ` "object" ` | **Not present** |

#### Value pair 1: ` /$defs/ConfigRowReply `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "Compact acknowledgment of a configuration row edit (`reply: short`). Use config.table for cells.",
  "properties": {
    "active": {
      "type": [
        "string",
        "null"
      ]
    },
    "deleted": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "index": {
      "description": "Zero-based position after the edit; null for deletion.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "name": {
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
    }
  },
  "required": [
    "id",
    "name",
    "index",
    "deleted",
    "row_count",
    "active"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/ConfigTableReply `

**0.57.0**

Not present.

**0.61.0**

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

#### Value pair 5: ` /properties `

**0.57.0**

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

**0.61.0**

Not present.

Native metadata comparison only; runtime compatibility is not verified.
