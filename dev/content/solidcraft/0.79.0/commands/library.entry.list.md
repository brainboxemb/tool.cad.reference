{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.entry.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.entry.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.entry.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.entry.list.json)

## Input JSON Schema

List one library's entries, refused ones included. Reads no files: it answers from what the session holds.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` library ` | ` string ` | Yes | The library's id, as \`library.places.list\` gives it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List one library's entries, refused ones included. Reads no files: it answers from what the\nsession holds.",
  "properties": {
    "library": {
      "description": "The library's id, as `library.places.list` gives it.",
      "type": "string"
    }
  },
  "required": [
    "library"
  ],
  "title": "LibraryEntryListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.entry.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` available ` | ` boolean ` | Yes | Whether its entries are used. |  |
| ` entries ` | ` array ` of ([` ListedEntry `](#output-json-schema-type-listedentry)) | Yes | Every entry file, refused ones included. |  |
| ` library ` | ` string ` | Yes | The library's id. |  |
| ` why ` | ` string \| null ` | Yes | Why it isn't used. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` entries `

- ` Array item ` — [` ListedEntry `](#output-json-schema-type-listedentry)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ListedEntry

` object `

One entry as its library lists it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` file ` | ` string ` | Yes | Its file, from the library's folder. |  |
| ` id ` | ` string \| null ` | Yes | Its id; none when the file can't be used. |  |
| ` kind ` | ` string ` | Yes | \`material\` or \`appearance\`: the folder it is in. |  |
| ` name ` | ` string \| null ` | Yes |  |  |
| ` revision ` | ` string \| null ` | Yes | Its revision, as \`library.entry.edit\` and \`.remove\` take it. |  |
| ` why ` | ` string \| null ` | Yes | Why it can't be used. |  |
| ` favorite ` | ` boolean ` | No | A material entry the user starred (\`library.entry.favorite\`); absent otherwise. A starred appearance is a Render library favourite, by its look. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ListedEntry": {
      "description": "One entry as its library lists it.",
      "properties": {
        "favorite": {
          "description": "A material entry the user starred (`library.entry.favorite`); absent otherwise. A starred\nappearance is a Render library favourite, by its look.",
          "type": "boolean"
        },
        "file": {
          "description": "Its file, from the library's folder.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Its id; none when the file can't be used.",
          "type": [
            "string",
            "null"
          ]
        },
        "kind": {
          "description": "`material` or `appearance`: the folder it is in.",
          "type": "string"
        },
        "name": {
          "type": [
            "string",
            "null"
          ]
        },
        "revision": {
          "description": "Its revision, as `library.entry.edit` and `.remove` take it.",
          "type": [
            "string",
            "null"
          ]
        },
        "why": {
          "description": "Why it can't be used.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "revision",
        "kind",
        "name",
        "file",
        "why"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `library.entry.list` returns.",
  "properties": {
    "available": {
      "description": "Whether its entries are used.",
      "type": "boolean"
    },
    "entries": {
      "description": "Every entry file, refused ones included.",
      "items": {
        "$ref": "#/$defs/ListedEntry"
      },
      "type": "array"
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
    "why": {
      "description": "Why it isn't used.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "library",
    "available",
    "why",
    "entries"
  ],
  "title": "LibraryEntriesListed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
library: id → entries: [{id, revision, kind, name, file, why}], refused ones with why; reads no files
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "library.entry.list",
  "label": "List Library Entries",
  "panel": "",
  "params": "library: id → entries: [{id, revision, kind, name, file, why}], refused ones with why; reads no files",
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
