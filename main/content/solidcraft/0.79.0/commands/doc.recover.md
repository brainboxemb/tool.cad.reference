{
  "referenceBackend": "solidcraft",
  "referenceCategory": "doc",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "doc.recover",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/doc.recover.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/doc.recover.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/doc.recover.json)

## Input JSON Schema

Open an autosaved design, replacing the open design, with its file path and as unsaved.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | The entry to open: an \`id\` from \`doc.recovery\_list\`. |  |
| ` dir ` | ` string \| null ` | No | The recovery folder. Default: the app's own; a blank value, or one of 4096 bytes or more, counts as no value. | default: ` null ` |
| ` discard ` | ` boolean \| null ` | No | Delete the entry once the design is open. Default: false. | default: ` null ` |
| ` linked_bodies ` | ` string ` | No | For a design saved without the bodies of its linked designs, whose copy lacks the bodies of a link: which linked design files are read for them, as \`doc.open\`'s \`linked\_bodies\`. \`all\` (the default): every link's file the caller may read. \`folder\`: only files in the design's own folder or below it; the other links have no bodies until \`component.update\_links\` reads them. The reply's warnings name each link that was not read. | enum: ` ["all", "folder"] ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Open an autosaved design, replacing the open design, with its file path and as unsaved.",
  "properties": {
    "dir": {
      "default": null,
      "description": "The recovery folder. Default: the app's own; a blank value, or one of 4096 bytes or more, counts as no value.",
      "type": [
        "string",
        "null"
      ]
    },
    "discard": {
      "default": null,
      "description": "Delete the entry once the design is open. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "id": {
      "description": "The entry to open: an `id` from `doc.recovery_list`.",
      "type": "string"
    },
    "linked_bodies": {
      "description": "For a design saved without the bodies of its linked designs, whose copy lacks the bodies\nof a link: which linked design files are read for them, as `doc.open`'s `linked_bodies`.\n`all` (the default): every link's file the caller may read. `folder`: only files in the\ndesign's own folder or below it; the other links have no bodies until\n`component.update_links` reads them. The reply's warnings name each link that was not read.",
      "enum": [
        "all",
        "folder"
      ],
      "type": "string"
    }
  },
  "required": [
    "id"
  ],
  "title": "RecoverParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`doc.recover\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_id ` | ` string ` | Yes | The id the design has from now on: the recovered design took the place of the active one, or got a tab of its own (\`kept\_open\`). |  |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the design has. | minimum: ` 0 `; format: ` "uint" ` |
| ` id ` | ` string ` | Yes | The entry opened. |  |
| ` name ` | ` string ` | Yes | The name the entry was saved under. |  |
| ` path ` | ` string \| null ` | Yes | The design's file, or null when it never had one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` kept_open ` | [` KeptOpen `](#output-json-schema-type-keptopen) \| ` null ` | No | The design left open in its own tab because it has unsaved changes, where the recovered one would have replaced it. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warning ` | ` string \| null ` | No | Where there are no tabs: that the design replaced had unsaved changes, which are gone. |  |
| ` warnings ` | ` array ` of (` string `) | No | The links of a design saved without linked bodies that were not read, or whose file changed, each with why. |  |


### Structure: ` kept_open `

- ` anyOf 1 ` — [` KeptOpen `](#output-json-schema-type-keptopen)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type KeptOpen

` object `

A design a command left open with its unsaved changes, and started another one beside.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_id ` | ` string ` | Yes | Its id, as \`document.list\` gives it: \`document.activate\` shows it. |  |
| ` name ` | ` string ` | Yes | Its name, as its tab shows it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "KeptOpen": {
      "description": "A design a command left open with its unsaved changes, and started another one beside.",
      "properties": {
        "document_id": {
          "description": "Its id, as `document.list` gives it: `document.activate` shows it.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "Its name, as its tab shows it.",
          "type": "string"
        }
      },
      "required": [
        "document_id",
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `doc.recover` returns.",
  "properties": {
    "document_id": {
      "description": "The id the design has from now on: the recovered design took the place of the active one, or\ngot a tab of its own (`kept_open`).",
      "type": "string"
    },
    "errors": {
      "description": "How many of them failed to evaluate.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "features": {
      "description": "How many features the design has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The entry opened.",
      "type": "string"
    },
    "kept_open": {
      "anyOf": [
        {
          "$ref": "#/$defs/KeptOpen"
        },
        {
          "type": "null"
        }
      ],
      "description": "The design left open in its own tab because it has unsaved changes, where the recovered one\nwould have replaced it."
    },
    "name": {
      "description": "The name the entry was saved under.",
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
      "description": "The design's file, or null when it never had one.",
      "type": [
        "string",
        "null"
      ]
    },
    "warning": {
      "description": "Where there are no tabs: that the design replaced had unsaved changes, which are gone.",
      "type": [
        "string",
        "null"
      ]
    },
    "warnings": {
      "description": "The links of a design saved without linked bodies that were not read, or whose file\nchanged, each with why.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "id",
    "document_id",
    "path",
    "name",
    "features",
    "errors"
  ],
  "title": "RecoverResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id (from doc.recovery_list); dir?; discard?: bool (delete the entry once open); linked_bodies?: all|folder (a design saved without the bodies of its linked designs, whose copy lacks a link's bodies: which linked design files are read for them, as doc.open's `linked_bodies`; default all) — opens it with its file path, unsaved; it takes the place of the active design, or in the desktop window a tab of its own where that has unsaved changes (`kept_open` names it) → document_id, the id the design has from now on; warnings name each link not read
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "restore",
  "id": "doc.recover",
  "label": "Recover Design",
  "panel": "",
  "params": "id (from doc.recovery_list); dir?; discard?: bool (delete the entry once open); linked_bodies?: all|folder (a design saved without the bodies of its linked designs, whose copy lacks a link's bodies: which linked design files are read for them, as doc.open's `linked_bodies`; default all) — opens it with its file path, unsaved; it takes the place of the active design, or in the desktop window a tab of its own where that has unsaved changes (`kept_open` names it) → document_id, the id the design has from now on; warnings name each link not read",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | metadata changed | input: modified, output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
