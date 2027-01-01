{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.entry.status",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.entry.status.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.entry.status.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.entry.status.json)

## Input JSON Schema

Say whether each of this design's copies of library entries is up to date, compared with the libraries the session holds. Reads no files and changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` looks ` | ` boolean \| null ` | No | Also the looks on bodies, faces and components copied from a library. Default: true, or false when \`materials\` is given. | default: ` null ` |
| ` materials ` | ` array \| null ` | No | Only these design materials, by name (at most 1000), each one copied from a library. Default: every design material copied from a library. | default: ` null ` |


### Structure: ` materials `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Say whether each of this design's copies of library entries is up to date, compared with the\nlibraries the session holds. Reads no files and changes nothing.",
  "properties": {
    "looks": {
      "default": null,
      "description": "Also the looks on bodies, faces and components copied from a library. Default: true, or\nfalse when `materials` is given.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "materials": {
      "default": null,
      "description": "Only these design materials, by name (at most 1000), each one copied from a library.\nDefault: every design material copied from a library.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "LibraryEntryStatusParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.entry.status\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` copies ` | ` array ` of ([` LibraryCopy `](#output-json-schema-type-librarycopy)) | Yes | Every copy asked about: the design materials, then each look copied from a library once with the number of bodies, faces and components that show it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` copies `

- ` Array item ` — [` LibraryCopy `](#output-json-schema-type-librarycopy)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type LibraryCopy

` object `

One copy of a library entry in the design, and how it compares with the entry now.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string \| null ` | Yes | The entry it was copied from, as its receipt says; none when the receipt was damaged. |  |
| ` kind ` | ` string ` | Yes | \`material\` (a design material) or \`appearance\` (a look on bodies, faces or components). |  |
| ` name ` | ` string ` | Yes | The design material's name, or the look's. |  |
| ` revision ` | ` string \| null ` | Yes | The entry's revision when it was copied. |  |
| ` state ` | ` string ` | Yes | \`up\_to\_date\`; \`changed\_here\` (changed in this design since it was copied); \`out\_of\_date\` (the library has a newer revision); \`entry\_missing\` (its library is used but no longer has it); \`library\_unavailable\`; \`library\_not\_listed\` (no listed place holds its library); or \`receipt\_damaged\` (the file held a receipt in a shape no receipt has, so it isn't trusted). |  |
| ` changed_here_too ` | ` boolean \| null ` | No | For \`out\_of\_date\`: whether the copy was changed in this design too. |  |
| ` current_revision ` | ` string \| null ` | No | The entry's revision now, when its library has it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` targets ` | ` integer \| null ` | No | How many bodies, faces and components show the look (looks only). | minimum: ` 0 `; format: ` "uint" ` |
| ` why ` | ` string \| null ` | No | Why it can't be compared with its entry, in words. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LibraryCopy": {
      "description": "One copy of a library entry in the design, and how it compares with the entry now.",
      "properties": {
        "changed_here_too": {
          "description": "For `out_of_date`: whether the copy was changed in this design too.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "current_revision": {
          "description": "The entry's revision now, when its library has it.",
          "type": [
            "string",
            "null"
          ]
        },
        "entry": {
          "description": "The entry it was copied from, as its receipt says; none when the receipt was damaged.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "`material` (a design material) or `appearance` (a look on bodies, faces or components).",
          "type": "string"
        },
        "name": {
          "description": "The design material's name, or the look's.",
          "type": "string"
        },
        "revision": {
          "description": "The entry's revision when it was copied.",
          "type": [
            "string",
            "null"
          ]
        },
        "state": {
          "description": "`up_to_date`; `changed_here` (changed in this design since it was copied); `out_of_date`\n(the library has a newer revision); `entry_missing` (its library is used but no longer\nhas it); `library_unavailable`; `library_not_listed` (no listed place holds its library);\nor `receipt_damaged` (the file held a receipt in a shape no receipt has, so it isn't trusted).",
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
        "why": {
          "description": "Why it can't be compared with its entry, in words.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "kind",
        "name",
        "entry",
        "revision",
        "state"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `library.entry.status` returns.",
  "properties": {
    "copies": {
      "description": "Every copy asked about: the design materials, then each look copied from a library once\nwith the number of bodies, faces and components that show it.",
      "items": {
        "$ref": "#/$defs/LibraryCopy"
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
  "title": "LibraryCopiesStatus",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
materials?: [design material names], looks? (default: true without materials) → copies: [{kind, name, targets?, entry, revision, state, changed_here_too?, current_revision?, why?}], each design material and look copied from a library (material.assign / appearance.assign with entry); state up_to_date | changed_here | out_of_date | entry_missing | library_unavailable | library_not_listed | receipt_damaged; reads no files
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "library.entry.status",
  "label": "Check Library Copies",
  "panel": "",
  "params": "materials?: [design material names], looks? (default: true without materials) → copies: [{kind, name, targets?, entry, revision, state, changed_here_too?, current_revision?, why?}], each design material and look copied from a library (material.assign / appearance.assign with entry); state up_to_date | changed_here | out_of_date | entry_missing | library_unavailable | library_not_listed | receipt_damaged; reads no files",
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
