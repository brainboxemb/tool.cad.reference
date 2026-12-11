{
  "referenceBackend": "solidcraft",
  "referenceCategory": "expr",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "expr.evaluate",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/expr.evaluate.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/expr.evaluate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/expr.evaluate.json)

## Input JSON Schema

What \`expr.evaluate\` takes, as the handler reads it: see \[\`ExprEvaluateParams\`\].

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expression ` | [` ExpressionText `](#input-json-schema-type-expressiontext) | Yes | The expression: text (\`25 mm\`, \`W / 2\`, \`name = 3 \* W\`) or a number. With unit \`text\`, the text a text parameter would hold. |  |
| ` kind ` | ` string \| null ` | No | What it must evaluate to: \`length\`, \`angle\`, \`mass\`, \`volume\`, \`area\` or \`unitless\` (\`number\` too). Default: the unit's kind, or what the expression is. Not read when \`unit\` is \`text\`. | default: ` null ` |
| ` unit ` | ` string \| null ` | No | The unit the answer is shown in, and what bare numbers mean: a unit expressions know (\`mm\`, \`in\`, \`deg\`, \`kg\`, \`mm³\`, \`m²\`…; each is listed in docs/book/src/guide/parameters.md), \`""\` (none) or \`text\` (a text parameter's text). Default: none; bare numbers follow the design's length unit. | default: ` null ` |


### Referenced types

#### Input JSON Schema type ExpressionText

` number \| string `

An expression as text, or a number.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ExpressionText": {
      "description": "An expression as text, or a number.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `expr.evaluate` takes, as the handler reads it: see [`ExprEvaluateParams`].",
  "properties": {
    "expression": {
      "$ref": "#/$defs/ExpressionText",
      "description": "The expression: text (`25 mm`, `W / 2`, `name = 3 * W`) or a number. With unit `text`, the\ntext a text parameter would hold."
    },
    "kind": {
      "default": null,
      "description": "What it must evaluate to: `length`, `angle`, `mass`, `volume`, `area` or `unitless` (`number`\ntoo). Default: the unit's kind, or what the expression is. Not read when `unit` is `text`.",
      "type": [
        "string",
        "null"
      ]
    },
    "unit": {
      "default": null,
      "description": "The unit the answer is shown in, and what bare numbers mean: a unit expressions know\n(`mm`, `in`, `deg`, `kg`, `mm³`, `m²`…; each is listed in docs/book/src/guide/parameters.md), `\"\"`\n(none) or `text` (a text parameter's text). Default: none; bare numbers follow the design's\nlength unit.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "expression"
  ],
  "title": "ExprEvaluateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`expr.evaluate\` returns: one of three shapes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type EvalKind

` string `

What an evaluated expression is. enum: ` ["length", "angle", "unitless", "mass", "volume", "area"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "EvalKind": {
      "description": "What an evaluated expression is.",
      "enum": [
        "length",
        "angle",
        "unitless",
        "mass",
        "volume",
        "area"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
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
          "description": "The parameters a words expression names; empty for a text as typed.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "text": {
          "description": "The text, without the quotes round it, or what a words expression comes to.",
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
          "description": "Its value in the unit asked for; with none, in its kind's unit (degrees for an angle,\nkilograms for a mass) and the value itself otherwise.",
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
          "description": "Its value: mm for a length, radians for an angle, g for a mass, mm³ for a volume, mm² for\nan area.",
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
  ],
  "description": "What `expr.evaluate` returns: one of three shapes.",
  "properties": {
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
  "title": "ExprEvaluated",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
expression, kind?: length|angle|mass|volume|area|unitless (or unit?: mm|in|deg|kg…; text: the text a text parameter would hold, a words expression evaluated, as `text`) → ok, value (mm/rad/g/mm³/mm²), kind, display_value (in the unit, else the kind's: deg, kg…), references, error
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "params",
  "id": "expr.evaluate",
  "label": "Evaluate Expression",
  "panel": "",
  "params": "expression, kind?: length|angle|mass|volume|area|unitless (or unit?: mm|in|deg|kg…; text: the text a text parameter would hold, a words expression evaluated, as `text`) → ok, value (mm/rad/g/mm³/mm²), kind, display_value (in the unit, else the kind's: deg, kg…), references, error",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/expr.evaluate.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/expr.evaluate.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/expr.evaluate.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/expr.evaluate.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/expr.evaluate.md) | metadata changed | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/expr.evaluate.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/expr.evaluate.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/expr.evaluate.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/expr.evaluate.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/expr.evaluate.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/expr.evaluate.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
