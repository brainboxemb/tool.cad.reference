{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "parameters.change — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-parameters.change.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/parameters.change.md)

[Current command](../commands/parameters.change.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/unit/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/unit/description `

**0.50.0**

```json
"The unit: `mm`, `cm`, `m`, `in`, `ft`, `deg`, `rad`, `\"\"` (no unit) or `text`. Default:\nthe parameter's own, or for a new one its value's unit, a length in the design's units."
```

**0.52.0**

```json
"The unit: a unit expressions know (`mm`, `in`, `deg`, `kg`, `mm³`, `m²`…; each is listed in\ndocs/book/src/guide/parameters.md), `\"\"` (no unit) or `text`. Default: the parameter's own,\nor for a new one its value's kind's unit, a length in the design's units."
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/ParamChangedOne/properties/value/description ` | `` "Its value in mm for a length and degrees for an angle, as in every reply; `null` if it\ncan't be worked out." `` | `` "Its value in mm for a length, degrees for an angle, g for a mass, mm³ for a volume and mm²\nfor an area, as in every reply; `null` if it can't be worked out." `` |
| ` /anyOf ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /anyOf `

**0.50.0**

```json
[
  {
    "description": "A parameter was deleted (`delete`).",
    "properties": {
      "deleted": {
        "description": "The deleted parameter's name.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "deleted"
    ],
    "type": "object"
  },
  {
    "description": "Several parameters were set (`changes`).",
    "properties": {
      "changed": {
        "additionalProperties": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "description": "Each changed parameter's value, in mm for a length and degrees for an angle; `null`\nwhere it can't be worked out.",
        "type": "object"
      },
      "errors": {
        "description": "The features that failed to rebuild.",
        "items": {
          "$ref": "#/$defs/FailedFeature"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "recomputed": {
        "description": "How many features were rebuilt.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "restored": {
        "description": "How many features reused an earlier result for the same inputs (a value set back).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "switched": {
        "description": "The features the configuration rules switched, when they did.",
        "items": {
          "$ref": "#/$defs/SwitchedFeature"
        },
        "type": "array"
      }
    },
    "required": [
      "changed",
      "recomputed",
      "restored",
      "errors"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/ParamChangedOne",
    "description": "One parameter was changed."
  }
]
```

**0.52.0**

```json
[
  {
    "description": "A parameter was deleted (`delete`).",
    "properties": {
      "deleted": {
        "description": "The deleted parameter's name.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "deleted"
    ],
    "type": "object"
  },
  {
    "description": "Several parameters were set (`changes`).",
    "properties": {
      "changed": {
        "additionalProperties": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "description": "Each changed parameter's value, in mm for a length, degrees for an angle, g for a mass,\nmm³ for a volume and mm² for an area; `null` where it can't be worked out.",
        "type": "object"
      },
      "errors": {
        "description": "The features that failed to rebuild.",
        "items": {
          "$ref": "#/$defs/FailedFeature"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "recomputed": {
        "description": "How many features were rebuilt.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "restored": {
        "description": "How many features reused an earlier result for the same inputs (a value set back).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "switched": {
        "description": "The features the configuration rules switched, when they did.",
        "items": {
          "$ref": "#/$defs/SwitchedFeature"
        },
        "type": "array"
      }
    },
    "required": [
      "changed",
      "recomputed",
      "restored",
      "errors"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/ParamChangedOne",
    "description": "One parameter was changed."
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
