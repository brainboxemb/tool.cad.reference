{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sheet.manage_rules — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sheet.manage_rules.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sheet.manage_rules.md)

[Current command](../commands/sheet.manage_rules.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/bend_method ` | **Not present** | `` {"description": "With `gauge`, the bend method the K-factor estimate is for: air (default), bottoming or\ncoining. Ignored otherwise.", "type": ["string", "null"]} `` |
| ` /properties/gauge ` | See value pair 2 | See value pair 2 |
| ` /properties/material ` | See value pair 3 | See value pair 3 |

#### Value pair 2: ` /properties/gauge `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "A gauge or metric thickness of `material` in the standard library (`16`, `16 ga`,\n`1.5 mm`): the rule takes its\nthickness and keeps its own bend radius; its K-factor is the bend model's estimate, unless\n`k_factor` is given. Needs `material`. Ignored when deleting.",
  "type": [
    "string",
    "null"
  ]
}
```

#### Value pair 3: ` /properties/material `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "The material the rule is for: a label of at most 128 characters on one line, saved with\nthe rule; empty clears it. With `gauge`, a material of the standard library\n(`sheet.rule_library`). Ignored when deleting.",
  "type": [
    "string",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/RuleReply/properties/material ` | **Not present** | ` {"description": "The material the rule is for; left out when none is set.", "type": "string"} ` |
| ` /anyOf ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /anyOf `

**0.43.0**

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

Native metadata comparison only; runtime compatibility is not verified.
