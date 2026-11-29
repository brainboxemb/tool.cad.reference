{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "file.export_urdf_options — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-file.export_urdf_options.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/file.export_urdf_options.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Export the whole assembly as a robot description (URDF), with an STL mesh for each link\nwritten next to it (docs/urdf.md).",
    "properties": {
      "effort": {
        "default": null,
        "description": "The effort limit of joints with none saved (`joint.dynamics`), a positive number. Default: 1000.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "images": {
        "default": null,
        "description": "Also write each picture shown on the model (Canvas or Decal) as a textured COLLADA quad\nand its image, in one more `<visual>` of its part's link. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "mesh_prefix": {
        "default": null,
        "description": "Put before each mesh file name in the URDF, such as `meshes/` or\n`package://robot/meshes/`; a folder in it is where the meshes are written, made if missing.\nDefault: none.",
        "type": [
          "string",
          "null"
        ]
      },
      "mimic": {
        "default": null,
        "description": "Write motion links as `<mimic>`. Default: false (each joint free).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "path": {
        "description": "The `.urdf` file to write; the meshes go in its folder unless `mesh_prefix` names another.",
        "type": "string"
      },
      "place_meshes": {
        "default": null,
        "description": "Write the meshes where `mesh_prefix` points, making its folder if missing; false keeps\nevery mesh next to the `.urdf` whatever the prefix says. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "velocity": {
        "default": null,
        "description": "The velocity limit of joints with none saved (`joint.dynamics`), a positive number. Default: 10.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "path"
    ],
    "title": "ExportUrdfParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `file.export_urdf` returns.",
    "properties": {
      "files": {
        "description": "Every file written, the meshes first and the `.urdf` last.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "format": {
        "description": "Always Urdf.",
        "type": "string"
      },
      "joints": {
        "description": "How many joints the robot has.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "links": {
        "description": "How many links the robot has.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "description": "The `.urdf` file written.",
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
      "files",
      "links",
      "joints",
      "warnings"
    ],
    "title": "UrdfExportResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
