{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "form.prototype.validate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-form.prototype.validate.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.validate.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "tolerance": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "title": "Validate",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CheckResult": {
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "message": {
            "type": [
              "string",
              "null"
            ]
          },
          "status": {
            "$ref": "#/$defs/CheckStatus"
          }
        },
        "required": [
          "status",
          "message"
        ],
        "type": "object"
      },
      "CheckStage": {
        "enum": [
          "source",
          "fitting",
          "complete"
        ],
        "type": "string"
      },
      "CheckStatus": {
        "enum": [
          "passed",
          "failed",
          "not_supported",
          "not_run"
        ],
        "type": "string"
      },
      "CheckedShape": {
        "enum": [
          "solid",
          "surface"
        ],
        "type": "string"
      },
      "FitBasis": {
        "enum": [
          "subdivision_samples",
          "boundary_and_guide_samples"
        ],
        "type": "string"
      },
      "SampledFit": {
        "properties": {
          "basis": {
            "$ref": "#/$defs/FitBasis"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "patches": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "sampled_deviation_mm": {
            "format": "double",
            "type": "number"
          },
          "subdivision_level": {
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          }
        },
        "required": [
          "sampled_deviation_mm",
          "basis",
          "patches",
          "subdivision_level"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "conversion": {
        "$ref": "#/$defs/CheckResult"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "fit": {
        "anyOf": [
          {
            "$ref": "#/$defs/SampledFit"
          },
          {
            "type": "null"
          }
        ]
      },
      "record": {
        "$ref": "#/$defs/CheckResult"
      },
      "shape": {
        "anyOf": [
          {
            "$ref": "#/$defs/CheckedShape"
          },
          {
            "type": "null"
          }
        ]
      },
      "smlib": {
        "$ref": "#/$defs/CheckResult"
      },
      "stage": {
        "$ref": "#/$defs/CheckStage"
      },
      "staged_forms_not_checked": {
        "description": "The active Form before any Finish boolean; staged Forms are outside this report.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "tolerance_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "tolerance_mm",
      "staged_forms_not_checked",
      "stage",
      "shape",
      "fit",
      "conversion",
      "record",
      "smlib"
    ],
    "title": "ValidationReply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
