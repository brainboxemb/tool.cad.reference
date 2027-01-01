{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.create",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.create.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.create.json)

## Input JSON Schema

Make a new library in a listed place.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The library's name: 1 to 128 bytes, without surrounding spaces or control characters. |  |
| ` place ` | ` string ` | Yes | A listed place's folder, as \`library.places.list\` gives it. In a folder place the library gets a new subfolder named after it; a library place's own folder must be empty. |  |
| ` provenance ` | ` object ` | No | Where its entries come from, saved in the library's manifest. Default: user-provided. | default: ` {"license": "LicenseRef-User-Provided"} ` |


### Structure: ` provenance `

- ` author ` — ` string `: Who made it: 1 to 256 bytes, without surrounding spaces or control characters.
- ` license ` — ` string ` (required in this object): Its licence, such as an SPDX expression: 1 to 128 bytes, without surrounding spaces or control characters.
- ` source_url ` — ` string `: Where it was published: 1 to 2048 bytes, without surrounding spaces or control characters.

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make a new library in a listed place.",
  "properties": {
    "name": {
      "description": "The library's name: 1 to 128 bytes, without surrounding spaces or control characters.",
      "type": "string"
    },
    "place": {
      "description": "A listed place's folder, as `library.places.list` gives it. In a folder place the library\ngets a new subfolder named after it; a library place's own folder must be empty.",
      "type": "string"
    },
    "provenance": {
      "additionalProperties": false,
      "default": {
        "license": "LicenseRef-User-Provided"
      },
      "description": "Where its entries come from, saved in the library's manifest. Default: user-provided.",
      "properties": {
        "author": {
          "description": "Who made it: 1 to 256 bytes, without surrounding spaces or control characters.",
          "type": "string"
        },
        "license": {
          "description": "Its licence, such as an SPDX expression: 1 to 128 bytes, without surrounding spaces or control characters.",
          "type": "string"
        },
        "source_url": {
          "description": "Where it was published: 1 to 2048 bytes, without surrounding spaces or control characters.",
          "type": "string"
        }
      },
      "required": [
        "license"
      ],
      "type": "object"
    }
  },
  "required": [
    "place",
    "name"
  ],
  "title": "LibraryCreateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.create\` and the \`library.entry.\*\` writes return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` file ` | ` string ` | Yes | The file written, from the library's folder, with \`/\` between names (for a removal: where it moved). |  |
| ` library ` | ` string ` | Yes | The library's id. |  |
| ` entry ` | ` string \| null ` | No | The entry's id, for an entry's write. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` revision ` | ` string \| null ` | No | The entry's revision after the write (for a removal: the one removed). |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `library.create` and the `library.entry.*` writes return.",
  "properties": {
    "entry": {
      "description": "The entry's id, for an entry's write.",
      "type": [
        "string",
        "null"
      ]
    },
    "file": {
      "description": "The file written, from the library's folder, with `/` between names (for a removal: where\nit moved).",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "library": {
      "description": "The library's id.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "revision": {
      "description": "The entry's revision after the write (for a removal: the one removed).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "library",
    "file"
  ],
  "title": "LibraryWritten",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
place: a listed place's folder, name: 1-128 bytes, provenance?; a new library folder there (in a library place, that folder, which must be empty); never in a read-only place
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "new",
  "id": "library.create",
  "label": "New Library",
  "panel": "",
  "params": "place: a listed place's folder, name: 1-128 bytes, provenance?; a new library folder there (in a library place, that folder, which must be empty); never in a read-only place",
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
