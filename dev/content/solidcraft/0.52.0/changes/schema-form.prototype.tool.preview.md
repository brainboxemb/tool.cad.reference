{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "form.prototype.tool.preview — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-form.prototype.tool.preview.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.tool.preview.md)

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
      },
      "FormObject": {
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "draft",
                "type": "string"
              },
              "part": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "kind",
              "part"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "feature": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "kind": {
                "const": "feature",
                "type": "string"
              }
            },
            "required": [
              "kind",
              "feature"
            ],
            "type": "object"
          }
        ]
      },
      "Match": {
        "additionalProperties": false,
        "properties": {
          "adjacent_faces": {
            "default": false,
            "type": "boolean"
          },
          "body": {
            "type": "string"
          },
          "curvature_relative": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "edge": {
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "edges": {
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "face": {
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "order": {
            "default": 0,
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "position_mm": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "tangent_deg": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "tolerance": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "wire_from_face": {
            "default": false,
            "type": "boolean"
          }
        },
        "required": [
          "body",
          "edge"
        ],
        "type": "object"
      },
      "Pipe": {
        "additionalProperties": false,
        "properties": {
          "body": {
            "type": [
              "string",
              "null"
            ]
          },
          "curves": {
            "items": {
              "type": "string"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "diameter": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "edges": {
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "overrides": {
            "items": {
              "$ref": "#/$defs/PipeOverride"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "path_samples": {
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "regenerate": {
            "default": false,
            "type": "boolean"
          },
          "section_density": {
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "sketch": {
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "PipeOverride": {
        "additionalProperties": false,
        "properties": {
          "diameter": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "samples": {
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "segment": {
            "type": "string"
          }
        },
        "required": [
          "segment"
        ],
        "type": "object"
      },
      "Project": {
        "additionalProperties": false,
        "properties": {
          "direction": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "origin": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "points": {
            "$ref": "#/$defs/ProjectionPoints"
          },
          "tool": {
            "$ref": "#/$defs/ProjectionTool"
          },
          "vertices": {
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "tool",
          "vertices"
        ],
        "type": "object"
      },
      "ProjectionPoints": {
        "enum": [
          "control",
          "surface"
        ],
        "type": "string"
      },
      "ProjectionTool": {
        "enum": [
          "flatten",
          "straighten"
        ],
        "type": "string"
      },
      "Surface": {
        "additionalProperties": false,
        "properties": {
          "body": {
            "type": "string"
          },
          "continuity": {
            "default": 0,
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "face": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "partition": {
            "type": [
              "boolean",
              "null"
            ]
          },
          "reattach": {
            "anyOf": [
              {
                "$ref": "#/$defs/SurfaceMapping"
              },
              {
                "type": "null"
              }
            ],
            "description": "Required only for retained-source repair; preserves the existing guide counts and sculpt offsets."
          },
          "segments": {
            "default": [
              2,
              2
            ],
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "body",
          "face"
        ],
        "type": "object"
      },
      "SurfaceMapping": {
        "additionalProperties": false,
        "description": "An explicit logical chart correspondence, never inferred during repair.",
        "properties": {
          "reverse_u": {
            "type": "boolean"
          },
          "reverse_v": {
            "type": "boolean"
          },
          "swap": {
            "type": "boolean"
          }
        },
        "required": [
          "swap",
          "reverse_u",
          "reverse_v"
        ],
        "type": "object"
      },
      "Topology": {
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
        "type": "object"
      },
      "Unweld": {
        "additionalProperties": false,
        "properties": {
          "edges": {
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
          "name": {
            "type": [
              "string",
              "null"
            ]
          },
          "separate": {
            "default": true,
            "type": "boolean"
          }
        },
        "required": [
          "edges"
        ],
        "type": "object"
      },
      "Weld": {
        "additionalProperties": false,
        "properties": {
          "first_edge": {
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "other": {
            "$ref": "#/$defs/FormObject"
          },
          "second_edge": {
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "other",
          "first_edge",
          "second_edge"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "matching": {
        "anyOf": [
          {
            "$ref": "#/$defs/Match"
          },
          {
            "type": "null"
          }
        ]
      },
      "pipe": {
        "anyOf": [
          {
            "$ref": "#/$defs/Pipe"
          },
          {
            "type": "null"
          }
        ]
      },
      "project": {
        "anyOf": [
          {
            "$ref": "#/$defs/Project"
          },
          {
            "type": "null"
          }
        ]
      },
      "surface": {
        "anyOf": [
          {
            "$ref": "#/$defs/Surface"
          },
          {
            "type": "null"
          }
        ]
      },
      "topology": {
        "anyOf": [
          {
            "$ref": "#/$defs/Topology"
          },
          {
            "type": "null"
          }
        ]
      },
      "unweld": {
        "anyOf": [
          {
            "$ref": "#/$defs/Unweld"
          },
          {
            "type": "null"
          }
        ]
      },
      "weld": {
        "anyOf": [
          {
            "$ref": "#/$defs/Weld"
          },
          {
            "type": "null"
          }
        ]
      }
    },
    "title": "ToolPreview",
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
