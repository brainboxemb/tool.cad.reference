{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.package",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.package.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.package.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.package.json)

## Input JSON Schema

File → Package: save a copy of the design and everything it links as one plain design file for sending. Every linked design, and every design those link, all the way down, comes in as a component with its own history, as Break Link brings it; the links are cut and the rebuild cache is left out (opening the file rebuilds it). Imported bodies stay, since they are the source. The open design, its file and its linked files are not changed, and the design stays on its own file. A link whose history can't come in (its file is missing, say) keeps the bodies it last read and is named in \`not\_included\`. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The new design file to write: text, not blank, under 4096 bytes. Not the design's own file or a file it links. | maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` as_mesh ` | ` array \| null ` | No | With \`keep\_history: false\`: the bodies, by name, to package as meshes; the others stay exact B-rep. A name the design has no body for is refused. |  |
| ` chord ` | ` number \| null ` | No | With \`as\_mesh\`, instead of \`quality\`: one chord tolerance in mm, from 0.001 to 1000, as the mesh exports take it. Refused with \`quality\`. | default: ` null `; minimum: ` 0.001 `; maximum: ` 1000.0 ` |
| ` compression ` | ` string ` | No | fast or compact. Default: compact, as a package is made to be sent. The handler refuses any other word. | enum: ` ["fast", "compact"] ` |
| ` format ` | ` string ` | No | container (\`.sc\`) or json. Default: json for a path ending in \`.json\`, otherwise container. The handler refuses any other word. | enum: ` ["container", "json"] ` |
| ` keep_history ` | ` boolean \| null ` | No | Keep the history: true (the default) packages the timeline, linked designs coming in with theirs; false packages the bodies only, with no timeline, each as exact B-rep, or as a mesh for the bodies \`as\_mesh\` names. | default: ` null ` |
| ` quality ` | [` MeshQualityParam `](#input-json-schema-type-meshqualityparam) \| ` null ` | No | With \`as\_mesh\`: how closely the meshes follow curved faces, as the mesh exports take it. Default: standard. |  |


### Structure: ` as_mesh `

- ` Array item ` — ` string `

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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "File → Package: save a copy of the design and everything it links as one plain design file\nfor sending. Every linked design, and every design those link, all the way down, comes in as\na component with its own history, as Break Link brings it; the links are cut and the rebuild\ncache is left out (opening the file rebuilds it). Imported bodies stay, since they are the\nsource. The open design, its file and its linked files are not changed, and the design stays\non its own file. A link whose history can't come in (its file is missing, say) keeps the\nbodies it last read and is named in `not_included`. Not an undo step.",
  "properties": {
    "as_mesh": {
      "description": "With `keep_history: false`: the bodies, by name, to package as meshes; the others stay\nexact B-rep. A name the design has no body for is refused.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "chord": {
      "default": null,
      "description": "With `as_mesh`, instead of `quality`: one chord tolerance in mm, from 0.001 to 1000, as\nthe mesh exports take it. Refused with `quality`.",
      "maximum": 1000.0,
      "minimum": 0.001,
      "type": [
        "number",
        "null"
      ]
    },
    "compression": {
      "description": "fast or compact. Default: compact, as a package is made to be sent. The handler refuses\nany other word.",
      "enum": [
        "fast",
        "compact"
      ],
      "type": "string"
    },
    "format": {
      "description": "container (`.sc`) or json. Default: json for a path ending in `.json`, otherwise\ncontainer. The handler refuses any other word.",
      "enum": [
        "container",
        "json"
      ],
      "type": "string"
    },
    "keep_history": {
      "default": null,
      "description": "Keep the history: true (the default) packages the timeline, linked designs coming in with\ntheirs; false packages the bodies only, with no timeline, each as exact B-rep, or as a\nmesh for the bodies `as_mesh` names.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "description": "The new design file to write: text, not blank, under 4096 bytes. Not the design's own file\nor a file it links.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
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
      "description": "With `as_mesh`: how closely the meshes follow curved faces, as the mesh exports take it.\nDefault: standard."
    }
  },
  "required": [
    "path"
  ],
  "title": "PackageParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.package\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` brought_in ` | ` array ` of (` string `) | Yes | The linked files whose history came in, nested ones too, as their links name them. |  |
| ` bytes ` | ` integer ` | Yes | Its size in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` not_included ` | ` array ` of (` string `) | Yes | The links whose history could not come in: each keeps the bodies it last read, without history, and the sentence says which file and why. Empty when everything came in. |  |
| ` notices ` | ` array ` of (` string `) | Yes | What came in as it was: a STEP or importer link has no history and keeps its bodies. |  |
| ` path ` | ` string ` | Yes | The file written. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | Anything else to know: joints the history now places, and the save's own warnings. |  |
| ` breps ` | ` array ` of (` string `) | No | With \`keep\_history: false\`: the bodies packaged as exact B-rep, by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` left_out ` | ` array ` of (` string `) | No | With \`keep\_history: false\`: what a package without history leaves out (joints, drawings and the like), one sentence each. |  |
| ` meshes ` | ` array ` of (` string `) | No | With \`keep\_history: false\`: the bodies packaged as meshes, by name. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` breps `

- ` Array item ` — ` string `

### Structure: ` brought_in `

- ` Array item ` — ` string `

### Structure: ` left_out `

- ` Array item ` — ` string `

### Structure: ` meshes `

- ` Array item ` — ` string `

### Structure: ` not_included `

- ` Array item ` — ` string `

### Structure: ` notices `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.package` returns.",
  "properties": {
    "breps": {
      "description": "With `keep_history: false`: the bodies packaged as exact B-rep, by name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "brought_in": {
      "description": "The linked files whose history came in, nested ones too, as their links name them.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "bytes": {
      "description": "Its size in bytes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "left_out": {
      "description": "With `keep_history: false`: what a package without history leaves out (joints, drawings\nand the like), one sentence each.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "meshes": {
      "description": "With `keep_history: false`: the bodies packaged as meshes, by name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "not_included": {
      "description": "The links whose history could not come in: each keeps the bodies it last read, without\nhistory, and the sentence says which file and why. Empty when everything came in.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "notices": {
      "description": "What came in as it was: a STEP or importer link has no history and keeps its bodies.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "warnings": {
      "description": "Anything else to know: joints the history now places, and the save's own warnings.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "bytes",
    "brought_in",
    "not_included",
    "notices",
    "warnings"
  ],
  "title": "PackageResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path (a new design file, .sc as a rule; not the design's own file or one it links) — saves a copy of the design and everything it links as one plain design file to send: every linked design, and every design those link, comes in as a component with its own history, as component.break_link brings it, the links are cut, and the rebuild cache is left out (opening the file rebuilds it); imported bodies stay. The open design, its file and its linked files are not changed. A link whose history can't come in (its file is missing, unreadable or not allowed) keeps the bodies it last read and is named in not_included; format?: container|json (default: json for .json, otherwise container); compression?: fast|compact (default: compact); keep_history?: bool (default true; false: the bodies only, with no timeline, each exact B-rep or, named in as_mesh?: [body names], a mesh; quality?/chord? as the mesh exports take them) → path, bytes, brought_in, not_included, notices, breps?, meshes?, left_out?, warnings
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "save",
  "id": "file.package",
  "label": "Package",
  "panel": "",
  "params": "path (a new design file, .sc as a rule; not the design's own file or one it links) — saves a copy of the design and everything it links as one plain design file to send: every linked design, and every design those link, comes in as a component with its own history, as component.break_link brings it, the links are cut, and the rebuild cache is left out (opening the file rebuilds it); imported bodies stay. The open design, its file and its linked files are not changed. A link whose history can't come in (its file is missing, unreadable or not allowed) keeps the bodies it last read and is named in not_included; format?: container|json (default: json for .json, otherwise container); compression?: fast|compact (default: compact); keep_history?: bool (default true; false: the bodies only, with no timeline, each exact B-rep or, named in as_mesh?: [body names], a mesh; quality?/chord? as the mesh exports take them) → path, bytes, brought_in, not_included, notices, breps?, meshes?, left_out?, warnings",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
