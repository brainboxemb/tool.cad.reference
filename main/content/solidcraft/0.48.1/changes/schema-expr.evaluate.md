{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "expr.evaluate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-expr.evaluate.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/expr.evaluate.md)

[Current command](../commands/expr.evaluate.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "With unit `text`: the text a text parameter would hold.",
    "properties": {
      "kind": {
        "description": "Always `text`.",
        "type": "string"
      },
      "ok": {
        "description": "Always true.",
        "type": "boolean"
      },
      "references": {
        "description": "Always empty.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "text": {
        "description": "The text, without the quotes round it.",
        "type": "string"
      }
    },
    "required": [
      "ok",
      "kind",
      "text",
      "references"
    ],
    "type": "object"
  },
  {
    "description": "The expression evaluated.",
    "properties": {
      "defines": {
        "description": "For `name = expression`: the name it would define.",
        "type": [
          "string",
          "null"
        ]
      },
      "display_value": {
        "description": "Its value in the unit asked for; with none, degrees for an angle and the value itself\notherwise.",
        "format": "double",
        "type": "number"
      },
      "kind": {
        "$ref": "#/$defs/EvalKind",
        "description": "What it is."
      },
      "ok": {
        "description": "Always true.",
        "type": "boolean"
      },
      "references": {
        "description": "The parameters it names.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "value": {
        "description": "Its value: mm for a length, radians for an angle.",
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "ok",
      "value",
      "kind",
      "display_value",
      "references"
    ],
    "type": "object"
  },
  {
    "description": "The expression didn't evaluate.",
    "properties": {
      "defines": {
        "description": "For `name = expression`: the name it would define.",
        "type": [
          "string",
          "null"
        ]
      },
      "error": {
        "description": "Why.",
        "type": "string"
      },
      "ok": {
        "description": "Always false.",
        "type": "boolean"
      },
      "references": {
        "description": "The parameters it names.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "ok",
      "error",
      "references"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "With unit `text`: the text a text parameter would hold.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "description": "Always `text`.",
        "type": "string"
      },
      "ok": {
        "description": "Always true.",
        "type": "boolean"
      },
      "references": {
        "description": "Always empty.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "text": {
        "description": "The text, without the quotes round it.",
        "type": "string"
      }
    },
    "required": [
      "ok",
      "kind",
      "text",
      "references"
    ],
    "type": "object"
  },
  {
    "description": "The expression evaluated.",
    "properties": {
      "defines": {
        "description": "For `name = expression`: the name it would define.",
        "type": [
          "string",
          "null"
        ]
      },
      "display_value": {
        "description": "Its value in the unit asked for; with none, degrees for an angle and the value itself\notherwise.",
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "$ref": "#/$defs/EvalKind",
        "description": "What it is."
      },
      "ok": {
        "description": "Always true.",
        "type": "boolean"
      },
      "references": {
        "description": "The parameters it names.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "value": {
        "description": "Its value: mm for a length, radians for an angle.",
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "ok",
      "value",
      "kind",
      "display_value",
      "references"
    ],
    "type": "object"
  },
  {
    "description": "The expression didn't evaluate.",
    "properties": {
      "defines": {
        "description": "For `name = expression`: the name it would define.",
        "type": [
          "string",
          "null"
        ]
      },
      "error": {
        "description": "Why.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "ok": {
        "description": "Always false.",
        "type": "boolean"
      },
      "references": {
        "description": "The parameters it names.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "ok",
      "error",
      "references"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
