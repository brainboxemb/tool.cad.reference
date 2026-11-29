{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "parameters.change — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-parameters.change.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/parameters.change.md)

[Current command](../commands/parameters.change.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FailedFeature/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ParamChangedOne/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ParamRename/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SwitchedFeature/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 5 | See value pair 5 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 5: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "A parameter was deleted (`delete`).",
    "properties": {
      "deleted": {
        "description": "The deleted parameter's name.",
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

**0.48.1**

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

Native metadata comparison only; runtime compatibility is not verified.
