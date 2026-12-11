{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.50.0",
  "title": "file.export_sdf",
  "type": "reference",
  "url": "/solidcraft/0.50.0/commands/file.export_sdf.html"
}

[Registry JSON](../../../../solidcraft/0.50.0/commands/file.export_sdf.json) · [Exact engine.describe JSON](../../../../solidcraft/0.50.0/describe/file.export_sdf.json)

## Input JSON Schema

Export the design as a Gazebo model folder (docs/sdf.md): \`model.config\`, \`model.sdf\`, an STL mesh for each body and, for each shown decal, its image and a textured COLLADA quad, which \`model.sdf\` names as the visual's mesh and its albedo map.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The model folder to write, made if missing; a \`.sdf\` ending is dropped. Files of the model already in it are replaced, other files are left alone. |  |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to export, by name. Default: every body. |  |
| ` chord ` | ` number \| null ` | No | Instead of \`quality\`: one chord tolerance for every body, in mm, from 0.001 to 1000 (the farthest a facet may stand off a curved face; coarser gives fewer triangles). Refused with \`quality\`. Default: none, \`quality\` decides. | default: ` null `; minimum: ` 0.001 `; maximum: ` 1000.0 ` |
| ` model_uris ` | ` boolean \| null ` | No | True names each file as \`model://\<name\>/\<file\>\`; false relative to \`model.sdf\`. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The model's name. Default: the folder's name. | default: ` null ` |
| ` quality ` | [` MeshQualityParam `](#input-json-schema-type-meshqualityparam) \| ` null ` | No | How closely the meshes follow curved faces. Default: standard. |  |
| ` static ` | ` boolean \| null ` | No | True: scenery Gazebo never moves. False: the link has the bodies' mass and inertia. Default: true. | default: ` null ` |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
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
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` files `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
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
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: the model folder (made if missing; a `.sdf` ending is dropped); name? (default: the folder's name); static?: bool (default true; false gives the link the bodies' mass and inertia); model_uris?: bool (default false: files named relative to model.sdf; true: model://<name>/<file>); bodies?: [names] (default: every body); quality?: standard|fine|finest; chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); → {path, format, name, files, bodies, decals, warnings}: a Gazebo model folder with model.config, model.sdf, an STL per body and each shown decal's image on a textured COLLADA quad, the image also the visual's PBR albedo map; docs/sdf.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_sdf",
  "label": "Export SDF Model",
  "panel": "",
  "params": "path: the model folder (made if missing; a `.sdf` ending is dropped); name? (default: the folder's name); static?: bool (default true; false gives the link the bodies' mass and inertia); model_uris?: bool (default false: files named relative to model.sdf; true: model://<name>/<file>); bodies?: [names] (default: every body); quality?: standard|fine|finest; chord?: mm, 0.001 to 1000 (instead of quality: the farthest a facet may stand off a curved face, the same for every body; coarser gives fewer triangles); → {path, format, name, files, bodies, decals, warnings}: a Gazebo model folder with model.config, model.sdf, an STL per body and each shown decal's image on a textured COLLADA quad, the image also the visual's PBR albedo map; docs/sdf.md",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/file.export_sdf.md) | metadata changed | input: modified |
| [0.57.0](../../0.57.0/commands/file.export_sdf.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.export_sdf.md) | metadata changed | input: modified |
| [0.54.1](../../0.54.1/commands/file.export_sdf.md) | metadata changed | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/file.export_sdf.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.export_sdf.md) | unchanged | unchanged |
| 0.50.0 (current) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/file.export_sdf.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.export_sdf.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/file.export_sdf.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
