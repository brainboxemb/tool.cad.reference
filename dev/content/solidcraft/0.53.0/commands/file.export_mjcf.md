{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.53.0",
  "title": "file.export_mjcf",
  "type": "reference",
  "url": "/solidcraft/0.53.0/commands/file.export_mjcf.html"
}

[Registry JSON](../../../../solidcraft/0.53.0/commands/file.export_mjcf.json) · [Exact engine.describe JSON](../../../../solidcraft/0.53.0/describe/file.export_mjcf.json)

## Input JSON Schema

Export the whole assembly as a MuJoCo model (MJCF, docs/mjcf.md), with an STL mesh for each body written next to it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The \`.xml\` file to write; the meshes go in its folder. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export the whole assembly as a MuJoCo model (MJCF, docs/mjcf.md), with an STL mesh for each\nbody written next to it.",
  "properties": {
    "path": {
      "description": "The `.xml` file to write; the meshes go in its folder.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "ExportMjcfParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.export\_mjcf\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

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
  "title": "MjcfExportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path → {path, format, files, bodies, joints, equalities, warnings}: the whole assembly as a MuJoCo model, at its current joint values, with STL meshes written next to it; docs/mjcf.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_mjcf",
  "label": "Export MJCF",
  "panel": "",
  "params": "path → {path, format, files, bodies, joints, equalities, warnings}: the whole assembly as a MuJoCo model, at its current joint values, with STL meshes written next to it; docs/mjcf.md",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/file.export_mjcf.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/file.export_mjcf.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.export_mjcf.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.export_mjcf.md) | metadata changed | input: modified, output: modified |
| 0.53.0 (current) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.export_mjcf.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.export_mjcf.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
