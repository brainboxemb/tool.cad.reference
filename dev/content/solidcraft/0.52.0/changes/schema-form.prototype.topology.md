{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "form.prototype.topology — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-form.prototype.topology.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.topology.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FillMode": {
        "enum": [
          "automatic",
          "single",
          "minimal",
          "reduced_star",
          "new_cap"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "displacement": {
        "default": [
          0.0,
          0.0,
          0.0
        ],
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "distance": {
        "default": 0.0,
        "format": "double",
        "type": "number"
      },
      "edges": {
        "default": [],
        "items": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "faces": {
        "default": [],
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "fill_mode": {
        "$ref": "#/$defs/FillMode"
      },
      "sharp": {
        "default": true,
        "type": "boolean"
      },
      "tolerance": {
        "description": "CAD fit tolerance in millimetres for refined Fill, Erase and Fill or cap removal.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "tool": {
        "type": "string"
      },
      "vertices": {
        "default": [],
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "tool"
    ],
    "title": "Topology",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FinishOptions": {
        "additionalProperties": false,
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "operation": {
            "type": [
              "string",
              "null"
            ]
          },
          "tolerance": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "active": {
        "type": "boolean"
      },
      "consumed_features": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "edge_creases": true,
      "editing_feature": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "faces": {
        "items": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "finish_options": {
        "anyOf": [
          {
            "$ref": "#/$defs/FinishOptions"
          },
          {
            "type": "null"
          }
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "hierarchy": true,
      "imported": true,
      "levels": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "loop_seams": {
        "description": "Logical seam edges created by base cage Insert Loop.",
        "items": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "match_report": true,
      "matching": true,
      "parameters": true,
      "parts": {
        "items": true,
        "type": [
          "array",
          "null"
        ]
      },
      "pipe": true,
      "pipe_segments": {
        "items": true,
        "type": [
          "array",
          "null"
        ]
      },
      "placement": true,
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
        "type": [
          "array",
          "null"
        ]
      },
      "profile": true,
      "redo": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "revision": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "symmetry": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "tool_preview": {
        "type": [
          "boolean",
          "null"
        ]
      },
      "triangles": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "undo": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "vertex_creases": true
    },
    "required": [
      "active"
    ],
    "title": "Reply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
