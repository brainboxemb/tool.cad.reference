{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "expr.evaluate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-expr.evaluate.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/expr.evaluate.md)

[Current command](../commands/expr.evaluate.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/kind/description ` | `` "What it must evaluate to: `length`, `angle` or `unitless` (`number` too). Default: the\nunit's kind, or what the expression is. Not read when `unit` is `text`." `` | `` "What it must evaluate to: `length`, `angle`, `mass`, `volume`, `area` or `unitless` (`number`\ntoo). Default: the unit's kind, or what the expression is. Not read when `unit` is `text`." `` |
| ` /properties/unit/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/unit/description `

**0.50.0**

```json
"The unit the answer is shown in, and what bare numbers mean: `mm`, `cm`, `m`, `in`, `ft`,\n`deg`, `rad`, `\"\"` (none) or `text` (a text parameter's text). Default: none; bare numbers\nfollow the design's length unit."
```

**0.52.0**

```json
"The unit the answer is shown in, and what bare numbers mean: a unit expressions know\n(`mm`, `in`, `deg`, `kg`, `mm³`, `m²`…; each is listed in docs/book/src/guide/parameters.md), `\"\"`\n(none) or `text` (a text parameter's text). Default: none; bare numbers follow the design's\nlength unit."
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/EvalKind/enum ` | ` ["length", "angle", "unitless"] ` | ` ["length", "angle", "unitless", "mass", "volume", "area"] ` |
| ` /anyOf ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /anyOf `

**0.50.0**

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

**0.52.0**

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
]
```

Native metadata comparison only; runtime compatibility is not verified.
