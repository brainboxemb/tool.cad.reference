{
  "referenceBackend": "solidcraft",
  "referenceCategory": "design_notes",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "design_notes.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/design_notes.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/design_notes.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/design_notes.add.json)

## Input JSON Schema

Write a note: a reason, and the features it is about.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` text ` | ` string ` | Yes | What was decided and why (at most 4000 characters; a longer text is refused). |  |
| ` features ` | ` array ` of (` integer `) | No | The features it is about, by id. | default: ` [] ` |


### Structure: ` features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Write a note: a reason, and the features it is about.",
  "properties": {
    "features": {
      "default": [],
      "description": "The features it is about, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "text": {
      "description": "What was decided and why (at most 4000 characters; a longer text is refused).",
      "type": "string"
    }
  },
  "required": [
    "text"
  ],
  "title": "DesignNotesAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The note as it is now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | [` DesignNoteEntry `](#output-json-schema-type-designnoteentry) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
  "description": "The note as it is now.",
  "properties": {
    "entry": {
      "$ref": "#/$defs/DesignNoteEntry"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "entry"
  ],
  "title": "DesignNotesWritten",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
text: what was decided and why (at most 4000 characters), features?: [feature ids it is about] → entry. While the Assistant answers a message, the text becomes the reason in that message's own entry
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drawing_note",
  "id": "design_notes.add",
  "label": "Add Design Note",
  "panel": "",
  "params": "text: what was decided and why (at most 4000 characters), features?: [feature ids it is about] → entry. While the Assistant answers a message, the text becomes the reason in that message's own entry",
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
| 0.75.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
