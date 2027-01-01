{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.entry.update",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.entry.update.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.entry.update.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.entry.update.json)

## Input JSON Schema

Replace copies' values with their library entries' current ones, in one undo step. A copy changed in this design is replaced only with \`discard\_changes\`; one whose entry can't be read is refused with the reason.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all ` | ` boolean ` | No | Every copy in the design. Default: false. | default: ` false ` |
| ` discard_changes ` | ` boolean ` | No | Replace the changes made in this design too. Default: false, so a copy changed here is refused. | default: ` false ` |
| ` looks ` | ` array ` of (` string `) | No | Looks copied from a library, by the entry's id (at most 1000): every body, face and component that shows a copy of it gets the entry's look now. | default: ` [] ` |
| ` materials ` | ` array ` of (` string `) | No | Design materials copied from a library, by name (at most 1000). Their names, bodies and uses stay. | default: ` [] ` |


### Structure: ` looks `

- ` Array item ` — ` string `

### Structure: ` materials `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Replace copies' values with their library entries' current ones, in one undo step. A copy\nchanged in this design is replaced only with `discard_changes`; one whose entry can't be read\nis refused with the reason.",
  "properties": {
    "all": {
      "default": false,
      "description": "Every copy in the design. Default: false.",
      "type": "boolean"
    },
    "discard_changes": {
      "default": false,
      "description": "Replace the changes made in this design too. Default: false, so a copy changed here is refused.",
      "type": "boolean"
    },
    "looks": {
      "default": [],
      "description": "Looks copied from a library, by the entry's id (at most 1000): every body, face and\ncomponent that shows a copy of it gets the entry's look now.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "materials": {
      "default": [],
      "description": "Design materials copied from a library, by name (at most 1000). Their names, bodies and\nuses stay.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "LibraryEntryUpdateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.entry.update\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` copies ` | ` array ` of ([` UpdatedCopy `](#output-json-schema-type-updatedcopy)) | Yes | Every copy asked about, updated or already up to date. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` copies `

- ` Array item ` — [` UpdatedCopy `](#output-json-schema-type-updatedcopy)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type UpdatedCopy

` object `

One copy \`library.entry.update\` looked at.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes | The entry it is a copy of. |  |
| ` kind ` | ` string ` | Yes | \`material\` or \`appearance\`. |  |
| ` name ` | ` string ` | Yes | The design material's name, or the look's. |  |
| ` revision ` | ` string ` | Yes | The entry's revision the copy holds now. |  |
| ` updated ` | ` boolean ` | Yes | Whether its values changed; false when it was up to date already. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` targets ` | ` integer \| null ` | No | How many bodies, faces and components show the look (looks only). | minimum: ` 0 `; format: ` "uint" ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "UpdatedCopy": {
      "description": "One copy `library.entry.update` looked at.",
      "properties": {
        "entry": {
          "description": "The entry it is a copy of.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "`material` or `appearance`.",
          "type": "string"
        },
        "name": {
          "description": "The design material's name, or the look's.",
          "type": "string"
        },
        "revision": {
          "description": "The entry's revision the copy holds now.",
          "type": "string"
        },
        "targets": {
          "description": "How many bodies, faces and components show the look (looks only).",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "updated": {
          "description": "Whether its values changed; false when it was up to date already.",
          "type": "boolean"
        }
      },
      "required": [
        "kind",
        "name",
        "entry",
        "revision",
        "updated"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `library.entry.update` returns.",
  "properties": {
    "copies": {
      "description": "Every copy asked about, updated or already up to date.",
      "items": {
        "$ref": "#/$defs/UpdatedCopy"
      },
      "type": "array"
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
    }
  },
  "required": [
    "copies"
  ],
  "title": "LibraryCopiesUpdated",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
materials?: [design material names], looks?: [entry ids], all?: bool, discard_changes? false: each copy takes its entry's current values and receipt in one undo step; names, bodies and uses stay; a copy changed in this design needs discard_changes; one whose entry can't be used is refused with why
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "update",
  "id": "library.entry.update",
  "label": "Update from Library",
  "panel": "",
  "params": "materials?: [design material names], looks?: [entry ids], all?: bool, discard_changes? false: each copy takes its entry's current values and receipt in one undo step; names, bodies and uses stay; a copy changed in this design needs discard_changes; one whose entry can't be used is refused with why",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
