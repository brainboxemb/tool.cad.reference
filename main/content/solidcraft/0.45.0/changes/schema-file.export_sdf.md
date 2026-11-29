{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.export_sdf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-file.export_sdf.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/file.export_sdf.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "MeshQualityParam": {
        "description": "How closely an exported mesh follows curved faces.",
        "oneOf": [
          {
            "const": "standard",
            "description": "A chord tolerance of 2e-4 of each body's size.",
            "type": "string"
          },
          {
            "const": "fine",
            "description": "5e-5 of each body's size.",
            "type": "string"
          },
          {
            "const": "finest",
            "description": "1e-5 of each body's size.",
            "type": "string"
          }
        ]
      },
      "StringList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Export the design as a Gazebo model folder (docs/sdf.md): `model.config`, `model.sdf`, an STL\nmesh for each body and, for each shown decal, its image and a textured COLLADA quad, which\n`model.sdf` names as the visual's mesh and its albedo map.",
    "properties": {
      "bodies": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bodies to export, by name. Default: every body."
      },
      "model_uris": {
        "default": null,
        "description": "True names each file as `model://<name>/<file>`; false relative to `model.sdf`. Default:\nfalse.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "name": {
        "default": null,
        "description": "The model's name. Default: the folder's name.",
        "type": [
          "string",
          "null"
        ]
      },
      "path": {
        "description": "The model folder to write, made if missing; a `.sdf` ending is dropped. Files of the model\nalready in it are replaced, other files are left alone.",
        "type": "string"
      },
      "quality": {
        "anyOf": [
          {
            "$ref": "#/$defs/MeshQualityParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "How closely the meshes follow curved faces. Default: standard."
      },
      "static": {
        "default": null,
        "description": "True: scenery Gazebo never moves. False: the link has the bodies' mass and inertia.\nDefault: true.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "required": [
      "path"
    ],
    "title": "ExportSdfParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `file.export_sdf` returns.",
    "properties": {
      "bodies": {
        "description": "How many bodies and decals the model draws.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "decals": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "files": {
        "description": "Every file written, the meshes and images first, `model.config` and `model.sdf` last.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "format": {
        "description": "Always Sdf.",
        "type": "string"
      },
      "name": {
        "description": "The model's name.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "description": "The model folder written.",
        "type": "string"
      },
      "warnings": {
        "description": "What the export could not carry over as it is in the design.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "path",
      "format",
      "name",
      "files",
      "bodies",
      "decals",
      "warnings"
    ],
    "title": "SdfExportResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
