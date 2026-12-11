{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "file.gerber_files",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/file.gerber_files.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/file.gerber_files.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/file.gerber_files.json)

## Input JSON Schema

Look at a board's files before inserting them: which file is which layer, and what the job file says. Nothing changes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | A zip, a folder, or any file in the board's folder. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Look at a board's files before inserting them: which file is which layer, and what the job\nfile says. Nothing changes.",
  "properties": {
    "path": {
      "description": "A zip, a folder, or any file in the board's folder.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "GerberFilesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.gerber\_files\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` files ` | ` array ` of ([` SetFileInfo `](#output-json-schema-type-setfileinfo)) | Yes | The Gerber and Excellon files found; other files are left out. |  |
| ` name ` | ` string ` | Yes | The board's default name: the zip's or the folder's. |  |
| ` source ` | ` string ` | Yes | The zip or folder read. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What was noticed, such as two files for one layer. |  |
| ` finish ` | ` string \| null ` | No | The finish the job file gives, when it is one the import draws (\`hasl\` or \`enig\`). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` thickness ` | ` number \| null ` | No | The board's thickness the job file gives, in mm. | format: ` "double" ` |


### Structure: ` files `

- ` Array item ` — [` SetFileInfo `](#output-json-schema-type-setfileinfo)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type SetFileInfo

` object `

One Gerber or Excellon file of a board's set.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | Its name in the set (a path inside a zip), as \`file.insert\_gerber\` takes it. |  |
| ` role ` | ` string ` | Yes | \`outline\`, \`drill\`, \`top\_copper\`, \`bottom\_copper\`, \`top\_mask\`, \`bottom\_mask\`, \`top\_silk\`, \`bottom\_silk\`, or \`other\` (not used: paste, inner copper, drawings...). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SetFileInfo": {
      "description": "One Gerber or Excellon file of a board's set.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "Its name in the set (a path inside a zip), as `file.insert_gerber` takes it.",
          "type": "string"
        },
        "role": {
          "description": "`outline`, `drill`, `top_copper`, `bottom_copper`, `top_mask`, `bottom_mask`, `top_silk`,\n`bottom_silk`, or `other` (not used: paste, inner copper, drawings...).",
          "type": "string"
        }
      },
      "required": [
        "name",
        "role"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.gerber_files` returns.",
  "properties": {
    "files": {
      "description": "The Gerber and Excellon files found; other files are left out.",
      "items": {
        "$ref": "#/$defs/SetFileInfo"
      },
      "type": "array"
    },
    "finish": {
      "description": "The finish the job file gives, when it is one the import draws (`hasl` or `enig`).",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The board's default name: the zip's or the folder's.",
      "type": "string"
    },
    "source": {
      "description": "The zip or folder read.",
      "type": "string"
    },
    "thickness": {
      "description": "The board's thickness the job file gives, in mm.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "warnings": {
      "description": "What was noticed, such as two files for one layer.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "source",
    "files",
    "name",
    "warnings"
  ],
  "title": "GerberFilesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: a board's files as one: a zip, a folder, or any file in the board's folder → {source, files: [{name, role: outline | drill | top_copper | bottom_copper | top_mask | bottom_mask | top_silk | bottom_silk | other}], thickness?: mm, finish?: hasl | enig, name, warnings}: what file.insert_gerber with this `set` would use; nothing changes
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "file.gerber_files",
  "label": "PCB Files",
  "panel": "",
  "params": "path: a board's files as one: a zip, a folder, or any file in the board's folder → {source, files: [{name, role: outline | drill | top_copper | bottom_copper | top_mask | bottom_mask | top_silk | bottom_silk | other}], thickness?: mm, finish?: hasl | enig, name, warnings}: what file.insert_gerber with this `set` would use; nothing changes",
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
| [0.61.0](../../0.61.0/commands/file.gerber_files.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.gerber_files.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.gerber_files.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.gerber_files.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.gerber_files.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.gerber_files.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.gerber_files.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.gerber_files.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/file.gerber_files.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
