{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.49.0",
  "title": "file.export_urdf_options",
  "type": "reference",
  "url": "/solidcraft/0.49.0/commands/file.export_urdf_options.html"
}

[Registry JSON](../../../../solidcraft/0.49.0/commands/file.export_urdf_options.json) · [Exact engine.describe JSON](../../../../solidcraft/0.49.0/describe/file.export_urdf_options.json)

## Input JSON Schema

Export the whole assembly as a robot description (URDF), with an STL mesh for each link written next to it (docs/urdf.md).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The \`.urdf\` file to write; the meshes go in its folder unless \`mesh\_prefix\` names another. |  |
| ` effort ` | ` number \| null ` | No | The effort limit of joints with none saved (\`joint.dynamics\`), a positive number. Default: 1000. | default: ` null `; format: ` "double" ` |
| ` images ` | ` boolean \| null ` | No | Also write each picture shown on the model (Canvas or Decal) as a textured COLLADA quad and its image, in one more \`\<visual\>\` of its part's link. Default: false. | default: ` null ` |
| ` mesh_prefix ` | ` string \| null ` | No | Put before each mesh file name in the URDF, such as \`meshes/\` or \`package://robot/meshes/\`; a folder in it is where the meshes are written, made if missing. Default: none. | default: ` null ` |
| ` mimic ` | ` boolean \| null ` | No | Write motion links as \`\<mimic\>\`. Default: false (each joint free). | default: ` null ` |
| ` place_meshes ` | ` boolean \| null ` | No | Write the meshes where \`mesh\_prefix\` points, making its folder if missing; false keeps every mesh next to the \`.urdf\` whatever the prefix says. Default: false. | default: ` null ` |
| ` velocity ` | ` number \| null ` | No | The velocity limit of joints with none saved (\`joint.dynamics\`), a positive number. Default: 10. | default: ` null `; format: ` "double" ` |


### Exact Input JSON Schema

```json
{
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
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.export\_urdf\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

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
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path; mesh_prefix? (before each mesh file name); place_meshes? (default false: the meshes next to the .urdf; true: where mesh_prefix points, its folder made); effort? (default 1000), velocity? (default 10): for joints with none saved; mimic? (default false; true: motion links as <mimic>); images?: bool (default false) → {path, format, files, links, joints, warnings}: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; called from a script or MCP it exports as file.export_urdf does; in the app it opens the export's options (mesh prefix, limits, mimic, where the meshes go) first; docs/urdf.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_urdf_options",
  "label": "Export URDF with Options",
  "panel": "",
  "params": "path; mesh_prefix? (before each mesh file name); place_meshes? (default false: the meshes next to the .urdf; true: where mesh_prefix points, its folder made); effort? (default 1000), velocity? (default 10): for joints with none saved; mimic? (default false; true: motion links as <mimic>); images?: bool (default false) → {path, format, files, links, joints, warnings}: the whole assembly as a robot, with STL meshes written next to it, or where mesh_prefix points with place_meshes; called from a script or MCP it exports as file.export_urdf does; in the app it opens the export's options (mesh prefix, limits, mimic, where the meshes go) first; docs/urdf.md",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/file.export_urdf_options.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/file.export_urdf_options.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.export_urdf_options.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.export_urdf_options.md) | metadata changed | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/file.export_urdf_options.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.export_urdf_options.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.export_urdf_options.md) | metadata changed | input: modified |
| 0.49.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
