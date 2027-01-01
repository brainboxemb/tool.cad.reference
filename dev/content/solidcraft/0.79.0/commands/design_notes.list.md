{
  "referenceBackend": "solidcraft",
  "referenceCategory": "design_notes",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "design_notes.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/design_notes.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/design_notes.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/design_notes.list.json)

## Input JSON Schema

List the design's notes. No parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the design's notes. No parameters.",
  "title": "DesignNotesListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Whether the design records notes, and the entries it keeps, oldest first.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entries ` | ` array ` of ([` DesignNoteEntry `](#output-json-schema-type-designnoteentry)) | Yes |  |  |
| ` on ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` entries `

- ` Array item ` — [` DesignNoteEntry `](#output-json-schema-type-designnoteentry)

### Referenced types

#### Output JSON Schema type DesignNoteEntry

` object `

One Assistant turn that changed the design, or a note written by hand.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` about ` | ` array ` of (` integer `) | Yes | Features the note is about without having changed them, by id. |  |
| ` added ` | ` array ` of (` integer `) | Yes | Features the turn added, edited and deleted, by id. |  |
| ` agent ` | ` string ` | Yes | The agent's name; empty when it gave none, and for a note written by hand. |  |
| ` at ` | ` integer ` | Yes | When the turn ended: milliseconds since 1970-01-01 00:00 UTC. | minimum: ` 0 `; format: ` "uint64" ` |
| ` deleted ` | ` array ` of (` integer `) | Yes |  |  |
| ` edited ` | ` array ` of (` integer `) | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` parameters ` | ` array ` of ([` DesignNoteParameter `](#output-json-schema-type-designnoteparameter)) | Yes | User parameters the turn changed. |  |
| ` request ` | ` string ` | Yes | What was asked, as typed (at most 500 characters). |  |
| ` text ` | ` string ` | Yes | What was decided and why; empty when nothing was written. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DesignNoteParameter

` object `

A parameter's expression and unit before (\`from\`: none when the turn added it) and after (\`to\`: none when the turn removed it).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` from ` | ` string \| null ` | No |  |  |
| ` from_unit ` | ` string \| null ` | No |  |  |
| ` to ` | ` string \| null ` | No |  |  |
| ` to_unit ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DesignNoteEntry": {
      "description": "One Assistant turn that changed the design, or a note written by hand.",
      "properties": {
        "about": {
          "description": "Features the note is about without having changed them, by id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "added": {
          "description": "Features the turn added, edited and deleted, by id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "agent": {
          "description": "The agent's name; empty when it gave none, and for a note written by hand.",
          "type": "string"
        },
        "at": {
          "description": "When the turn ended: milliseconds since 1970-01-01 00:00 UTC.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "deleted": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "edited": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "parameters": {
          "description": "User parameters the turn changed.",
          "items": {
            "$ref": "#/$defs/DesignNoteParameter"
          },
          "type": "array"
        },
        "request": {
          "description": "What was asked, as typed (at most 500 characters).",
          "type": "string"
        },
        "text": {
          "description": "What was decided and why; empty when nothing was written.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "at",
        "agent",
        "request",
        "text",
        "added",
        "edited",
        "deleted",
        "about",
        "parameters"
      ],
      "type": "object"
    },
    "DesignNoteParameter": {
      "description": "A parameter's expression and unit before (`from`: none when the turn added it) and after (`to`:\nnone when the turn removed it).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "type": [
            "string",
            "null"
          ]
        },
        "from_unit": {
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "type": "string"
        },
        "to": {
          "type": [
            "string",
            "null"
          ]
        },
        "to_unit": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Whether the design records notes, and the entries it keeps, oldest first.",
  "properties": {
    "entries": {
      "items": {
        "$ref": "#/$defs/DesignNoteEntry"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on": {
      "type": "boolean"
    }
  },
  "required": [
    "on",
    "entries"
  ],
  "title": "DesignNotesList",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → on, entries: [{id, at: ms since 1970 UTC, agent, request, text, added, edited, deleted: [feature ids], about: [feature ids it names without changing them], parameters: [{name, from?, from_unit?, to?, to_unit?}]}], oldest first
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "design_notes.list",
  "label": "List Saved Notes",
  "panel": "",
  "params": "no parameters → on, entries: [{id, at: ms since 1970 UTC, agent, request, text, added, edited, deleted: [feature ids], about: [feature ids it names without changing them], parameters: [{name, from?, from_unit?, to?, to_unit?}]}], oldest first",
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
| 0.75.0 | metadata changed | output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
