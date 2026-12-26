{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.convert_blend — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.convert_blend.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.convert_blend.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "BlendTarget": {
        "description": "Target blend type for `solid.convert_blend`.",
        "enum": [
          "fillet",
          "chamfer"
        ],
        "type": "string"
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
    "description": "Convert a Fillet feature to a Chamfer, or a Chamfer feature to a Fillet, in place on the\ntimeline (#31985). Keeps the feature's position, id, name, edges, body, `tangent_chain`, and\nsize expression(s). Features that do not map one-to-one are refused with the reason.",
    "properties": {
      "feature": {
        "$ref": "#/$defs/FeatureRef",
        "description": "The Fillet or Chamfer feature, by id or name."
      },
      "target": {
        "anyOf": [
          {
            "$ref": "#/$defs/BlendTarget"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "Target blend type (`fillet` or `chamfer`). When omitted, converts to the opposite type."
      }
    },
    "required": [
      "feature"
    ],
    "title": "ConvertBlendParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BlendTarget": {
        "description": "Target blend type for `solid.convert_blend`.",
        "enum": [
          "fillet",
          "chamfer"
        ],
        "type": "string"
      },
      "FailingFeature": {
        "description": "A feature that worked before a change and now fails to build.",
        "properties": {
          "error": {
            "description": "Why it fails.",
            "type": "string"
          },
          "feature": {
            "description": "The feature's name.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "feature",
          "error"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `solid.convert_blend` returns.",
    "properties": {
      "failing": {
        "description": "Features that worked before the conversion and now fail. Absent when there are none.",
        "items": {
          "$ref": "#/$defs/FailingFeature"
        },
        "type": "array"
      },
      "feature": {
        "description": "The converted feature, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "from": {
        "$ref": "#/$defs/BlendTarget",
        "description": "The blend type before conversion."
      },
      "name": {
        "description": "The feature's name (unchanged).",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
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
        "description": "How many features took an earlier result for the same inputs instead of being rebuilt.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "to": {
        "$ref": "#/$defs/BlendTarget",
        "description": "The blend type after conversion."
      },
      "warnings": {
        "description": "Non-fatal conversion notices (for example, fillet-only settings dropped on conversion to chamfer).",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "feature",
      "name",
      "from",
      "to",
      "recomputed",
      "restored"
    ],
    "title": "ConvertBlendResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
