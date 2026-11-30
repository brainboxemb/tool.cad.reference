{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "parameters.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-parameters.add.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/parameters.add.md)

[Current command](../commands/parameters.add.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/unit/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/unit/description `

**0.50.0**

```json
"The unit: `mm`, `cm`, `m`, `in`, `ft`, `deg`, `rad`, `\"\"` (no unit) or `text` (a text\nparameter, whose expression is its text). Default: the expression's own unit, a length\nin the design's units."
```

**0.52.0**

```json
"The unit: a unit expressions know (`mm`, `in`, `deg`, `kg`, `mm³`, `m²`…; each is listed in\ndocs/book/src/guide/parameters.md), `\"\"` (no unit) or `text` (a text parameter, whose\nexpression is its text). Default: the expression's own unit, a length in the design's units."
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /anyOf `

**0.50.0**

```json
[
  {
    "description": "A text parameter.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "text": {
        "description": "Its text.",
        "type": "string"
      },
      "unit": {
        "description": "Always `text`.",
        "type": "string"
      },
      "value": {
        "description": "Always `null`: a text has no number.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "unit",
      "text",
      "value"
    ],
    "type": "object"
  },
  {
    "description": "A number.",
    "properties": {
      "display_value": {
        "description": "Its value in its own unit; `null` if it can't be worked out.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "unit": {
        "description": "Its unit; `\"\"` for none.",
        "type": [
          "string",
          "null"
        ]
      },
      "value": {
        "description": "Its value in mm for a length and degrees for an angle, as in every reply; `null` if\nit can't be worked out.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "unit",
      "value",
      "display_value"
    ],
    "type": "object"
  }
]
```

**0.52.0**

```json
[
  {
    "description": "A text parameter.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "text": {
        "description": "Its text.",
        "type": "string"
      },
      "unit": {
        "description": "Always `text`.",
        "type": "string"
      },
      "value": {
        "description": "Always `null`: a text has no number.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "unit",
      "text",
      "value"
    ],
    "type": "object"
  },
  {
    "description": "A number.",
    "properties": {
      "display_value": {
        "description": "Its value in its own unit; `null` if it can't be worked out.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "unit": {
        "description": "Its unit; `\"\"` for none.",
        "type": [
          "string",
          "null"
        ]
      },
      "value": {
        "description": "Its value in mm for a length, degrees for an angle, g for a mass, mm³ for a volume and\nmm² for an area, as in every reply; `null` if it can't be worked out.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "unit",
      "value",
      "display_value"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
