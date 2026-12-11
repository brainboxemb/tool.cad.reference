{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.53.0",
  "title": "file.export",
  "type": "reference",
  "url": "/solidcraft/0.53.0/commands/file.export.html"
}

[Registry JSON](../../../../solidcraft/0.53.0/commands/file.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.53.0/describe/file.export.json)

## Input JSON Schema

Export bodies, or the whole design, to a file. \`format\` names the format; without it the path's extension does. STL, OBJ and 3MF take \`quality\` or \`chord\` (and 3MF \`objects\`); URDF takes \`mesh\_prefix\`, \`effort\`, \`velocity\`, \`mimic\`, \`place\_meshes\`, \`images\`, \`quality\` and \`chord\` and, as MJCF does, exports the whole assembly; SDF takes \`name\`, \`static\`, \`model\_uris\`, \`quality\` and \`chord\` and writes a model folder; design JSON the complete document.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string \| null ` | Yes | The file to write. A multi-file plugin writes a zip for a .zip ending, otherwise a folder. | default: ` null ` |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to export, by name. Default: every body. Design JSON, URDF and MJCF export the complete design, so they refuse a list. |  |
| ` chord ` | ` number \| null ` | No | Instead of \`quality\`, for the same formats: one chord tolerance for every body, in mm, from 0.001 to 1000. Refused with \`quality\`. Default: none, \`quality\` decides. | default: ` null `; minimum: ` 0.001 `; maximum: ` 1000.0 ` |
| ` effort ` | ` number \| null ` | No | URDF only: each joint's effort limit, a positive number. Default: 1000. | default: ` null `; format: ` "double" ` |
| ` exact_brep ` | ` boolean \| null ` | No | OpenUSD only: write each body's exact shape (B-rep) beside its mesh. Default: from \`purpose\` (true for interchange, false for distribution). | default: ` null ` |
| ` format ` | ` string \| null ` | No | The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, usd, 3dm, urdf, mjcf, sdf or json, or a file name whose extension names it (a \`.xml\` path alone is not MJCF), or an installed exporter plugin as \`plugin\_id.entry\` (\`plugin.list\`'s \`exporters\`). Default: from the path's extension; an extension SolidCraft does not write goes to the exporter plugin that claims it. | default: ` null ` |
| ` hierarchy ` | ` boolean \| null ` | No | GLB only: true writes each component occurrence as a node named after it, holding its part's bodies in the part's frame, so a viewer can move each part on its own; false writes every body directly under the root in world coordinates, named as the model names it (as SolidCraft 0.40 did). Default: true. Not read for the other formats. | default: ` null ` |
| ` images ` | ` boolean \| null ` | No | URDF and OpenUSD only: also write each picture shown on the model as a textured visual (OpenUSD: in a \`.usdz\` package). Default: false. | default: ` null ` |
| ` lay_on_print_faces ` | ` boolean \| null ` | No | STL and 3MF only: true writes each body with a print face laid on it, as \`file.export\_stl\` has it; refused for the other formats. Default: false. Not read for URDF. | default: ` null ` |
| ` mesh_prefix ` | ` string \| null ` | No | URDF only: put before each mesh file name, such as \`package://robot/meshes/\`. Default: none. | default: ` null ` |
| ` mimic ` | ` boolean \| null ` | No | URDF only: write motion links as \`\<mimic\>\`. Default: false, each joint free. | default: ` null ` |
| ` model_uris ` | ` boolean \| null ` | No | SDF only: true names each file as \`model://\<name\>/\<file\>\`. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | SDF only: the model's name. Default: the folder's name. | default: ` null ` |
| ` objects ` | [` ObjectsParam `](#input-json-schema-type-objectsparam) \| ` null ` | No | What each object in a 3MF file holds. Default: body; \`component\` is refused for the other formats. Not read for URDF. |  |
| ` options ` | ` object \| null ` | No | An exporter plugin's options, as its slot declares them. Refused for SolidCraft's own formats. Default: the slot's defaults. | default: ` null ` |
| ` overwrite ` | ` boolean \| null ` | No | Multi-file plugin folder output only: allow replacement of existing files (default false). | default: ` null ` |
| ` physics ` | ` boolean \| null ` | No | OpenUSD only: also write the joints, the grounded placements and each component's mass as OpenUSD physics, for a simulator. Default: false. | default: ` null ` |
| ` place_meshes ` | ` boolean \| null ` | No | URDF only: write the meshes where \`mesh\_prefix\` points, making the folder. Default: false, next to the \`.urdf\` whatever the prefix says. | default: ` null ` |
| ` purpose ` | [` UsdPurpose `](#input-json-schema-type-usdpurpose) \| ` null ` | No | OpenUSD only: what the file is for. \`interchange\` (for another CAD program: each body's exact shape beside its mesh) or \`distribution\` (for a viewer or a game engine: meshes only, with the pictures shown on the model). \`exact\_brep\` and \`images\` override it. Default: interchange. |  |
| ` quality ` | [` MeshQualityParam `](#input-json-schema-type-meshqualityparam) \| ` null ` | No | How closely the mesh follows curved faces (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and SDF). Default: standard. |  |
| ` render_setup ` | ` string \| null ` | No | OpenUSD only: the saved render setup whose image textures a \`.usdz\` package holds. Default: none, each body written with its look. | default: ` null ` |
| ` solids ` | [` SolidsParam `](#input-json-schema-type-solidsparam) \| ` null ` | No | ASCII STL (\`stla\`) only: \`face\` writes one named solid for each B-rep face, as \`file.export\_stl\` has it; refused for the other formats. Default: body. |  |
| ` static ` | ` boolean \| null ` | No | SDF only: true for scenery Gazebo never moves, false gives the link its mass. Default: true. | default: ` null ` |
| ` velocity ` | ` number \| null ` | No | URDF only: each joint's velocity limit, a positive number. Default: 10. | default: ` null `; format: ` "double" ` |
| ` writer ` | [` ExportWriter `](#input-json-schema-type-exportwriter) \| ` null ` | No | STEP and IGES only: which program writes the file. Default: solidcraft, SolidCraft's own writers; cadmpeg writes it from the design through cadmpeg's neutral model (STEP AP242 with the components, IGES 5.3 with each body where the design shows it), with warnings for what it leaves out. Refused for the other formats. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` objects `

- ` anyOf 1 ` — [` ObjectsParam `](#input-json-schema-type-objectsparam)
- ` anyOf 2 ` — ` null `

### Structure: ` purpose `

- ` anyOf 1 ` — [` UsdPurpose `](#input-json-schema-type-usdpurpose)
- ` anyOf 2 ` — ` null `

### Structure: ` quality `

- ` anyOf 1 ` — [` MeshQualityParam `](#input-json-schema-type-meshqualityparam)
- ` anyOf 2 ` — ` null `

### Structure: ` solids `

- ` anyOf 1 ` — [` SolidsParam `](#input-json-schema-type-solidsparam)
- ` anyOf 2 ` — ` null `

### Structure: ` writer `

- ` anyOf 1 ` — [` ExportWriter `](#input-json-schema-type-exportwriter)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ExportWriter

` "solidcraft" ` \| ` "cadmpeg" `

Which program writes a STEP or IGES file.

- ` oneOf 1 ` — ` "solidcraft" `: SolidCraft's own STEP and IGES writers (the default).
- ` oneOf 2 ` — ` "cadmpeg" `: cadmpeg's, from the design written into its neutral model.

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

#### Input JSON Schema type SolidsParam

` "body" ` \| ` "face" `

What \`solids\` splits an STL export into.

- ` oneOf 1 ` — ` "body" `: One solid for the file, as always.
- ` oneOf 2 ` — ` "face" `: One named solid for each B-rep face (ASCII STL only).

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type UsdPurpose

` "interchange" ` \| ` "distribution" `

What an OpenUSD file is for: the defaults of what it holds.

- ` oneOf 1 ` — ` "interchange" `: For another CAD program: each body's exact shape beside its mesh (the default).
- ` oneOf 2 ` — ` "distribution" `: For a viewer, a game engine or a store: meshes only, with the pictures shown on the model.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ExportWriter": {
      "description": "Which program writes a STEP or IGES file.",
      "oneOf": [
        {
          "const": "solidcraft",
          "description": "SolidCraft's own STEP and IGES writers (the default).",
          "type": "string"
        },
        {
          "const": "cadmpeg",
          "description": "cadmpeg's, from the design written into its neutral model.",
          "type": "string"
        }
      ]
    },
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
    "SolidsParam": {
      "description": "What `solids` splits an STL export into.",
      "oneOf": [
        {
          "const": "body",
          "description": "One solid for the file, as always.",
          "type": "string"
        },
        {
          "const": "face",
          "description": "One named solid for each B-rep face (ASCII STL only).",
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
    },
    "UsdPurpose": {
      "description": "What an OpenUSD file is for: the defaults of what it holds.",
      "oneOf": [
        {
          "const": "interchange",
          "description": "For another CAD program: each body's exact shape beside its mesh (the default).",
          "type": "string"
        },
        {
          "const": "distribution",
          "description": "For a viewer, a game engine or a store: meshes only, with the pictures shown on the model.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` or `chord` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort`, `velocity`, `mimic`, `place_meshes`, `images`, `quality` and `chord` and, as MJCF does, exports the whole\nassembly; SDF takes `name`, `static`, `model_uris`, `quality` and `chord` and writes a model folder;\ndesign JSON the complete document.",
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
      "description": "The bodies to export, by name. Default: every body. Design JSON, URDF and MJCF export the\ncomplete design, so they refuse a list."
    },
    "chord": {
      "default": null,
      "description": "Instead of `quality`, for the same formats: one chord tolerance for every body, in mm,\nfrom 0.001 to 1000. Refused with `quality`. Default: none, `quality` decides.",
      "maximum": 1000.0,
      "minimum": 0.001,
      "type": [
        "number",
        "null"
      ]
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
    "exact_brep": {
      "default": null,
      "description": "OpenUSD only: write each body's exact shape (B-rep) beside its mesh. Default: from\n`purpose` (true for interchange, false for distribution).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "format": {
      "default": null,
      "description": "The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, usd, 3dm, urdf, mjcf, sdf or json,\nor a file name whose extension names it (a `.xml` path alone is not MJCF), or an installed\nexporter plugin as `plugin_id.entry` (`plugin.list`'s `exporters`). Default: from the path's\nextension; an extension SolidCraft does not write goes to the exporter plugin that claims it.",
      "type": [
        "string",
        "null"
      ]
    },
    "hierarchy": {
      "default": null,
      "description": "GLB only: true writes each component occurrence as a node named after it, holding its\npart's bodies in the part's frame, so a viewer can move each part on its own; false writes\nevery body directly under the root in world coordinates, named as the model names it (as\nSolidCraft 0.40 did). Default: true. Not read for the other formats.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "images": {
      "default": null,
      "description": "URDF and OpenUSD only: also write each picture shown on the model as a textured visual\n(OpenUSD: in a `.usdz` package). Default: false.",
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
    "mimic": {
      "default": null,
      "description": "URDF only: write motion links as `<mimic>`. Default: false, each joint free.",
      "type": [
        "boolean",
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
    "options": {
      "additionalProperties": true,
      "default": null,
      "description": "An exporter plugin's options, as its slot declares them. Refused for SolidCraft's own\nformats. Default: the slot's defaults.",
      "type": [
        "object",
        "null"
      ]
    },
    "overwrite": {
      "default": null,
      "description": "Multi-file plugin folder output only: allow replacement of existing files (default false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "default": null,
      "description": "The file to write. A multi-file plugin writes a zip for a .zip ending, otherwise a folder.",
      "type": [
        "string",
        "null"
      ]
    },
    "physics": {
      "default": null,
      "description": "OpenUSD only: also write the joints, the grounded placements and each component's mass as\nOpenUSD physics, for a simulator. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "place_meshes": {
      "default": null,
      "description": "URDF only: write the meshes where `mesh_prefix` points, making the folder. Default: false,\nnext to the `.urdf` whatever the prefix says.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "purpose": {
      "anyOf": [
        {
          "$ref": "#/$defs/UsdPurpose"
        },
        {
          "type": "null"
        }
      ],
      "description": "OpenUSD only: what the file is for. `interchange` (for another CAD program: each body's\nexact shape beside its mesh) or `distribution` (for a viewer or a game engine: meshes only,\nwith the pictures shown on the model). `exact_brep` and `images` override it. Default:\ninterchange."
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
      "description": "How closely the mesh follows curved faces (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and\nSDF). Default: standard."
    },
    "render_setup": {
      "default": null,
      "description": "OpenUSD only: the saved render setup whose image textures a `.usdz` package holds.\nDefault: none, each body written with its look.",
      "type": [
        "string",
        "null"
      ]
    },
    "solids": {
      "anyOf": [
        {
          "$ref": "#/$defs/SolidsParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "ASCII STL (`stla`) only: `face` writes one named solid for each B-rep face, as\n`file.export_stl` has it; refused for the other formats. Default: body."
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
    },
    "writer": {
      "anyOf": [
        {
          "$ref": "#/$defs/ExportWriter"
        },
        {
          "type": "null"
        }
      ],
      "description": "STEP and IGES only: which program writes the file. Default: solidcraft, SolidCraft's own\nwriters; cadmpeg writes it from the design through cadmpeg's neutral model (STEP AP242 with\nthe components, IGES 5.3 with each body where the design shows it), with warnings for what\nit leaves out. Refused for the other formats."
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
- ` anyOf 3 ` — [` ExportedFile `](#output-json-schema-type-exportedfile): A format an exporter plugin writes.
- ` anyOf 4 ` — [` MjcfExportResult `](#output-json-schema-type-mjcfexportresult): MJCF.
- ` anyOf 5 ` — [` SdfExportResult `](#output-json-schema-type-sdfexportresult): A Gazebo model folder (SDF).

### Referenced types

#### Output JSON Schema type ExportResult

` object `

What \`file.export\_step\`, \`file.export\_stl\`, \`file.export\_3mf\` and \`file.export\_obj\` return.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | Its size in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | ` string ` | Yes | The format written: Step, StlBinary, ThreeMf or Obj (and for \`file.export\` and \`file.save\_mesh\` also StlAscii or ThreeMfTagged, and for \`file.export\` also Design, Glb, Usd and Rhino). |  |
| ` path ` | ` string ` | Yes | The file written. |  |
| ` files ` | ` array ` of (` string `) | No | OBJ only: every file written, the material library first and the mesh file last. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` print_faces ` | ` array ` of (` string `) | No | With \`lay\_on\_print\_faces\` only: the bodies that were written laid on their print face. |  |
| ` skipped ` | ` array ` of (` string `) | No | Bodies that could not be meshed and were skipped in the export (#18780). |  |
| ` warnings ` | ` array ` of (` string `) | No | STL, OBJ and 3MF: a warning for each face the mesh path left short of its smallest angle or chord tolerance (and each edge whose sampling stopped off it), led by its body's name. With \`lay\_on\_print\_faces\`, also one for each body that has a print face but was written as it lies. |  |


#### Output JSON Schema type ExportedFile

` object `

What an exporter plugin wrote: \`file.export\` with a format an exporter plugin writes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | The returned buffer size in bytes (the zip size for multiple files). | minimum: ` 0 `; format: ` "uint" ` |
| ` files ` | ` array ` of (` string `) | Yes | Every file written: the zip target itself, or the paths inside the destination folder. |  |
| ` format ` | ` string ` | Yes | The exporter that wrote it, as \`plugin\_id.entry\`. |  |
| ` path ` | ` string ` | Yes | The file or destination folder written. |  |
| ` plugin ` | ` string ` | Yes | That exporter plugin's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` warnings ` | ` array ` of (` string `) | No | The slot asks for the design's plugin data, which no export passes yet: a note saying so. |  |


#### Output JSON Schema type MjcfExportResult

` object `

What \`file.export\_mjcf\` returns.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many bodies (not counting the world), joints and equality constraints the model has. | minimum: ` 0 `; format: ` "uint" ` |
| ` equalities ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` files ` | ` array ` of (` string `) | Yes | Every file written, the meshes first and the \`.xml\` last. |  |
| ` format ` | ` string ` | Yes | Always Mjcf. |  |
| ` joints ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` string ` | Yes | The \`.xml\` file written. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the export could not carry over as it is in the design. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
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
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "The format written: Step, StlBinary, ThreeMf or Obj (and for `file.export` and\n`file.save_mesh` also StlAscii or ThreeMfTagged, and for `file.export` also Design, Glb, Usd\nand Rhino).",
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
    "ExportedFile": {
      "description": "What an exporter plugin wrote: `file.export` with a format an exporter plugin writes.",
      "properties": {
        "bytes": {
          "description": "The returned buffer size in bytes (the zip size for multiple files).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "files": {
          "description": "Every file written: the zip target itself, or the paths inside the destination folder.",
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
          "description": "The exporter that wrote it, as `plugin_id.entry`.",
          "type": "string"
        },
        "param_warnings": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The file or destination folder written.",
          "type": "string"
        },
        "plugin": {
          "description": "That exporter plugin's name.",
          "type": "string"
        },
        "warnings": {
          "description": "The slot asks for the design's plugin data, which no export passes yet: a note saying so.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "files",
        "path",
        "bytes",
        "format",
        "plugin"
      ],
      "type": "object"
    },
    "MjcfExportResult": {
      "description": "What `file.export_mjcf` returns.",
      "properties": {
        "bodies": {
          "description": "How many bodies (not counting the world), joints and equality constraints the model has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "equalities": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "files": {
          "description": "Every file written, the meshes first and the `.xml` last.",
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
          "description": "Always Mjcf.",
          "type": "string"
        },
        "joints": {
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
          "description": "The `.xml` file written.",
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
        "bodies",
        "joints",
        "equalities",
        "warnings"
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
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
      "$ref": "#/$defs/ExportedFile",
      "description": "A format an exporter plugin writes."
    },
    {
      "$ref": "#/$defs/MjcfExportResult",
      "description": "MJCF."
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
path; format?: stl|stla|obj|step|3mf|3mf-tagged|glb|usd|3dm|urdf|mjcf|sdf|json, or plugin_id.entry for an installed exporter plugin (plugin.list exporters), which writes the whole design with options?: the slot's declared options (output files: a .zip path keeps the archive, otherwise path is a folder; overwrite?: bool, default false, permits replacing files in that folder; reply files lists written paths; default from extension; an extension SolidCraft doesn't write goes to the exporter plugin that claims it; mjcf: the whole assembly as a MuJoCo model, as file.export_mjcf, named by format (a `.xml` path alone is not MJCF); sdf: a Gazebo model folder, as file.export_sdf (the path is the folder, a `.sdf` ending dropped; name?, static?, model_uris?, quality?); docs/sdf.md; 3mf-tagged: 3MF whose triangles carry their B-rep face, at full precision, for meshing and analysis tools; docs/formats/3mf-face-tags.md; obj: the colours of the bodies go in a material library (`.mtl`) written next to the mesh file; glb: binary glTF in metres with Y up, each body placed and named, its colours, metallic, roughness and opacity as materials (a look that is not opaque is alpha blended), and the Glass a render setup gives a body as glTF transmission; Glass with subsurface scattering, Glass two setups give a body differently, or a body a render setup gives an image texture, is refused; urdf: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; docs/urdf.md; 3dm: Rhino 8, written by cadmpeg: each body where the design shows it (no components), named and in its colour, as its exact shape when every face is planar and every edge straight, else as its mesh, with warnings for what the file leaves out; fcstd is refused, as cadmpeg cannot write a new FreeCAD file yet); bodies?: [names] (JSON, URDF and MJCF export the complete design); writer?: solidcraft|cadmpeg (STEP and IGES only, refused for the other formats; default solidcraft: SolidCraft's own writers; cadmpeg: written from the design by cadmpeg, STEP AP242 with the components and colours but no solid names, IGES 5.3 with each body where the design shows it, named and coloured; warnings say what the file leaves out); urdf only: mesh_prefix? (before each mesh file name, e.g. package://robot/meshes/), place_meshes? (default false: the meshes next to the .urdf whatever mesh_prefix says; true: written where mesh_prefix points, its folder made), effort? (default 1000), velocity? (default 10), mimic? (default false; true: motion links as <mimic>), images?: bool (URDF and OpenUSD, default false, true for OpenUSD with purpose: distribution; true: each shown canvas and decal is written as a textured quad, its image next to the URDF or, for OpenUSD, in the .usdz package, a .usda or .usdc file leaving them out with a warning; an OpenUSD export of chosen bodies writes none, with a warning); quality?: standard|fine|finest (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and SDF: how closely the mesh follows curved faces, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size; default standard); chord?: mm, 0.001 to 1000 (instead of quality, for the same formats: one chord tolerance for every body; coarser gives fewer triangles); objects?: body|component (3MF only: one object per body, the default, or one object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts); lay_on_print_faces?: bool (STL and 3MF only, default false: each body with a print face (body.print_face) is written laid on it, as a slicer export lays it → print_faces: the bodies laid, warnings: each body that has a print face but was written as it lies); solids?: body|face (ASCII STL, format stla only, default body: face writes one `solid <name>` block per B-rep face, named by the face's persistent name, for CFD meshers; docs/formats/stl-face-solids.md); physics?: bool (OpenUSD only, default false: true also writes the joints, gears and racks as PhysX couplings of their joints, the grounded placements, each placement as a rigid body and each component's mass as OpenUSD physics, for a simulator, for the whole design with its components only, else none with a warning; a jointed placement moved without capturing the move is written where its joints place it, with a warning); render_setup?: name (OpenUSD only, default none: the saved render setup whose image textures (base colour, roughness, metallic, and a normal map the file can show as the renderer does) a .usdz package holds on each body's mesh; a .usda or .usdc file is written without them, with a warning; and the optics it gives bodies, written as glass in every encoding: the index of refraction, and full transmission on the MaterialX OpenPBR shader); purpose?: interchange|distribution (OpenUSD only, default interchange: each body's exact shape beside its mesh, for another CAD program; distribution: meshes only, with the pictures shown on the model, for a viewer or a game engine); exact_brep?: bool (OpenUSD only, default true for interchange, false for distribution: each body's exact shape beside its mesh); a given images or exact_brep overrides the purpose's default
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export",
  "label": "Export",
  "panel": "",
  "params": "path; format?: stl|stla|obj|step|3mf|3mf-tagged|glb|usd|3dm|urdf|mjcf|sdf|json, or plugin_id.entry for an installed exporter plugin (plugin.list exporters), which writes the whole design with options?: the slot's declared options (output files: a .zip path keeps the archive, otherwise path is a folder; overwrite?: bool, default false, permits replacing files in that folder; reply files lists written paths; default from extension; an extension SolidCraft doesn't write goes to the exporter plugin that claims it; mjcf: the whole assembly as a MuJoCo model, as file.export_mjcf, named by format (a `.xml` path alone is not MJCF); sdf: a Gazebo model folder, as file.export_sdf (the path is the folder, a `.sdf` ending dropped; name?, static?, model_uris?, quality?); docs/sdf.md; 3mf-tagged: 3MF whose triangles carry their B-rep face, at full precision, for meshing and analysis tools; docs/formats/3mf-face-tags.md; obj: the colours of the bodies go in a material library (`.mtl`) written next to the mesh file; glb: binary glTF in metres with Y up, each body placed and named, its colours, metallic, roughness and opacity as materials (a look that is not opaque is alpha blended), and the Glass a render setup gives a body as glTF transmission; Glass with subsurface scattering, Glass two setups give a body differently, or a body a render setup gives an image texture, is refused; urdf: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; docs/urdf.md; 3dm: Rhino 8, written by cadmpeg: each body where the design shows it (no components), named and in its colour, as its exact shape when every face is planar and every edge straight, else as its mesh, with warnings for what the file leaves out; fcstd is refused, as cadmpeg cannot write a new FreeCAD file yet); bodies?: [names] (JSON, URDF and MJCF export the complete design); writer?: solidcraft|cadmpeg (STEP and IGES only, refused for the other formats; default solidcraft: SolidCraft's own writers; cadmpeg: written from the design by cadmpeg, STEP AP242 with the components and colours but no solid names, IGES 5.3 with each body where the design shows it, named and coloured; warnings say what the file leaves out); urdf only: mesh_prefix? (before each mesh file name, e.g. package://robot/meshes/), place_meshes? (default false: the meshes next to the .urdf whatever mesh_prefix says; true: written where mesh_prefix points, its folder made), effort? (default 1000), velocity? (default 10), mimic? (default false; true: motion links as <mimic>), images?: bool (URDF and OpenUSD, default false, true for OpenUSD with purpose: distribution; true: each shown canvas and decal is written as a textured quad, its image next to the URDF or, for OpenUSD, in the .usdz package, a .usda or .usdc file leaving them out with a warning; an OpenUSD export of chosen bodies writes none, with a warning); quality?: standard|fine|finest (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and SDF: how closely the mesh follows curved faces, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size; default standard); chord?: mm, 0.001 to 1000 (instead of quality, for the same formats: one chord tolerance for every body; coarser gives fewer triangles); objects?: body|component (3MF only: one object per body, the default, or one object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts); lay_on_print_faces?: bool (STL and 3MF only, default false: each body with a print face (body.print_face) is written laid on it, as a slicer export lays it → print_faces: the bodies laid, warnings: each body that has a print face but was written as it lies); solids?: body|face (ASCII STL, format stla only, default body: face writes one `solid <name>` block per B-rep face, named by the face's persistent name, for CFD meshers; docs/formats/stl-face-solids.md); physics?: bool (OpenUSD only, default false: true also writes the joints, gears and racks as PhysX couplings of their joints, the grounded placements, each placement as a rigid body and each component's mass as OpenUSD physics, for a simulator, for the whole design with its components only, else none with a warning; a jointed placement moved without capturing the move is written where its joints place it, with a warning); render_setup?: name (OpenUSD only, default none: the saved render setup whose image textures (base colour, roughness, metallic, and a normal map the file can show as the renderer does) a .usdz package holds on each body's mesh; a .usda or .usdc file is written without them, with a warning; and the optics it gives bodies, written as glass in every encoding: the index of refraction, and full transmission on the MaterialX OpenPBR shader); purpose?: interchange|distribution (OpenUSD only, default interchange: each body's exact shape beside its mesh, for another CAD program; distribution: meshes only, with the pictures shown on the model, for a viewer or a game engine); exact_brep?: bool (OpenUSD only, default true for interchange, false for distribution: each body's exact shape beside its mesh); a given images or exact_brep overrides the purpose's default",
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
| 0.53.0 (current) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.49.0](../../0.49.0/commands/file.export.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.43.0](../../0.43.0/commands/file.export.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.export.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
