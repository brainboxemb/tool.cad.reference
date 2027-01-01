{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.inspect_pick — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-timeline.inspect_pick.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/timeline.inspect_pick.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "CheckpointId": {
        "description": "A checkpoint's id, from edit.checkpoint.",
        "minimum": 0,
        "type": "integer"
      },
      "FeatureRef": {
        "description": "A feature by id (a whole number) or by name.",
        "minimum": 0,
        "type": [
          "integer",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "checkpoint": {
        "$ref": "#/$defs/CheckpointId"
      },
      "feature": {
        "$ref": "#/$defs/FeatureRef"
      },
      "index": {
        "description": "Zero-based position in the saved edges or faces.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "outline": {
        "default": false,
        "description": "Also return display lines for the two input bodies.",
        "type": "boolean"
      },
      "path": {
        "description": "Occurrence ids from the root. Required for a repeated component.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "feature",
      "index",
      "checkpoint"
    ],
    "title": "InspectPickParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "PickLine": {
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "picked": {
            "type": "boolean"
          },
          "points": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": "array"
          }
        },
        "required": [
          "picked",
          "points"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "before": {
        "items": {
          "$ref": "#/$defs/PickLine"
        },
        "type": "array"
      },
      "body": {
        "type": "string"
      },
      "checkpoint": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "component": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "feature": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "index": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "input": {
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "now": {
        "items": {
          "$ref": "#/$defs/PickLine"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "point_mm": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "source_feature": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "topology_index": {
        "description": "Index on the checkpoint input only, never on today's solid.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "checkpoint",
      "feature",
      "input",
      "index",
      "name",
      "component",
      "path",
      "body",
      "source_feature",
      "topology_index",
      "point_mm"
    ],
    "title": "PickEvidence",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
