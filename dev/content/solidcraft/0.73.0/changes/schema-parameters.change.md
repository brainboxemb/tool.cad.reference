{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.change — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parameters.change.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.change.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ParamChangedOne/properties/warnings ` | **Not present** | ` {"description": "The features whose warning the change gave, changed or ended, when there are any.", "items": {"$ref": "#/$defs/WarnedFeature"}, "type": "array"} ` |
| ` /$defs/WarnedFeature ` | See value pair 2 | See value pair 2 |
| ` /anyOf ` | See value pair 3 | See value pair 3 |
| ` /properties/mate_warnings ` | See value pair 4 | See value pair 4 |

#### Value pair 2: ` /$defs/WarnedFeature `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A feature whose warning a change changed: its name and its warning now.",
  "properties": {
    "feature": {
      "description": "The feature's name.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "warning": {
      "description": "Its warning after the change; `null` when the change ended the warning it had.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "warning"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /anyOf `

**0.61.0**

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

**0.73.0**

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
      },
      "warnings": {
        "description": "The features whose warning the change gave, changed or ended, when there are any.",
        "items": {
          "$ref": "#/$defs/WarnedFeature"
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

#### Value pair 4: ` /properties/mate_warnings `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "One line for each assembly joint (mate) that held before the change and no longer does:\nits name, the occurrences it joins and how far off it is, in the design's length unit.\nThe change itself is kept. Left out when every joint still holds.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
