{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.activate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-config.activate.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.activate.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/RowReplyKind ` | **Not present** | ` {"description": "How configuration commands reply.", "oneOf": [{"const": "full", "description": "The command's complete result.", "type": "string"}, {"const": "short", "description": "A compact summary of the result.", "type": "string"}]} ` |
| ` /description ` | ` "Switch to a configuration row: its parameter values, suppressions, materials and appearances\nare set, and its rules run. Refused, with nothing changed, when a feature that builds now\nwould fail in it." ` | ` "Activate a configuration, optionally returning only its active row, errors and body changes." ` |
| ` /properties/refuse_failures ` | See value pair 3 | See value pair 3 |
| ` /properties/reply ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/RowReplyKind"}, {"type": "null"}], "description": "`short` omits the table, rule trace and style records. Default: full."} `` |
| ` /title ` | ` "ConfigRowParams" ` | ` "ConfigActivateParams" ` |

#### Value pair 3: ` /properties/refuse_failures `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": false,
  "description": "Refuse the switch, changing nothing, when a feature or sketch that builds now would fail\nin the row, as switching did before #28994. For a caller that must not leave the design\non a row that fails, such as finishing an edit in place.",
  "type": "boolean"
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ConfigActivation ` | See value pair 1 | See value pair 1 |
| ` /$defs/ConfigActivationSummary ` | See value pair 2 | See value pair 2 |
| ` /$defs/ConfigTableRow/properties/failures ` | **Not present** | ` {"description": "Features and sketches that failed: nothing built.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/sketches ` | **Not present** | ` {"description": "Sketches that couldn't be solved and kept their last shape, or have a warning.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/warnings ` | **Not present** | ` {"description": "Features that built with a warning, such as a fillet reduced to fit.", "items": {"type": "string"}, "type": "array"} ` |
| ` /anyOf ` | **Not present** | ` [{"$ref": "#/$defs/ConfigActivation"}, {"$ref": "#/$defs/ConfigActivationSummary"}] ` |
| ` /description ` | `` "What `config.activate` and `config.preview` return: the table after the switch, and what the\nswitch did." `` | `` "What `config.activate` returns: the full activation by default, or its essential results." `` |
| ` /properties ` | See value pair 8 | See value pair 8 |
| ` /required ` | ` ["columns", "targets", "rows", "rules", "active", "matches", "style_status", "style_error", "errors", "trace", "styles"] ` | **Not present** |
| ` /title ` | ` "ConfigActivation" ` | ` "ConfigActivationOutput" ` |
| ` /type ` | ` "object" ` | **Not present** |

#### Value pair 1: ` /$defs/ConfigActivation `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "What `config.activate` and `config.preview` return: the table after the switch, and what the\nswitch did.",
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
    "errors": {
      "description": "The features that fail after the switch, `<name>: <error>` each, those that failed\nbefore included.",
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
    "parameters": {
      "description": "For `config.preview`: the parameters as the row would set them, as `parameters.list`\ngives them.",
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "preview": {
      "description": "For `config.preview`: always true. The design and its history are unchanged.",
      "type": [
        "boolean",
        "null"
      ]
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
    "styles": {
      "description": "Each style column's state after the switch.",
      "items": true,
      "type": "array"
    },
    "targets": {
      "description": "Each column: its key, a label to show, and what it drives.",
      "items": {
        "$ref": "#/$defs/ConfigTarget"
      },
      "type": "array"
    },
    "trace": {
      "description": "What each rule did.",
      "items": true,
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
    "errors",
    "trace",
    "styles"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/ConfigActivationSummary `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The activated row and its failures, without repeating the configuration table.",
  "properties": {
    "active": {
      "description": "The active row's name, or null.",
      "type": [
        "string",
        "null"
      ]
    },
    "changed_bodies": {
      "description": "Existing solids whose exact geometry or topology differs, and mesh bodies whose held shape was replaced.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created_bodies": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "errors": {
      "description": "The same feature failures as the full activation reply.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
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
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "removed_bodies": {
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
    "sketches": {
      "description": "Sketches that couldn't be solved and kept their last shape, or have a warning.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "style_error": {
      "description": "Why the style columns could not be applied, when present.",
      "type": [
        "string",
        "null"
      ]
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
    "active",
    "row_count",
    "errors",
    "created_bodies",
    "changed_bodies",
    "removed_bodies"
  ],
  "type": "object"
}
```

#### Value pair 8: ` /properties `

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
  "errors": {
    "description": "The features that fail after the switch, `<name>: <error>` each, those that failed\nbefore included.",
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
  "parameters": {
    "description": "For `config.preview`: the parameters as the row would set them, as `parameters.list`\ngives them.",
    "items": true,
    "type": [
      "array",
      "null"
    ]
  },
  "preview": {
    "description": "For `config.preview`: always true. The design and its history are unchanged.",
    "type": [
      "boolean",
      "null"
    ]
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
  "styles": {
    "description": "Each style column's state after the switch.",
    "items": true,
    "type": "array"
  },
  "targets": {
    "description": "Each column: its key, a label to show, and what it drives.",
    "items": {
      "$ref": "#/$defs/ConfigTarget"
    },
    "type": "array"
  },
  "trace": {
    "description": "What each rule did.",
    "items": true,
    "type": "array"
  }
}
```

**0.73.0**

Not present.

Native metadata comparison only; runtime compatibility is not verified.
