{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "inspect.continuity — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-inspect.continuity.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/inspect.continuity.md)

[Current command](../commands/inspect.continuity.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/BodyReport/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/EdgeReport/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Metric/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Summary/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Tolerances/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 6 | See value pair 6 |

#### Value pair 6: ` /anyOf `

**0.45.0**

```json
[
  {
    "properties": {
      "analysis": {
        "type": "string"
      },
      "cleared": {
        "type": "boolean"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "analysis",
      "cleared"
    ],
    "type": "object"
  },
  {
    "properties": {
      "analysis": {
        "type": "string"
      },
      "bodies": {
        "items": {
          "$ref": "#/$defs/BodyReport"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "samples": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "summary": {
        "$ref": "#/$defs/Summary"
      },
      "tolerances": {
        "$ref": "#/$defs/Tolerances"
      }
    },
    "required": [
      "analysis",
      "samples",
      "tolerances",
      "bodies",
      "summary"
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
      "analysis": {
        "type": "string"
      },
      "cleared": {
        "type": "boolean"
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
      "analysis",
      "cleared"
    ],
    "type": "object"
  },
  {
    "properties": {
      "analysis": {
        "type": "string"
      },
      "bodies": {
        "items": {
          "$ref": "#/$defs/BodyReport"
        },
        "type": "array"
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
      },
      "samples": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "summary": {
        "$ref": "#/$defs/Summary"
      },
      "tolerances": {
        "$ref": "#/$defs/Tolerances"
      }
    },
    "required": [
      "analysis",
      "samples",
      "tolerances",
      "bodies",
      "summary"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
