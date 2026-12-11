{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "file.export",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/file.export.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/file.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/file.export.json)

## Input JSON Schema

Export bodies, or the whole design, to a file. \`format\` names the format; without it the path's extension does. STL, OBJ and 3MF take \`quality\` (and 3MF \`objects\`); URDF takes \`mesh\_prefix\`, \`effort\` and \`velocity\` and exports the whole assembly; SDF takes \`name\`, \`static\`, \`model\_uris\` and \`quality\` and writes a model folder; design JSON the complete document.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string \| null ` | Yes | The file to write. | default: ` null ` |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to export, by name. Default: every body. Design JSON and URDF export the complete design, so they refuse a list. |  |
| ` effort ` | ` number \| null ` | No | URDF only: each joint's effort limit, a positive number. Default: 1000. | default: ` null `; format: ` "double" ` |
| ` format ` | ` string \| null ` | No | The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, urdf, sdf or json, or a file name whose extension names it. Default: from the path's extension. | default: ` null ` |
| ` images ` | ` boolean \| null ` | No | URDF only: also write each picture shown on the model as a textured visual. Default: false. | default: ` null ` |
| ` lay_on_print_faces ` | ` boolean \| null ` | No | STL and 3MF only: true writes each body with a print face laid on it, as \`file.export\_stl\` has it; refused for the other formats. Default: false. Not read for URDF. | default: ` null ` |
| ` mesh_prefix ` | ` string \| null ` | No | URDF only: put before each mesh file name, such as \`package://robot/meshes/\`. Default: none. | default: ` null ` |
| ` model_uris ` | ` boolean \| null ` | No | SDF only: true names each file as \`model://\<name\>/\<file\>\`. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | SDF only: the model's name. Default: the folder's name. | default: ` null ` |
| ` objects ` | [` ObjectsParam `](#input-json-schema-type-objectsparam) \| ` null ` | No | What each object in a 3MF file holds. Default: body; \`component\` is refused for the other formats. Not read for URDF. |  |
| ` quality ` | [` MeshQualityParam `](#input-json-schema-type-meshqualityparam) \| ` null ` | No | How closely the mesh follows curved faces (STL, OBJ, 3MF and GLB). Default: standard. Not read for URDF. |  |
| ` static ` | ` boolean \| null ` | No | SDF only: true for scenery Gazebo never moves, false gives the link its mass. Default: true. | default: ` null ` |
| ` velocity ` | ` number \| null ` | No | URDF only: each joint's velocity limit, a positive number. Default: 10. | default: ` null `; format: ` "double" ` |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` objects `

- ` anyOf 1 ` — [` ObjectsParam `](#input-json-schema-type-objectsparam)
- ` anyOf 2 ` — ` null `

### Structure: ` quality `

- ` anyOf 1 ` — [` MeshQualityParam `](#input-json-schema-type-meshqualityparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type MeshQualityParam

` "standard" ` \| ` "fine" ` \| ` "finest" `

How closely an exported mesh follows curved faces.

- ` oneOf 1 ` — ` "standard" `: A chord tolerance of 2e-4 of each body's size.
- ` oneOf 2 ` — ` "fine" `: 5e-5 of each body's size.
- ` oneOf 3 ` — ` "finest" `: 1e-5 of each body's size.

#### Input JSON Schema type ObjectsParam

` "body" ` \| ` "component" `

What each 3MF object holds.

- ` oneOf 1 ` — ` "body" `: One object per body.
- ` oneOf 2 ` — ` "component" `: One object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts; other bodies stay objects of their own.

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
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
    "ObjectsParam": {
      "description": "What each 3MF object holds.",
      "oneOf": [
        {
          "const": "body",
          "description": "One object per body.",
          "type": "string"
        },
        {
          "const": "component",
          "description": "One object for each placed component with two or more bodies, with those bodies as its\nparts, so a slicer loads them as one object with parts; other bodies stay objects of their own.",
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
  "description": "Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort` and `velocity` and exports the whole assembly; SDF takes `name`,\n`static`, `model_uris` and `quality` and writes a model folder; design JSON the complete\ndocument.",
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
      "description": "The bodies to export, by name. Default: every body. Design JSON and URDF export the\ncomplete design, so they refuse a list."
    },
    "effort": {
      "default": null,
      "description": "URDF only: each joint's effort limit, a positive number. Default: 1000.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "format": {
      "default": null,
      "description": "The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, urdf, sdf or json, or a file name\nwhose extension names it. Default: from the path's extension.",
      "type": [
        "string",
        "null"
      ]
    },
    "images": {
      "default": null,
      "description": "URDF only: also write each picture shown on the model as a textured visual. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "lay_on_print_faces": {
      "default": null,
      "description": "STL and 3MF only: true writes each body with a print face laid on it, as\n`file.export_stl` has it; refused for the other formats. Default: false. Not read for URDF.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "mesh_prefix": {
      "default": null,
      "description": "URDF only: put before each mesh file name, such as `package://robot/meshes/`. Default: none.",
      "type": [
        "string",
        "null"
      ]
    },
    "model_uris": {
      "default": null,
      "description": "SDF only: true names each file as `model://<name>/<file>`. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "SDF only: the model's name. Default: the folder's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "objects": {
      "anyOf": [
        {
          "$ref": "#/$defs/ObjectsParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What each object in a 3MF file holds. Default: body; `component` is refused for the other\nformats. Not read for URDF."
    },
    "path": {
      "default": null,
      "description": "The file to write.",
      "type": [
        "string",
        "null"
      ]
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
      "description": "How closely the mesh follows curved faces (STL, OBJ, 3MF and GLB). Default: standard. Not read\nfor URDF."
    },
    "static": {
      "default": null,
      "description": "SDF only: true for scenery Gazebo never moves, false gives the link its mass. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "velocity": {
      "default": null,
      "description": "URDF only: each joint's velocity limit, a positive number. Default: 10.",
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
  "title": "ExportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.export\` returns: what the export command of the format returns.

- ` anyOf 1 ` — [` ExportResult `](#output-json-schema-type-exportresult): STL, OBJ, STEP, 3MF, GLB or design JSON.
- ` anyOf 2 ` — [` UrdfExportResult `](#output-json-schema-type-urdfexportresult): URDF.
- ` anyOf 3 ` — [` SdfExportResult `](#output-json-schema-type-sdfexportresult): A Gazebo model folder (SDF).

### Referenced types

#### Output JSON Schema type ExportResult

` object `

What \`file.export\_step\`, \`file.export\_stl\`, \`file.export\_3mf\` and \`file.export\_obj\` return.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | Its size in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | ` string ` | Yes | The format written: Step, StlBinary, ThreeMf or Obj (and for \`file.export\` and \`file.save\_mesh\` also StlAscii or ThreeMfTagged, and for \`file.export\` also Design and Glb). |  |
| ` path ` | ` string ` | Yes | The file written. |  |
| ` files ` | ` array ` of (` string `) | No | OBJ only: every file written, the material library first and the mesh file last. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` print_faces ` | ` array ` of (` string `) | No | With \`lay\_on\_print\_faces\` only: the bodies that were written laid on their print face. |  |
| ` skipped ` | ` array ` of (` string `) | No | Bodies that could not be meshed and were skipped in the export (#18780). |  |
| ` warnings ` | ` array ` of (` string `) | No | STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle or chord tolerance (and each edge whose sampling stopped off it), led by its body's name. With \`lay\_on\_print\_faces\`, also one for each body that has a print face but was written as it lies. |  |


#### Output JSON Schema type SdfExportResult

` object `

What \`file.export\_sdf\` returns.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many bodies and decals the model draws. | minimum: ` 0 `; format: ` "uint" ` |
| ` decals ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` files ` | ` array ` of (` string `) | Yes | Every file written, the meshes and images first, \`model.config\` and \`model.sdf\` last. |  |
| ` format ` | ` string ` | Yes | Always Sdf. |  |
| ` name ` | ` string ` | Yes | The model's name. |  |
| ` path ` | ` string ` | Yes | The model folder written. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the export could not carry over as it is in the design. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type UrdfExportResult

` object `

What \`file.export\_urdf\` returns.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` files ` | ` array ` of (` string `) | Yes | Every file written, the meshes first and the \`.urdf\` last. |  |
| ` format ` | ` string ` | Yes | Always Urdf. |  |
| ` joints ` | ` integer ` | Yes | How many joints the robot has. | minimum: ` 0 `; format: ` "uint" ` |
| ` links ` | ` integer ` | Yes | How many links the robot has. | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` string ` | Yes | The \`.urdf\` file written. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the export could not carry over as it is in the design. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ExportResult": {
      "description": "What `file.export_step`, `file.export_stl`, `file.export_3mf` and `file.export_obj` return.",
      "properties": {
        "bytes": {
          "description": "Its size in bytes.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "files": {
          "description": "OBJ only: every file written, the material library first and the mesh file last.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "format": {
          "description": "The format written: Step, StlBinary, ThreeMf or Obj (and for `file.export` and\n`file.save_mesh` also StlAscii or ThreeMfTagged, and for `file.export` also Design and Glb).",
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
          "description": "The file written.",
          "type": "string"
        },
        "print_faces": {
          "description": "With `lay_on_print_faces` only: the bodies that were written laid on their print face.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "skipped": {
          "description": "Bodies that could not be meshed and were skipped in the export (#18780).",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "warnings": {
          "description": "STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle\nor chord tolerance (and each edge whose sampling stopped off it), led by its body's name.\nWith `lay_on_print_faces`, also one for each body that has a print face but was written\nas it lies.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "bytes",
        "format"
      ],
      "type": "object"
    },
    "SdfExportResult": {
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
    },
    "UrdfExportResult": {
      "description": "What `file.export_urdf` returns.",
      "properties": {
        "files": {
          "description": "Every file written, the meshes first and the `.urdf` last.",
          "items": {
            "type": "string"
          },
          "type": "array"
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
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/ExportResult",
      "description": "STL, OBJ, STEP, 3MF, GLB or design JSON."
    },
    {
      "$ref": "#/$defs/UrdfExportResult",
      "description": "URDF."
    },
    {
      "$ref": "#/$defs/SdfExportResult",
      "description": "A Gazebo model folder (SDF)."
    }
  ],
  "description": "What `file.export` returns: what the export command of the format returns.",
  "title": "FileExportResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path; format?: stl|stla|obj|step|3mf|3mf-tagged|glb|urdf|sdf|json (default from extension; sdf: a Gazebo model folder, as file.export_sdf (the path is the folder, a `.sdf` ending dropped; name?, static?, model_uris?, quality?); docs/sdf.md; 3mf-tagged: 3MF whose triangles carry their B-rep face, at full precision, for meshing and analysis tools; docs/formats/3mf-face-tags.md; obj: the colours of the bodies go in a material library (`.mtl`) written next to the mesh file; glb: binary glTF in metres with Y up, each body placed and named, its colours, metallic and roughness as materials; a transparent body or face, or a body a render setup gives an image texture or optics, is refused; urdf: the whole assembly as a robot, with STL meshes written next to it; docs/urdf.md); bodies?: [names] (JSON and URDF export the complete design); urdf only: mesh_prefix? (before each mesh file name, e.g. package://robot/meshes/), effort? (default 1000), velocity? (default 10), images?: bool (default false; true: each shown canvas and decal is written as a textured quad, its image next to the URDF); quality?: standard|fine|finest (STL, OBJ, 3MF and GLB: how closely the mesh follows curved faces, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size; default standard); objects?: body|component (3MF only: one object per body, the default, or one object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts); lay_on_print_faces?: bool (STL and 3MF only, default false: each body with a print face (body.print_face) is written laid on it, as a slicer export lays it → print_faces: the bodies laid, warnings: each body that has a print face but was written as it lies)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export",
  "label": "Export",
  "panel": "",
  "params": "path; format?: stl|stla|obj|step|3mf|3mf-tagged|glb|urdf|sdf|json (default from extension; sdf: a Gazebo model folder, as file.export_sdf (the path is the folder, a `.sdf` ending dropped; name?, static?, model_uris?, quality?); docs/sdf.md; 3mf-tagged: 3MF whose triangles carry their B-rep face, at full precision, for meshing and analysis tools; docs/formats/3mf-face-tags.md; obj: the colours of the bodies go in a material library (`.mtl`) written next to the mesh file; glb: binary glTF in metres with Y up, each body placed and named, its colours, metallic and roughness as materials; a transparent body or face, or a body a render setup gives an image texture or optics, is refused; urdf: the whole assembly as a robot, with STL meshes written next to it; docs/urdf.md); bodies?: [names] (JSON and URDF export the complete design); urdf only: mesh_prefix? (before each mesh file name, e.g. package://robot/meshes/), effort? (default 1000), velocity? (default 10), images?: bool (default false; true: each shown canvas and decal is written as a textured quad, its image next to the URDF); quality?: standard|fine|finest (STL, OBJ, 3MF and GLB: how closely the mesh follows curved faces, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size; default standard); objects?: body|component (3MF only: one object per body, the default, or one object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts); lay_on_print_faces?: bool (STL and 3MF only, default false: each body with a print face (body.print_face) is written laid on it, as a slicer export lays it → print_faces: the bodies laid, warnings: each body that has a print face but was written as it lies)",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/file.export.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/file.export.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.49.0](../../0.49.0/commands/file.export.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/file.export.md) | metadata changed | input: modified, output: modified |
| 0.45.0 (current) | metadata changed | input: modified, output: modified |
| [0.43.0](../../0.43.0/commands/file.export.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.export.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
