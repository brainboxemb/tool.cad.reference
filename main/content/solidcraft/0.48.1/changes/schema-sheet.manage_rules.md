{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sheet.manage_rules — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sheet.manage_rules.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sheet.manage_rules.md)

[Current command](../commands/sheet.manage_rules.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/RuleFeatureError/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RuleReply/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RuleValuesReply/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 4 | See value pair 4 |

#### Value pair 4: ` /anyOf `

**0.45.0**

```json
[
  {
    "properties": {
      "errors": {
        "items": {
          "$ref": "#/$defs/RuleFeatureError"
        },
        "type": "array"
      },
      "notes": {
        "description": "What a standard library pick estimated or found (#18304): a K-factor from the bend\nmodel, a radius under the material's published minimum.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "rule": {
        "$ref": "#/$defs/RuleReply"
      },
      "values": {
        "$ref": "#/$defs/RuleValuesReply"
      }
    },
    "required": [
      "rule",
      "values",
      "errors"
    ],
    "type": "object"
  },
  {
    "properties": {
      "deleted": {
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "deleted"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "properties": {
      "errors": {
        "items": {
          "$ref": "#/$defs/RuleFeatureError"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "notes": {
        "description": "What a standard library pick estimated or found (#18304): a K-factor from the bend\nmodel, a radius under the material's published minimum.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "rule": {
        "$ref": "#/$defs/RuleReply"
      },
      "values": {
        "$ref": "#/$defs/RuleValuesReply"
      }
    },
    "required": [
      "rule",
      "values",
      "errors"
    ],
    "type": "object"
  },
  {
    "properties": {
      "deleted": {
        "type": "string"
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
      }
    },
    "required": [
      "deleted"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
