{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "model_import",
  "type": "reference",
  "url": "/mitcad/0.100.0/tools/model_import.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.100.0/tools/model_import.json)

Import a mesh or CAD file into the document, as File \> Import does (the model's import\_file): for example a user's STL of an existing part, to design a mating part around it. One base feature with a body per STEP part or solid, IGES solid or OBJ object, one mesh body for an STL file; glTF and 3MF files as their meshes; a STEP assembly as components; a .par or .psm file's exact bodies and an .asm assembly's components, its linked files taken from its own folder (import\_par). Give the file by path, or its bytes in data (base64, at most 4 MiB of file; a larger file by path) with filename, whose extension says the format (.step, .stp, .iges, .igs, .brep, .brp, .stl, .obj, .glb, .gltf, .3mf, .serp, .par, .psm, .asm). name, unit\_mm, wrap and annotations as import\_file takes them, not with .par, .psm and .asm. One undo step; undo takes the import out. Result: import\_file's (uid, name, bodies with uid, name and kind; component when wrapped), or import\_par's report. Designs with their history (.f3d, .ipt and the like) are not read here.

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document ` | ` string ` | Yes | Explicit document handle returned by document\_create or document\_open | minLength: ` 1 `; maxLength: ` 256 ` |
| ` annotations ` | ` boolean ` | No | STEP AP242: the file's annotations (dimensions with tolerances, datums, feature control frames, notes) come in on the bodies' faces and edges; false: the bodies only. The result's annotations says how many came in and what came in otherwise or not | default: ` true ` |
| ` data ` | ` string ` | No | Instead of path: the file's bytes in base64, at most 4 MiB of file (a larger file by path); needs filename | minLength: ` 1 `; maxLength: ` 6291456 ` |
| ` filename ` | ` string ` | No | With data: the file's name with its extension, which says its format, for example part.stl; the base feature's source and the undo step name it | minLength: ` 1 `; maxLength: ` 255 ` |
| ` name ` | ` string ` | No | The base feature's name; the file's name by default | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` path ` | ` string ` | No | The file within the configured workspace; instead of data. '..' is refused | minLength: ` 1 `; maxLength: ` 4096 ` |
| ` unit_mm ` | ` number ` | No | STL and OBJ: millimeters per file unit (25.4 for a file in inches) | default: ` 1 `; exclusiveMinimum: ` 0 ` |
| ` wrap ` | ` boolean ` | No | true: into a new component named after the file, placed in the active component; false: straight into the active component. Left out: true for STEP, IGES and BRep into a design with content, else false |  |


### Exact MCP inputSchema

```json
{
  "additionalProperties": false,
  "properties": {
    "annotations": {
      "default": true,
      "description": "STEP AP242: the file's annotations (dimensions with tolerances, datums, feature control frames, notes) come in on the bodies' faces and edges; false: the bodies only. The result's annotations says how many came in and what came in otherwise or not",
      "type": "boolean"
    },
    "data": {
      "description": "Instead of path: the file's bytes in base64, at most 4 MiB of file (a larger file by path); needs filename",
      "maxLength": 6291456,
      "minLength": 1,
      "type": "string"
    },
    "document": {
      "description": "Explicit document handle returned by document_create or document_open",
      "maxLength": 256,
      "minLength": 1,
      "type": "string"
    },
    "filename": {
      "description": "With data: the file's name with its extension, which says its format, for example part.stl; the base feature's source and the undo step name it",
      "maxLength": 255,
      "minLength": 1,
      "type": "string"
    },
    "name": {
      "description": "The base feature's name; the file's name by default",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "path": {
      "description": "The file within the configured workspace; instead of data. '..' is refused",
      "maxLength": 4096,
      "minLength": 1,
      "type": "string"
    },
    "unit_mm": {
      "default": 1,
      "description": "STL and OBJ: millimeters per file unit (25.4 for a file in inches)",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "wrap": {
      "description": "true: into a new component named after the file, placed in the active component; false: straight into the active component. Left out: true for STEP, IGES and BRep into a design with content, else false",
      "type": "boolean"
    }
  },
  "required": [
    "document"
  ],
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.
