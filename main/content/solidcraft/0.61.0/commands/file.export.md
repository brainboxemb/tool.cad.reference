{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "file.export",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/file.export.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/file.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/file.export.json)

## Input JSON Schema

Export bodies, or the whole design, to a file. \`format\` names the format; without it the path's extension does. STL, OBJ and 3MF take \`quality\` or \`chord\` (and 3MF \`objects\`); URDF takes \`mesh\_prefix\`, \`effort\`, \`velocity\`, \`mimic\`, \`place\_meshes\`, \`images\`, \`quality\` and \`chord\` and, as MJCF does, exports the whole assembly; SDF takes \`name\`, \`static\`, \`model\_uris\`, \`quality\` and \`chord\` and writes a model folder; URDF, MJCF and SDF also take \`expand\_linked\` (the linked designs' own links and joints) and \`pose\` (\`current\` or \`reference\`), and SDF \`kinematics\` (every link and joint instead of one link); with any of them the reply carries \`report\`; design JSON the complete document.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string \| null ` | Yes | The file to write. A multi-file plugin writes a zip for a .zip ending, otherwise a folder. | default: ` null ` |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to export, by name. Default: every body. Design JSON, URDF and MJCF export the complete design, so they refuse a list. |  |
| ` chord ` | ` number \| null ` | No | Instead of \`quality\`, for the same formats: one chord tolerance for every body, in mm, from 0.001 to 1000. Refused with \`quality\`. Default: none, \`quality\` decides. | default: ` null `; minimum: ` 0.001 `; maximum: ` 1000.0 ` |
| ` effort ` | ` number \| null ` | No | URDF only: each joint's effort limit, a positive number. Default: 1000. | default: ` null `; format: ` "double" ` |
| ` exact_brep ` | ` boolean \| null ` | No | OpenUSD only: write each body's exact shape (B-rep) beside its mesh. Default: from \`purpose\` (true for interchange, false for distribution). | default: ` null ` |
| ` expand_linked ` | ` boolean \| null ` | No | URDF, MJCF and SDF only: read the designs linked components name and put their links, joints, motion links, joint dynamics and physical overrides into the robot, in place of one welded block each (SDF: implies \`kinematics\`). Default: false. | default: ` null ` |
| ` flat_faces ` | [` FlatFacesParam `](#input-json-schema-type-flatfacesparam) \| ` null ` | No | STL, 3MF and OBJ only: how the faces on a plane are meshed, shaped (as every curved face) or compact (from the face's boundary alone; a box is 12 triangles); refused for the other formats. Default: shaped. |  |
| ` format ` | ` string \| null ` | No | The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, usd, 3dm, urdf, mjcf, sdf or json, or a file name whose extension names it (a \`.xml\` path alone is not MJCF), or an installed exporter plugin as \`plugin\_id.entry\` (\`plugin.list\`'s \`exporters\`). Default: from the path's extension; an extension SolidCraft does not write goes to the exporter plugin that claims it. | default: ` null ` |
| ` gravity ` | ` boolean \| null ` | No | SDF only: false writes \`\<gravity\>false\</gravity\>\` on every link. Default: true. | default: ` null ` |
| ` hierarchy ` | ` boolean \| null ` | No | GLB only: true writes each component occurrence as a node named after it, holding its part's bodies in the part's frame, so a viewer can move each part on its own; false writes every body directly under the root in world coordinates, named as the model names it (as SolidCraft 0.40 did). Default: true. Not read for the other formats. | default: ` null ` |
| ` images ` | ` boolean \| null ` | No | URDF and OpenUSD only: also write each picture shown on the model as a textured visual (OpenUSD: in a \`.usdz\` package). Default: false. | default: ` null ` |
| ` kinematics ` | ` boolean \| null ` | No | SDF only: write every link and joint of the assembly, not the one link the bodies make. Default: false. | default: ` null ` |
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
| ` pose ` | [` RobotPose `](#input-json-schema-type-robotpose) \| ` null ` | No | URDF, MJCF and SDF only: the joint values the file is written at, \`current\` or \`reference\` (every joint at its zero, moved into its limits). Default: current. |  |
| ` purpose ` | [` UsdPurpose `](#input-json-schema-type-usdpurpose) \| ` null ` | No | OpenUSD only: what the file is for. \`interchange\` (for another CAD program: each body's exact shape beside its mesh) or \`distribution\` (for a viewer or a game engine: meshes only, with the pictures shown on the model). \`exact\_brep\` and \`images\` override it. Default: interchange. |  |
| ` quality ` | [` MeshQualityParam `](#input-json-schema-type-meshqualityparam) \| ` null ` | No | How closely the mesh follows curved faces (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and SDF). Default: standard. |  |
| ` render_setup ` | ` string \| null ` | No | OpenUSD only: the saved render setup whose image textures a \`.usdz\` package holds. Default: none, each body written with its look. | default: ` null ` |
| ` solids ` | [` SolidsParam `](#input-json-schema-type-solidsparam) \| ` null ` | No | ASCII STL (\`stla\`) only: \`face\` writes one named solid for each B-rep face, as \`file.export\_stl\` has it; refused for the other formats. Default: body. |  |
| ` stamp ` | ` boolean \| null ` | No | STEP (SolidCraft's own writer) only: add the design's provenance stamp to the header's FILE\_DESCRIPTION, for \`file.verify\_export\`. Default: false, the header as before; refused for the other formats. | default: ` null ` |
| ` static ` | ` boolean \| null ` | No | SDF only: true for scenery Gazebo never moves, false gives the link its mass. Default: true. | default: ` null ` |
| ` velocity ` | ` number \| null ` | No | URDF only: each joint's velocity limit, a positive number. Default: 10. | default: ` null `; format: ` "double" ` |
| ` writer ` | [` ExportWriter `](#input-json-schema-type-exportwriter) \| ` null ` | No | STEP and IGES only: which program writes the file. Default: solidcraft, SolidCraft's own writers; cadmpeg writes it from the design through cadmpeg's neutral model (STEP AP242 with the components, IGES 5.3 with each body where the design shows it), with warnings for what it leaves out. Refused for the other formats. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` flat_faces `

- ` anyOf 1 ` — [` FlatFacesParam `](#input-json-schema-type-flatfacesparam)
- ` anyOf 2 ` — ` null `

### Structure: ` objects `

- ` anyOf 1 ` — [` ObjectsParam `](#input-json-schema-type-objectsparam)
- ` anyOf 2 ` — ` null `

### Structure: ` pose `

- ` anyOf 1 ` — [` RobotPose `](#input-json-schema-type-robotpose)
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

#### Input JSON Schema type FlatFacesParam

` "shaped" ` \| ` "compact" `

How a mesh export meshes the faces that lie on a plane (#24520).

- ` oneOf 1 ` — ` "shaped" `: As every curved face: points a set side apart, shaped to a smallest angle of 25 degrees.
- ` oneOf 2 ` — ` "compact" `: From the face's boundary alone, as few triangles as it allows: a box is 12. Curved faces are meshed as with \`shaped\`, and the mesh stays closed.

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

#### Input JSON Schema type RobotPose

` "current" ` \| ` "reference" `

The joint values a robot file is written at (\`pose\`).

- ` oneOf 1 ` — ` "current" `: The design as it is now.
- ` oneOf 2 ` — ` "reference" `: Every joint at its zero, moved into its limits, motion links applied.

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
    "FlatFacesParam": {
      "description": "How a mesh export meshes the faces that lie on a plane (#24520).",
      "oneOf": [
        {
          "const": "shaped",
          "description": "As every curved face: points a set side apart, shaped to a smallest angle of 25 degrees.",
          "type": "string"
        },
        {
          "const": "compact",
          "description": "From the face's boundary alone, as few triangles as it allows: a box is 12. Curved faces\nare meshed as with `shaped`, and the mesh stays closed.",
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
    "RobotPose": {
      "description": "The joint values a robot file is written at (`pose`).",
      "oneOf": [
        {
          "const": "current",
          "description": "The design as it is now.",
          "type": "string"
        },
        {
          "const": "reference",
          "description": "Every joint at its zero, moved into its limits, motion links applied.",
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
  "description": "Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` or `chord` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort`, `velocity`, `mimic`, `place_meshes`, `images`, `quality` and `chord` and, as MJCF does, exports the whole\nassembly; SDF takes `name`, `static`, `model_uris`, `quality` and `chord` and writes a model folder;\nURDF, MJCF and SDF also take `expand_linked` (the linked designs' own links and joints) and\n`pose` (`current` or `reference`), and SDF `kinematics` (every link and joint instead of one\nlink); with any of them the reply carries `report`; design JSON the complete document.",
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
    "expand_linked": {
      "default": null,
      "description": "URDF, MJCF and SDF only: read the designs linked components name and put their links,\njoints, motion links, joint dynamics and physical overrides into the robot, in place of one\nwelded block each (SDF: implies `kinematics`). Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "flat_faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/FlatFacesParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "STL, 3MF and OBJ only: how the faces on a plane are meshed, shaped (as every curved\nface) or compact (from the face's boundary alone; a box is 12 triangles); refused for the\nother formats. Default: shaped."
    },
    "format": {
      "default": null,
      "description": "The format: stl, stla, obj, step, 3mf, 3mf-tagged, glb, usd, 3dm, urdf, mjcf, sdf or json,\nor a file name whose extension names it (a `.xml` path alone is not MJCF), or an installed\nexporter plugin as `plugin_id.entry` (`plugin.list`'s `exporters`). Default: from the path's\nextension; an extension SolidCraft does not write goes to the exporter plugin that claims it.",
      "type": [
        "string",
        "null"
      ]
    },
    "gravity": {
      "default": null,
      "description": "SDF only: false writes `<gravity>false</gravity>` on every link. Default: true.",
      "type": [
        "boolean",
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
    "kinematics": {
      "default": null,
      "description": "SDF only: write every link and joint of the assembly, not the one link the bodies make.\nDefault: false.",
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
    "pose": {
      "anyOf": [
        {
          "$ref": "#/$defs/RobotPose"
        },
        {
          "type": "null"
        }
      ],
      "description": "URDF, MJCF and SDF only: the joint values the file is written at, `current` or `reference`\n(every joint at its zero, moved into its limits). Default: current."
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
    "stamp": {
      "default": null,
      "description": "STEP (SolidCraft's own writer) only: add the design's provenance stamp to the header's\nFILE_DESCRIPTION, for `file.verify_export`. Default: false, the header as before; refused\nfor the other formats.",
      "type": [
        "boolean",
        "null"
      ]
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

#### Output JSON Schema type ExpandedJointReport

` object `

A joint of an expanded linked design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` string ` | Yes | The joint's own name in its design. |  |
| ` kind ` | ` string ` | Yes | The joint's kind in the design: \`revolute\`, \`slider\`, \`rigid\`... |  |
| ` name ` | ` string ` | Yes | The element's name in the file. |  |
| ` occurrence_path ` | ` string ` | Yes | The placement path of the linked design it came from, \`A/B\` for a design linked in \`B\` inside a design linked as \`A\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
| ` pmi ` | [` PmiWritten `](#output-json-schema-type-pmiwritten) \| ` null ` | No | STEP with \`pmi: true\`: the semantic PMI written and what was not. |  |
| ` print_faces ` | ` array ` of (` string `) | No | With \`lay\_on\_print\_faces\` only: the bodies that were written laid on their print face. |  |
| ` skipped ` | ` array ` of (` string `) | No | Bodies that could not be meshed and were skipped in the export (#18780). |  |
| ` stamp ` | [` StampReport `](#output-json-schema-type-stampreport) \| ` null ` | No | STEP with \`stamp: true\`: the provenance stamp its header carries. |  |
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
| ` report ` | [` RobotExportReport `](#output-json-schema-type-robotexportreport) \| ` null ` | No | The joints that came out of expanded linked designs, the joints left out with their reasons (a loop MJCF holds as a constraint is not one), and the components held as one welded block. Only when the call gave \`expand\_linked\` or \`pose\`. |  |


#### Output JSON Schema type PmiWritten

` object `

What \`file.export\_step\` with \`pmi: true\` wrote as semantic PMI.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datums ` | ` integer ` | Yes | Datums written, each with its datum feature. | minimum: ` 0 `; format: ` "uint" ` |
| ` dimensions ` | ` integer ` | Yes | Dimensions written, with their ± tolerances. | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerances ` | ` integer ` | Yes | Geometric tolerances written. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` not_written ` | ` array ` of (` string `) | No | Each datum, frame or dimension not written, with why. |  |


#### Output JSON Schema type RobotExportReport

` object `

What a robot export (URDF, MJCF, SDF with its kinematics) did with the design's joints and linked designs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expanded ` | ` array ` of ([` ExpandedJointReport `](#output-json-schema-type-expandedjointreport)) | Yes | The joints that came out of expanded linked designs (\`expand\_linked\`). |  |
| ` skipped ` | ` array ` of ([` SkippedJointReport `](#output-json-schema-type-skippedjointreport)) | Yes | The joints the file does not hold as joints, and why: one that closes a loop (MJCF holds those it can as equality constraints), a relation with no joint of its own, a suppressed one, one whose origins do not resolve. |  |
| ` welded ` | ` array ` of ([` WeldedComponentReport `](#output-json-schema-type-weldedcomponentreport)) | Yes | The components held as one welded block: a linked design that was not expanded (with the reason), and a placement fixed where it is because no joint reaches it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
| ` joints ` | ` integer \| null ` | No | With \`kinematics\` or \`expand\_linked\`: how many joints the model has. | minimum: ` 0 `; format: ` "uint" ` |
| ` links ` | ` integer \| null ` | No | With \`kinematics\` or \`expand\_linked\`: how many links the model has (\`bodies\` counts those with a mesh). | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` report ` | [` RobotExportReport `](#output-json-schema-type-robotexportreport) \| ` null ` | No | With \`kinematics\` or \`expand\_linked\`: the joints that came out of expanded linked designs, the joints left out with their reasons, and the components held as one welded block. |  |


#### Output JSON Schema type SkippedJointReport

` object `

A joint a robot file leaves out or holds fixed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` string ` | Yes | The joint's name in its design. |  |
| ` occurrence_path ` | ` string ` | Yes | The placement path of the linked design it is in; empty for the design itself. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StampReport

` object `

What a provenance stamp says, as an export carries it. Digests are SHA-256 in lowercase hex.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` design ` | ` string ` | Yes | The design's name. |  |
| ` design_hash ` | ` string ` | Yes | The design's content fingerprint: SHA-256 of its document and every authoritative part, the content a signature binds (caches, previews and signatures left out). |  |
| ` version ` | ` string ` | Yes | The SolidCraft version that wrote the export. |  |
| ` drawing ` | ` string \| null ` | No | The drawing the export shows (drawing exports only). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` line ` | ` string \| null ` | No | The line drawn on the sheet (drawing exports only). It names the signer by name and the last 8 hex digits of its key's fingerprint, never the user id's email address. |  |
| ` provenance_head ` | ` string \| null ` | No | The SHA-256 of the newest record of the design's provenance chain, when it had one. |  |
| ` revision ` | ` string \| null ` | No | The drawing's newest revision when it was exported. |  |
| ` signer ` | ` string \| null ` | No | Who signed exactly the content exported: an OpenPGP user id, or a key's short id. |  |
| ` signer_fingerprint ` | ` string \| null ` | No | That signer's key fingerprint. |  |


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
| ` report ` | [` RobotExportReport `](#output-json-schema-type-robotexportreport) \| ` null ` | No | The joints that came out of expanded linked designs, the joints left out with their reasons, and the components held as one welded block. Only when the call gave \`expand\_linked\` or \`pose\`. |  |


#### Output JSON Schema type WeldedComponentReport

` object `

A component the file holds as one welded block.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` string ` | Yes | The component's name, or the link's. |  |
| ` occurrence_path ` | ` string ` | Yes | The placement path of the linked design it is in; empty for the design itself. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ExpandedJointReport": {
      "description": "A joint of an expanded linked design.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint's own name in its design.",
          "type": "string"
        },
        "kind": {
          "description": "The joint's kind in the design: `revolute`, `slider`, `rigid`...",
          "type": "string"
        },
        "name": {
          "description": "The element's name in the file.",
          "type": "string"
        },
        "occurrence_path": {
          "description": "The placement path of the linked design it came from, `A/B` for a design linked in `B`\ninside a design linked as `A`.",
          "type": "string"
        }
      },
      "required": [
        "name",
        "joint",
        "occurrence_path",
        "kind"
      ],
      "type": "object"
    },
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
        "pmi": {
          "anyOf": [
            {
              "$ref": "#/$defs/PmiWritten"
            },
            {
              "type": "null"
            }
          ],
          "description": "STEP with `pmi: true`: the semantic PMI written and what was not."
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
        "stamp": {
          "anyOf": [
            {
              "$ref": "#/$defs/StampReport"
            },
            {
              "type": "null"
            }
          ],
          "description": "STEP with `stamp: true`: the provenance stamp its header carries."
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
        "report": {
          "anyOf": [
            {
              "$ref": "#/$defs/RobotExportReport"
            },
            {
              "type": "null"
            }
          ],
          "description": "The joints that came out of expanded linked designs, the joints left out with their\nreasons (a loop MJCF holds as a constraint is not one), and the components held as one\nwelded block. Only when the call gave `expand_linked` or `pose`."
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
    "PmiWritten": {
      "description": "What `file.export_step` with `pmi: true` wrote as semantic PMI.",
      "properties": {
        "datums": {
          "description": "Datums written, each with its datum feature.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "dimensions": {
          "description": "Dimensions written, with their ± tolerances.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "not_written": {
          "description": "Each datum, frame or dimension not written, with why.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "tolerances": {
          "description": "Geometric tolerances written.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "datums",
        "tolerances",
        "dimensions"
      ],
      "type": "object"
    },
    "RobotExportReport": {
      "description": "What a robot export (URDF, MJCF, SDF with its kinematics) did with the design's joints and\nlinked designs.",
      "properties": {
        "expanded": {
          "description": "The joints that came out of expanded linked designs (`expand_linked`).",
          "items": {
            "$ref": "#/$defs/ExpandedJointReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "description": "The joints the file does not hold as joints, and why: one that closes a loop (MJCF holds\nthose it can as equality constraints), a relation with no joint of its own, a suppressed\none, one whose origins do not resolve.",
          "items": {
            "$ref": "#/$defs/SkippedJointReport"
          },
          "type": "array"
        },
        "welded": {
          "description": "The components held as one welded block: a linked design that was not expanded (with the\nreason), and a placement fixed where it is because no joint reaches it.",
          "items": {
            "$ref": "#/$defs/WeldedComponentReport"
          },
          "type": "array"
        }
      },
      "required": [
        "expanded",
        "skipped",
        "welded"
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
        "joints": {
          "description": "With `kinematics` or `expand_linked`: how many joints the model has.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "links": {
          "description": "With `kinematics` or `expand_linked`: how many links the model has (`bodies` counts those\nwith a mesh).",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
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
        "report": {
          "anyOf": [
            {
              "$ref": "#/$defs/RobotExportReport"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `kinematics` or `expand_linked`: the joints that came out of expanded linked designs,\nthe joints left out with their reasons, and the components held as one welded block."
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
    "SkippedJointReport": {
      "description": "A joint a robot file leaves out or holds fixed.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint's name in its design.",
          "type": "string"
        },
        "occurrence_path": {
          "description": "The placement path of the linked design it is in; empty for the design itself.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "joint",
        "occurrence_path",
        "reason"
      ],
      "type": "object"
    },
    "StampReport": {
      "description": "What a provenance stamp says, as an export carries it. Digests are SHA-256 in lowercase hex.",
      "properties": {
        "design": {
          "description": "The design's name.",
          "type": "string"
        },
        "design_hash": {
          "description": "The design's content fingerprint: SHA-256 of its document and every authoritative part,\nthe content a signature binds (caches, previews and signatures left out).",
          "type": "string"
        },
        "drawing": {
          "description": "The drawing the export shows (drawing exports only).",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "line": {
          "description": "The line drawn on the sheet (drawing exports only). It names the signer by name and the\nlast 8 hex digits of its key's fingerprint, never the user id's email address.",
          "type": [
            "string",
            "null"
          ]
        },
        "provenance_head": {
          "description": "The SHA-256 of the newest record of the design's provenance chain, when it had one.",
          "type": [
            "string",
            "null"
          ]
        },
        "revision": {
          "description": "The drawing's newest revision when it was exported.",
          "type": [
            "string",
            "null"
          ]
        },
        "signer": {
          "description": "Who signed exactly the content exported: an OpenPGP user id, or a key's short id.",
          "type": [
            "string",
            "null"
          ]
        },
        "signer_fingerprint": {
          "description": "That signer's key fingerprint.",
          "type": [
            "string",
            "null"
          ]
        },
        "version": {
          "description": "The SolidCraft version that wrote the export.",
          "type": "string"
        }
      },
      "required": [
        "design",
        "design_hash",
        "version"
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
        "report": {
          "anyOf": [
            {
              "$ref": "#/$defs/RobotExportReport"
            },
            {
              "type": "null"
            }
          ],
          "description": "The joints that came out of expanded linked designs, the joints left out with their\nreasons, and the components held as one welded block. Only when the call gave\n`expand_linked` or `pose`."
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
    },
    "WeldedComponentReport": {
      "description": "A component the file holds as one welded block.",
      "properties": {
        "component": {
          "description": "The component's name, or the link's.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence_path": {
          "description": "The placement path of the linked design it is in; empty for the design itself.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "component",
        "occurrence_path",
        "reason"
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
path; format?: stl|stla|obj|step|3mf|3mf-tagged|glb|usd|3dm|urdf|mjcf|sdf|json, or plugin_id.entry for an installed exporter plugin (plugin.list exporters), which writes the whole design with options?: the slot's declared options (output files: a .zip path keeps the archive, otherwise path is a folder; overwrite?: bool, default false, permits replacing files in that folder; reply files lists written paths; default from extension; an extension SolidCraft doesn't write goes to the exporter plugin that claims it; mjcf: the whole assembly as a MuJoCo model, as file.export_mjcf, named by format (a `.xml` path alone is not MJCF); sdf: a Gazebo model folder (model.config, model.sdf, meshes/, textures/), as file.export_sdf (the path is the folder, a `.sdf` ending dropped; name?, static?, gravity?, model_uris?, quality?); docs/sdf.md; 3mf-tagged: 3MF whose triangles carry their B-rep face, at full precision, for meshing and analysis tools; docs/formats/3mf-face-tags.md; obj: the colours of the bodies go in a material library (`.mtl`) written next to the mesh file; glb: binary glTF in metres with Y up, each body placed and named, its colours, metallic, roughness and opacity as materials (a look that is not opaque is alpha blended), and the Glass a render setup gives a body as glTF transmission; Glass with subsurface scattering, Glass two setups give a body differently, or a body a render setup gives an image texture, is refused; urdf: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; docs/urdf.md; 3dm: Rhino 8, written by cadmpeg: each body where the design shows it (no components), named and in its colour, as its exact shape when every face is planar and every edge straight, else as its mesh, with warnings for what the file leaves out; fcstd is refused, as cadmpeg cannot write a new FreeCAD file yet); bodies?: [names] (JSON, URDF and MJCF export the complete design); writer?: solidcraft|cadmpeg (STEP and IGES only, refused for the other formats; default solidcraft: SolidCraft's own writers; cadmpeg: written from the design by cadmpeg, STEP AP242 with the components and colours but no solid names, IGES 5.3 with each body where the design shows it, named and coloured; warnings say what the file leaves out); urdf only: mesh_prefix? (before each mesh file name, e.g. package://robot/meshes/), place_meshes? (default false: the meshes next to the .urdf whatever mesh_prefix says; true: written where mesh_prefix points, its folder made), effort? (default 1000), velocity? (default 10), mimic? (default false; true: motion links as <mimic>), images?: bool (URDF and OpenUSD, default false, true for OpenUSD with purpose: distribution; true: each shown canvas and decal is written as a textured quad, its image next to the URDF or, for OpenUSD, in the .usdz package, a .usda or .usdc file leaving them out with a warning; an OpenUSD export of chosen bodies writes none, with a warning); quality?: standard|fine|finest (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and SDF: how closely the mesh follows curved faces, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size; default standard); chord?: mm, 0.001 to 1000 (instead of quality, for the same formats: one chord tolerance for every body; coarser gives fewer triangles); objects?: body|component (3MF only: one object per body, the default, or one object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts); lay_on_print_faces?: bool (STL and 3MF only, default false: each body with a print face (body.print_face) is written laid on it, as a slicer export lays it → print_faces: the bodies laid, warnings: each body that has a print face but was written as it lies); solids?: body|face (ASCII STL, format stla only, default body: face writes one `solid <name>` block per B-rep face, named by the face's persistent name, for CFD meshers; docs/formats/stl-face-solids.md); physics?: bool (OpenUSD only, default false: true also writes the joints, gears and racks as PhysX couplings of their joints, the grounded placements, each placement as a rigid body and each component's mass as OpenUSD physics, for a simulator, for the whole design with its components only, else none with a warning; a jointed placement moved without capturing the move is written where its joints place it, with a warning); render_setup?: name (OpenUSD only, default none: the saved render setup whose image textures (base colour, roughness, metallic, and a normal map the file can show as the renderer does) a .usdz package holds on each body's mesh; a .usda or .usdc file is written without them, with a warning; and the optics it gives bodies, written as glass in every encoding: the index of refraction, and full transmission on the MaterialX OpenPBR shader); purpose?: interchange|distribution (OpenUSD only, default interchange: each body's exact shape beside its mesh, for another CAD program; distribution: meshes only, with the pictures shown on the model, for a viewer or a game engine); exact_brep?: bool (OpenUSD only, default true for interchange, false for distribution: each body's exact shape beside its mesh); a given images or exact_brep overrides the purpose's default; urdf, mjcf and sdf: expand_linked?: bool (default false: each linked component stays one welded block; true: the links, joints, motion links, joint dynamics and mass overrides of the designs linked components name are read through the folders you may use and put in the robot, every element named behind its placement path, a design that cannot be read, links back to one being expanded or is nested more than 8 levels deep staying welded with its reason in report; SDF: implies kinematics), pose?: current|reference (default current: the file's joints as the design has them now; reference: every joint at its zero moved into its limits; a URDF always has its joints at their zero, so it is the same file), stamp?: bool (STEP with SolidCraft's own writer only, default false: true adds the design's provenance stamp to the header's FILE_DESCRIPTION, for file.verify_export; the reply then holds stamp: {design, design_hash, provenance_head?, signer?, signer_fingerprint?, version}); kinematics?: bool (sdf only, default false: true writes every link and joint of the assembly, limits and dynamics, in model.sdf instead of one link, each copy of a sub-assembly with joints of its own, each mesh once, the decals on their links, as File > Export SDF Model does; static then defaults to false; not with bodies) → report: {expanded, skipped, welded}: the joints that came out of expanded linked designs, the joints left out with their reasons, and the components held as one welded block
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export",
  "label": "Export",
  "panel": "",
  "params": "path; format?: stl|stla|obj|step|3mf|3mf-tagged|glb|usd|3dm|urdf|mjcf|sdf|json, or plugin_id.entry for an installed exporter plugin (plugin.list exporters), which writes the whole design with options?: the slot's declared options (output files: a .zip path keeps the archive, otherwise path is a folder; overwrite?: bool, default false, permits replacing files in that folder; reply files lists written paths; default from extension; an extension SolidCraft doesn't write goes to the exporter plugin that claims it; mjcf: the whole assembly as a MuJoCo model, as file.export_mjcf, named by format (a `.xml` path alone is not MJCF); sdf: a Gazebo model folder (model.config, model.sdf, meshes/, textures/), as file.export_sdf (the path is the folder, a `.sdf` ending dropped; name?, static?, gravity?, model_uris?, quality?); docs/sdf.md; 3mf-tagged: 3MF whose triangles carry their B-rep face, at full precision, for meshing and analysis tools; docs/formats/3mf-face-tags.md; obj: the colours of the bodies go in a material library (`.mtl`) written next to the mesh file; glb: binary glTF in metres with Y up, each body placed and named, its colours, metallic, roughness and opacity as materials (a look that is not opaque is alpha blended), and the Glass a render setup gives a body as glTF transmission; Glass with subsurface scattering, Glass two setups give a body differently, or a body a render setup gives an image texture, is refused; urdf: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; docs/urdf.md; 3dm: Rhino 8, written by cadmpeg: each body where the design shows it (no components), named and in its colour, as its exact shape when every face is planar and every edge straight, else as its mesh, with warnings for what the file leaves out; fcstd is refused, as cadmpeg cannot write a new FreeCAD file yet); bodies?: [names] (JSON, URDF and MJCF export the complete design); writer?: solidcraft|cadmpeg (STEP and IGES only, refused for the other formats; default solidcraft: SolidCraft's own writers; cadmpeg: written from the design by cadmpeg, STEP AP242 with the components and colours but no solid names, IGES 5.3 with each body where the design shows it, named and coloured; warnings say what the file leaves out); urdf only: mesh_prefix? (before each mesh file name, e.g. package://robot/meshes/), place_meshes? (default false: the meshes next to the .urdf whatever mesh_prefix says; true: written where mesh_prefix points, its folder made), effort? (default 1000), velocity? (default 10), mimic? (default false; true: motion links as <mimic>), images?: bool (URDF and OpenUSD, default false, true for OpenUSD with purpose: distribution; true: each shown canvas and decal is written as a textured quad, its image next to the URDF or, for OpenUSD, in the .usdz package, a .usda or .usdc file leaving them out with a warning; an OpenUSD export of chosen bodies writes none, with a warning); quality?: standard|fine|finest (STL, OBJ, 3MF, GLB, OpenUSD, Rhino, URDF and SDF: how closely the mesh follows curved faces, a chord tolerance of 2e-4, 5e-5 or 1e-5 of each body's size; default standard); chord?: mm, 0.001 to 1000 (instead of quality, for the same formats: one chord tolerance for every body; coarser gives fewer triangles); objects?: body|component (3MF only: one object per body, the default, or one object for each placed component with two or more bodies, with those bodies as its parts, so a slicer loads them as one object with parts); lay_on_print_faces?: bool (STL and 3MF only, default false: each body with a print face (body.print_face) is written laid on it, as a slicer export lays it → print_faces: the bodies laid, warnings: each body that has a print face but was written as it lies); solids?: body|face (ASCII STL, format stla only, default body: face writes one `solid <name>` block per B-rep face, named by the face's persistent name, for CFD meshers; docs/formats/stl-face-solids.md); physics?: bool (OpenUSD only, default false: true also writes the joints, gears and racks as PhysX couplings of their joints, the grounded placements, each placement as a rigid body and each component's mass as OpenUSD physics, for a simulator, for the whole design with its components only, else none with a warning; a jointed placement moved without capturing the move is written where its joints place it, with a warning); render_setup?: name (OpenUSD only, default none: the saved render setup whose image textures (base colour, roughness, metallic, and a normal map the file can show as the renderer does) a .usdz package holds on each body's mesh; a .usda or .usdc file is written without them, with a warning; and the optics it gives bodies, written as glass in every encoding: the index of refraction, and full transmission on the MaterialX OpenPBR shader); purpose?: interchange|distribution (OpenUSD only, default interchange: each body's exact shape beside its mesh, for another CAD program; distribution: meshes only, with the pictures shown on the model, for a viewer or a game engine); exact_brep?: bool (OpenUSD only, default true for interchange, false for distribution: each body's exact shape beside its mesh); a given images or exact_brep overrides the purpose's default; urdf, mjcf and sdf: expand_linked?: bool (default false: each linked component stays one welded block; true: the links, joints, motion links, joint dynamics and mass overrides of the designs linked components name are read through the folders you may use and put in the robot, every element named behind its placement path, a design that cannot be read, links back to one being expanded or is nested more than 8 levels deep staying welded with its reason in report; SDF: implies kinematics), pose?: current|reference (default current: the file's joints as the design has them now; reference: every joint at its zero moved into its limits; a URDF always has its joints at their zero, so it is the same file), stamp?: bool (STEP with SolidCraft's own writer only, default false: true adds the design's provenance stamp to the header's FILE_DESCRIPTION, for file.verify_export; the reply then holds stamp: {design, design_hash, provenance_head?, signer?, signer_fingerprint?, version}); kinematics?: bool (sdf only, default false: true writes every link and joint of the assembly, limits and dynamics, in model.sdf instead of one link, each copy of a sub-assembly with joints of its own, each mesh once, the decals on their links, as File > Export SDF Model does; static then defaults to false; not with bodies) → report: {expanded, skipped, welded}: the joints that came out of expanded linked designs, the joints left out with their reasons, and the components held as one welded block",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/file.export.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/file.export.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.49.0](../../0.49.0/commands/file.export.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/file.export.md) | metadata changed | input: modified, output: modified |
| [0.43.0](../../0.43.0/commands/file.export.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.export.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
