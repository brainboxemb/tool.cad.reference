{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "plastic.manage_rules — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-plastic.manage_rules.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/plastic.manage_rules.md)

[Current command](../commands/plastic.manage_rules.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/RuleExpressions/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RuleInfo/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RuleValues/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RuleValuesOrError/anyOf ` | ` [{"$ref": "#/$defs/RuleValues"}, {"properties": {"error": {"type": "string"}}, "required": ["error"], "type": "object"}] ` | ` [{"$ref": "#/$defs/RuleValues"}, {"properties": {"error": {"type": "string"}, "finished_sketch": {"description": "Name of the sketch finished before this edit started.", "type": "string"}}, "required": ["error"], "type": "object"}] ` |
| ` /anyOf ` | See value pair 5 | See value pair 5 |

#### Value pair 5: ` /anyOf `

**0.45.0**

```json
[
  {
    "properties": {
      "active": {
        "description": "The active rule, if any.",
        "type": [
          "string",
          "null"
        ]
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "rule": {
        "$ref": "#/$defs/RuleInfo"
      }
    },
    "required": [
      "rule",
      "active"
    ],
    "type": "object"
  },
  {
    "properties": {
      "deleted": {
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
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
      "active": {
        "description": "The active rule, if any.",
        "type": [
          "string",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "rule": {
        "$ref": "#/$defs/RuleInfo"
      }
    },
    "required": [
      "rule",
      "active"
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
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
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
