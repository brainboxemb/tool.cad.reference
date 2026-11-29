{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-file.export.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/file.export.md)

[Current command](../commands/file.export.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/format/description ` | ` "The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, urdf or json, or a file name whose\nextension names it. Default: from the path's extension." ` | ` "The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, urdf, sdf or json, or a file name\nwhose extension names it. Default: from the path's extension." ` |
| ` /properties/images ` | **Not present** | ` {"default": null, "description": "URDF only: also write each picture shown on the model as a textured visual. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/model_uris ` | **Not present** | `` {"default": null, "description": "SDF only: true names each file as `model://<name>/<file>`. Default: false.", "type": ["boolean", "null"]} `` |
| ` /properties/name ` | **Not present** | ` {"default": null, "description": "SDF only: the model's name. Default: the folder's name.", "type": ["string", "null"]} ` |
| ` /properties/static ` | **Not present** | ` {"default": null, "description": "SDF only: true for scenery Gazebo never moves, false gives the link its mass. Default: true.", "type": ["boolean", "null"]} ` |

#### Value pair 1: ` /description `

**0.43.0**

```json
"Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort` and `velocity` and exports the whole assembly; design JSON the\ncomplete document."
```

**0.45.0**

```json
"Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort` and `velocity` and exports the whole assembly; SDF takes `name`,\n`static`, `model_uris` and `quality` and writes a model folder; design JSON the complete\ndocument."
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/ExportResult/properties/skipped ` | **Not present** | ` {"description": "Bodies that could not be meshed and were skipped in the export (#18780).", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ExportResult/properties/warnings/description ` | See value pair 2 | See value pair 2 |
| ` /$defs/SdfExportResult ` | See value pair 3 | See value pair 3 |
| ` /anyOf ` | ` [{"$ref": "#/$defs/ExportResult", "description": "STL, OBJ, STEP, 3MF, GLB or design JSON."}, {"$ref": "#/$defs/UrdfExportResult", "description": "URDF."}] ` | ` [{"$ref": "#/$defs/ExportResult", "description": "STL, OBJ, STEP, 3MF, GLB or design JSON."}, {"$ref": "#/$defs/UrdfExportResult", "description": "URDF."}, {"$ref": "#/$defs/SdfExportResult", "description": "A Gazebo model folder (SDF)."}] ` |

#### Value pair 2: ` /$defs/ExportResult/properties/warnings/description `

**0.43.0**

```json
"With `lay_on_print_faces` only: a warning for each body that has a print face but was\nwritten as it lies."
```

**0.45.0**

```json
"STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle\nor chord tolerance (and each edge whose sampling stopped off it), led by its body's name.\nWith `lay_on_print_faces`, also one for each body that has a print face but was written\nas it lies."
```

#### Value pair 3: ` /$defs/SdfExportResult `

**0.43.0**

Not present.

**0.45.0**

```json
{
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
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
