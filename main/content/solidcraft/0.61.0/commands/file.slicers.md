{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "file.slicers",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/file.slicers.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/file.slicers.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/file.slicers.json)

## Input JSON Schema

\`file.slicers\` takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`file.slicers` takes no parameters.",
  "title": "SlicersParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.slicers\` returns: the slicers found on this machine, known ones in a fixed order (empty in the browser). Pass an entry's \`id\`, its \`name\` or its \`program\` as \`file.send\_to\_slicer\`'s or \`file.save\_mesh\`'s \`slicer\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` slicers ` | ` array ` of ([` SlicerInfo `](#output-json-schema-type-slicerinfo)) | Yes | The slicers installed on this machine. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` slicers `

- ` Array item ` — [` SlicerInfo `](#output-json-schema-type-slicerinfo)

### Referenced types

#### Output JSON Schema type SlicerInfo

` object `

One installed slicer.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` icon ` | ` string \| null ` | Yes | The path of the application's icon file (a PNG, a macOS \`.icns\` file or a Windows program); null when none was found. |  |
| ` id ` | ` string ` | Yes | \`prusa\`, \`bambu\`, … for the known ones, \`custom\` for a program the user picked. When one slicer is installed more than once, each install has its own id (\`prusa#\<where it was found\>\`). |  |
| ` name ` | ` string ` | Yes | The name to show, which says which install it is when there are several. |  |
| ` program ` | ` string \| null ` | Yes | The program that is started, as a path or a command name; null when there is none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SlicerInfo": {
      "description": "One installed slicer.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "icon": {
          "description": "The path of the application's icon file (a PNG, a macOS `.icns` file or a Windows\nprogram); null when none was found.",
          "type": [
            "string",
            "null"
          ]
        },
        "id": {
          "description": "`prusa`, `bambu`, … for the known ones, `custom` for a program the user picked. When one\nslicer is installed more than once, each install has its own id (`prusa#<where it was\nfound>`).",
          "type": "string"
        },
        "name": {
          "description": "The name to show, which says which install it is when there are several.",
          "type": "string"
        },
        "program": {
          "description": "The program that is started, as a path or a command name; null when there is none.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name",
        "program",
        "icon"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.slicers` returns: the slicers found on this machine, known ones in a fixed order\n(empty in the browser). Pass an entry's `id`, its `name` or its `program` as\n`file.send_to_slicer`'s or `file.save_mesh`'s `slicer`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "slicers": {
      "description": "The slicers installed on this machine.",
      "items": {
        "$ref": "#/$defs/SlicerInfo"
      },
      "type": "array"
    }
  },
  "required": [
    "slicers"
  ],
  "title": "SlicersResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ the slicers found on this machine: [{id, name, program, icon?}]; pass an id, a name or the program path as file.send_to_slicer's or file.save_mesh's `slicer`
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.slicers",
  "label": "Installed Slicers",
  "panel": "",
  "params": "→ the slicers found on this machine: [{id, name, program, icon?}]; pass an id, a name or the program path as file.send_to_slicer's or file.save_mesh's `slicer`",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/file.slicers.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.slicers.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.slicers.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.slicers.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.slicers.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.slicers.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.slicers.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.slicers.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/file.slicers.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/file.slicers.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.slicers.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
