{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.entry.picks",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.entry.picks.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.entry.picks.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.entry.picks.json)

## Input JSON Schema

List the user's starred material entries and the entries copied into a design most recently, each with whether the session's libraries can use it now. Reads no files.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the user's starred material entries and the entries copied into a design most recently,\neach with whether the session's libraries can use it now. Reads no files.",
  "title": "LibraryEntryPicksParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.entry.picks\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` favorites ` | ` array ` of ([` LibraryPick `](#output-json-schema-type-librarypick)) | Yes | The starred material entries, by id. |  |
| ` recent ` | ` array ` of ([` LibraryPick `](#output-json-schema-type-librarypick)) | Yes | The entries copied into a design (\`material.assign\`, \`appearance.assign\` with \`entry\`), newest first. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` favorites `

- ` Array item ` — [` LibraryPick `](#output-json-schema-type-librarypick)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` recent `

- ` Array item ` — [` LibraryPick `](#output-json-schema-type-librarypick)

### Referenced types

#### Output JSON Schema type LibraryPick

` object `

One kept pick. One that can't be used now is listed with why, never left out.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes |  |  |
| ` kind ` | ` string \| null ` | Yes | \`material\` or \`appearance\`, when the entry can be used. |  |
| ` name ` | ` string \| null ` | Yes |  |  |
| ` state ` | ` string ` | Yes | \`usable\`, \`entry\_missing\`, \`library\_unavailable\` or \`library\_not\_listed\`, as \`library.entry.status\` words them. |  |
| ` why ` | ` string \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LibraryPick": {
      "description": "One kept pick. One that can't be used now is listed with why, never left out.",
      "properties": {
        "entry": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "`material` or `appearance`, when the entry can be used.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "type": [
            "string",
            "null"
          ]
        },
        "state": {
          "description": "`usable`, `entry_missing`, `library_unavailable` or `library_not_listed`, as\n`library.entry.status` words them.",
          "type": "string"
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "entry",
        "kind",
        "name",
        "state",
        "why"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `library.entry.picks` returns.",
  "properties": {
    "favorites": {
      "description": "The starred material entries, by id.",
      "items": {
        "$ref": "#/$defs/LibraryPick"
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
    },
    "recent": {
      "description": "The entries copied into a design (`material.assign`, `appearance.assign` with `entry`),\nnewest first.",
      "items": {
        "$ref": "#/$defs/LibraryPick"
      },
      "type": "array"
    }
  },
  "required": [
    "favorites",
    "recent"
  ],
  "title": "LibraryPicksListed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ favorites: [{entry, kind, name, state, why}] (starred material entries), recent: [...] (entries copied into a design, newest first); state usable | entry_missing | library_unavailable | library_not_listed; none is left out; reads no files
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "library.entry.picks",
  "label": "List Starred and Recent Library Entries",
  "panel": "",
  "params": "→ favorites: [{entry, kind, name, state, why}] (starred material entries), recent: [...] (entries copied into a design, newest first); state usable | entry_missing | library_unavailable | library_not_listed; none is left out; reads no files",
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
