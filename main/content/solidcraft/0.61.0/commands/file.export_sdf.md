{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "file.export_sdf",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/file.export_sdf.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/file.export_sdf.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/file.export_sdf.json)

## Input JSON Schema

Export the design as a Gazebo model folder (docs/sdf.md): \`model.config\`, \`model.sdf\`, a \`meshes/\` folder with an STL mesh for each body and, for each shown decal, an OBJ quad with texture coordinates, and a \`textures/\` folder with each decal's image, which \`model.sdf\` names as the visual's mesh and its albedo map.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The model folder to write, made if missing; a \`.sdf\` ending is dropped. Files of the model already in it are replaced, other files are left alone. |  |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to export, by name. Default: every body. |  |
| ` chord ` | ` number \| null ` | No | Instead of \`quality\`: one chord tolerance for every body, in mm, from 0.001 to 1000 (the farthest a facet may stand off a curved face; coarser gives fewer triangles). Refused with \`quality\`. Default: none, \`quality\` decides. | default: ` null `; minimum: ` 0.001 `; maximum: ` 1000.0 ` |
| ` expand_linked ` | ` boolean \| null ` | No | Read the designs linked components name and put their links, joints, joint dynamics and physical overrides into the model (motion links are not written: SDFormat 1.9 has none). Implies \`kinematics\`. Default: false. | default: ` null ` |
| ` gravity ` | ` boolean \| null ` | No | False writes \`\<gravity\>false\</gravity\>\` on every link, so Gazebo does not pull them down (File \> Export SDF Model asks, and leaves gravity off unless told otherwise). Default: true, every link under gravity, as before. | default: ` null ` |
| ` kinematics ` | ` boolean \| null ` | No | Write every link and joint of the assembly (limits, dynamics) in \`model.sdf\`, instead of the one link the bodies make, as File \> Export SDF Model does: a link per placement, each copy of a sub-assembly with joints of its own, one STL per component and each mesh or image written once, each decal on every link of its component. Refused with \`bodies\`. With it \`static\` defaults to false. Default: false, the one link, as before. | default: ` null ` |
| ` model_uris ` | ` boolean \| null ` | No | True names each file as \`model://\<name\>/meshes/\<file\>\` (or \`textures/\`); false relative to \`model.sdf\`. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The model's name. Default: the folder's name. | default: ` null ` |
| ` pose ` | [` RobotPose `](#input-json-schema-type-robotpose) \| ` null ` | No | With \`kinematics\` or \`expand\_linked\`: the joint values the links are written at, \`current\` or \`reference\` (every joint at its zero, moved into its limits). A joint's limits are written relative to that pose. Default: current. |  |
| ` quality ` | [` MeshQualityParam `](#input-json-schema-type-meshqualityparam) \| ` null ` | No | How closely the meshes follow curved faces. Default: standard. |  |
| ` static ` | ` boolean \| null ` | No | True: scenery Gazebo never moves. False: the link has the bodies' mass and inertia. Default: true. | default: ` null ` |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` pose `

- ` anyOf 1 ` — [` RobotPose `](#input-json-schema-type-robotpose)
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

#### Input JSON Schema type RobotPose

` "current" ` \| ` "reference" `

The joint values a robot file is written at (\`pose\`).

- ` oneOf 1 ` — ` "current" `: The design as it is now.
- ` oneOf 2 ` — ` "reference" `: Every joint at its zero, moved into its limits, motion links applied.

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
  "description": "Export the design as a Gazebo model folder (docs/sdf.md): `model.config`, `model.sdf`, a\n`meshes/` folder with an STL mesh for each body and, for each shown decal, an OBJ quad with\ntexture coordinates, and a `textures/` folder with each decal's image, which `model.sdf` names\nas the visual's mesh and its albedo map.",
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
    "chord": {
      "default": null,
      "description": "Instead of `quality`: one chord tolerance for every body, in mm, from 0.001 to 1000 (the\nfarthest a facet may stand off a curved face; coarser gives fewer triangles). Refused with\n`quality`. Default: none, `quality` decides.",
      "maximum": 1000.0,
      "minimum": 0.001,
      "type": [
        "number",
        "null"
      ]
    },
    "expand_linked": {
      "default": null,
      "description": "Read the designs linked components name and put their links, joints, joint dynamics and\nphysical overrides into the model (motion links are not written: SDFormat 1.9 has none).\nImplies `kinematics`. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "gravity": {
      "default": null,
      "description": "False writes `<gravity>false</gravity>` on every link, so Gazebo does not pull them down\n(File > Export SDF Model asks, and leaves gravity off unless told otherwise). Default: true,\nevery link under gravity, as before.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "kinematics": {
      "default": null,
      "description": "Write every link and joint of the assembly (limits, dynamics) in `model.sdf`, instead of\nthe one link the bodies make, as File > Export SDF Model does: a link per placement, each\ncopy of a sub-assembly with joints of its own, one STL per component and each mesh or image\nwritten once, each decal on every link of its component. Refused with `bodies`. With it\n`static` defaults to false. Default: false, the one link, as before.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "model_uris": {
      "default": null,
      "description": "True names each file as `model://<name>/meshes/<file>` (or `textures/`); false relative to\n`model.sdf`. Default: false.",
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
    "pose": {
      "anyOf": [
        {
          "$ref": "#/$defs/RobotPose"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `kinematics` or `expand_linked`: the joint values the links are written at, `current`\nor `reference` (every joint at its zero, moved into its limits). A joint's limits are\nwritten relative to that pose. Default: current."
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
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.export\_sdf\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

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


### Structure: ` files `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` report `

- ` anyOf 1 ` — [` RobotExportReport `](#output-json-schema-type-robotexportreport)
- ` anyOf 2 ` — ` null `

### Structure: ` warnings `

- ` Array item ` — ` string `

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


#### Output JSON Schema type RobotExportReport

` object `

What a robot export (URDF, MJCF, SDF with its kinematics) did with the design's joints and linked designs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expanded ` | ` array ` of ([` ExpandedJointReport `](#output-json-schema-type-expandedjointreport)) | Yes | The joints that came out of expanded linked designs (\`expand\_linked\`). |  |
| ` skipped ` | ` array ` of ([` SkippedJointReport `](#output-json-schema-type-skippedjointreport)) | Yes | The joints the file does not hold as joints, and why: one that closes a loop (MJCF holds those it can as equality constraints), a relation with no joint of its own, a suppressed one, one whose origins do not resolve. |  |
| ` welded ` | ` array ` of ([` WeldedComponentReport `](#output-json-schema-type-weldedcomponentreport)) | Yes | The components held as one welded block: a linked design that was not expanded (with the reason), and a placement fixed where it is because no joint reaches it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SkippedJointReport

` object `

A joint a robot file leaves out or holds fixed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` string ` | Yes | The joint's name in its design. |  |
| ` occurrence_path ` | ` string ` | Yes | The placement path of the linked design it is in; empty for the design itself. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
  "title": "SdfExportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: the model folder (made if missing; a `.sdf` ending is dropped); name? (default: the folder's name); static?: bool (default true; false gives the link the bodies' mass and inertia); gravity?: bool (default true; false writes <gravity>false</gravity> on every link, so Gazebo does not pull them down; File > Export SDF Model asks, unticked by default); model_uris?: bool (default false: files named relative to model.sdf; true: model://<name>/<file>); bodies?: [names] (default: every body; quality?: standard|fine|finest; chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); kinematics?: bool (default false: one link; true, as File > Export SDF Model writes it: a link per placement and every joint of the assembly with its limits and dynamics, each copy of a sub-assembly with joints of its own, one STL per component and each mesh or image written once, each decal on every link of its component; static then defaults to false; not with bodies); expand_linked?: bool (default false; true: the links, joints, joint dynamics and mass overrides of the designs linked components name are read, through the folders you may use, and put in the model, each element named behind its placement path; implies kinematics; motion links are not written, SDFormat 1.9 has none); pose?: current|reference (with kinematics or expand_linked; default current: the links as the design has them now; reference: every joint at its zero moved into its limits; limits are written relative to the pose) → {path, format, name, files, bodies, decals, warnings, links?, joints?, report?}: a Gazebo model folder with model.config, model.sdf, meshes/ with an STL per body and an OBJ quad per shown decal, and textures/ with each decal's image, the visual's PBR albedo map;docs/sdf.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_sdf",
  "label": "Export SDF Model",
  "panel": "",
  "params": "path: the model folder (made if missing; a `.sdf` ending is dropped); name? (default: the folder's name); static?: bool (default true; false gives the link the bodies' mass and inertia); gravity?: bool (default true; false writes <gravity>false</gravity> on every link, so Gazebo does not pull them down; File > Export SDF Model asks, unticked by default); model_uris?: bool (default false: files named relative to model.sdf; true: model://<name>/<file>); bodies?: [names] (default: every body; quality?: standard|fine|finest; chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); kinematics?: bool (default false: one link; true, as File > Export SDF Model writes it: a link per placement and every joint of the assembly with its limits and dynamics, each copy of a sub-assembly with joints of its own, one STL per component and each mesh or image written once, each decal on every link of its component; static then defaults to false; not with bodies); expand_linked?: bool (default false; true: the links, joints, joint dynamics and mass overrides of the designs linked components name are read, through the folders you may use, and put in the model, each element named behind its placement path; implies kinematics; motion links are not written, SDFormat 1.9 has none); pose?: current|reference (with kinematics or expand_linked; default current: the links as the design has them now; reference: every joint at its zero moved into its limits; limits are written relative to the pose) → {path, format, name, files, bodies, decals, warnings, links?, joints?, report?}: a Gazebo model folder with model.config, model.sdf, meshes/ with an STL per body and an OBJ quad per shown decal, and textures/ with each decal's image, the visual's PBR albedo map;docs/sdf.md",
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
| 0.61.0 (current) | metadata changed | input: modified |
| [0.57.0](../../0.57.0/commands/file.export_sdf.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.export_sdf.md) | metadata changed | input: modified |
| [0.54.1](../../0.54.1/commands/file.export_sdf.md) | metadata changed | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/file.export_sdf.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.export_sdf.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.export_sdf.md) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/file.export_sdf.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.export_sdf.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/file.export_sdf.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
