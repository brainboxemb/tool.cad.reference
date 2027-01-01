{
  "referenceBackend": "solidcraft",
  "referenceCategory": "doc",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "doc.info",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/doc.info.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/doc.info.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/doc.info.json)

## Input JSON Schema

\`doc.info\` reads no keys.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`doc.info` reads no keys.",
  "title": "DocInfoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`doc.info\` returns. In a plugin run: the design the run started on, as it was before the run.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` disk ` | [` DiskStamp `](#output-json-schema-type-diskstamp) \| ` null ` | Yes | The file's size and time when the design was opened or last saved; null without a file, in the browser, or when they could not be read then. |  |
| ` document_id ` | ` string ` | Yes | This open design's id, as \`document.revision\` gives it. |  |
| ` path ` | ` string \| null ` | Yes | The design's file; null until it is first saved. |  |
| ` read_only ` | ` boolean ` | Yes | Opened read-only: a save to its own file is refused. |  |
| ` unsaved ` | ` boolean ` | Yes | It has changes its file does not hold (as \`document.inspect\`'s \`dirty\`). |  |
| ` version ` | ` string ` | Yes | The SolidCraft version that answers this, from its running build. A plug-in records it with what it writes, to say which SolidCraft made it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` disk `

- ` anyOf 1 ` — [` DiskStamp `](#output-json-schema-type-diskstamp)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type DiskStamp

` object `

A design file's size and time when the design was opened from it or last saved to it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` len ` | ` integer ` | Yes | The file's size in bytes. | minimum: ` 0 `; format: ` "uint64" ` |
| ` modified_ns ` | ` string \| null ` | Yes | Its modification time in nanoseconds since the Unix epoch, as a decimal string (larger than a JSON number holds exactly); null where the file system keeps no time. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DiskStamp": {
      "description": "A design file's size and time when the design was opened from it or last saved to it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "len": {
          "description": "The file's size in bytes.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "modified_ns": {
          "description": "Its modification time in nanoseconds since the Unix epoch, as a decimal string (larger than a\nJSON number holds exactly); null where the file system keeps no time.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "len",
        "modified_ns"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `doc.info` returns. In a plugin run: the design the run started on, as it was before the run.",
  "properties": {
    "disk": {
      "anyOf": [
        {
          "$ref": "#/$defs/DiskStamp"
        },
        {
          "type": "null"
        }
      ],
      "description": "The file's size and time when the design was opened or last saved; null without a file, in\nthe browser, or when they could not be read then."
    },
    "document_id": {
      "description": "This open design's id, as `document.revision` gives it.",
      "type": "string"
    },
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
    "path": {
      "description": "The design's file; null until it is first saved.",
      "type": [
        "string",
        "null"
      ]
    },
    "read_only": {
      "description": "Opened read-only: a save to its own file is refused.",
      "type": "boolean"
    },
    "unsaved": {
      "description": "It has changes its file does not hold (as `document.inspect`'s `dirty`).",
      "type": "boolean"
    },
    "version": {
      "description": "The SolidCraft version that answers this, from its running build. A plug-in records it with\nwhat it writes, to say which SolidCraft made it.",
      "type": "string"
    }
  },
  "required": [
    "path",
    "read_only",
    "unsaved",
    "disk",
    "document_id",
    "version"
  ],
  "title": "DocInfoResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ path (the design's file; null until it is first saved), read_only (a save to its own file is refused), unsaved (changes its file does not hold, as document.inspect's dirty), disk ({len, modified_ns}: size in bytes and modification time in nanoseconds since the Unix epoch as a decimal string, when it was opened or last saved; null without a file, in the browser, or when they could not be read), document_id (as document.revision), version (the SolidCraft version that answers this, from its running build). In a plugin run: the design the run started on, as it was before the run. Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "doc.info",
  "label": "Design File Info",
  "panel": "",
  "params": "→ path (the design's file; null until it is first saved), read_only (a save to its own file is refused), unsaved (changes its file does not hold, as document.inspect's dirty), disk ({len, modified_ns}: size in bytes and modification time in nanoseconds since the Unix epoch as a decimal string, when it was opened or last saved; null without a file, in the browser, or when they could not be read), document_id (as document.revision), version (the SolidCraft version that answers this, from its running build). In a plugin run: the design the run started on, as it was before the run. Read-only",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
