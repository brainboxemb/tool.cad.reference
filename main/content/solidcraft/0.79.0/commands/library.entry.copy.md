{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.entry.copy",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.entry.copy.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.entry.copy.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.entry.copy.json)

## Input JSON Schema

Copy an entry into a library, under a new id there.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes | The entry's id, in any library, the built-in one too. |  |
| ` to ` | ` string ` | Yes | The id of the library it is copied to. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copy an entry into a library, under a new id there.",
  "properties": {
    "entry": {
      "description": "The entry's id, in any library, the built-in one too.",
      "type": "string"
    },
    "to": {
      "description": "The id of the library it is copied to.",
      "type": "string"
    }
  },
  "required": [
    "entry",
    "to"
  ],
  "title": "LibraryEntryCopyParams",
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
entry: id (any library, the built-in one too), to: a library id; a new entry there under a new id, with the same values and provenance
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "copy",
  "id": "library.entry.copy",
  "label": "Copy Library Entry",
  "panel": "",
  "params": "entry: id (any library, the built-in one too), to: a library id; a new entry there under a new id, with the same values and provenance",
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
