{
  "referenceBackend": "solidcraft",
  "referenceCategory": "design_notes",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "design_notes.update",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/design_notes.update.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/design_notes.update.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/design_notes.update.json)

## Input JSON Schema

Change a note. What is left out stays as it is.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The note's id, as \`design\_notes.list\` gives it. | minimum: ` 0 `; format: ` "uint64" ` |
| ` features ` | ` array \| null ` | No | The features it is about, by id; those the turn itself changed stay listed as such. | default: ` null ` |
| ` request ` | ` string \| null ` | No | What was asked. | default: ` null ` |
| ` text ` | ` string \| null ` | No | What was decided and why (at most 4000 characters; a longer text is refused). | default: ` null ` |


### Structure: ` features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a note. What is left out stays as it is.",
  "properties": {
    "features": {
      "default": null,
      "description": "The features it is about, by id; those the turn itself changed stay listed as such.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "id": {
      "description": "The note's id, as `design_notes.list` gives it.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "request": {
      "default": null,
      "description": "What was asked.",
      "type": [
        "string",
        "null"
      ]
    },
    "text": {
      "default": null,
      "description": "What was decided and why (at most 4000 characters; a longer text is refused).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "id"
  ],
  "title": "DesignNotesUpdateParams",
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
id, text?: what was decided and why (at most 4000 characters), request?: what was asked, features?: [feature ids it is about] → entry. What is left out stays; the features and parameters the turn changed always stay
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "design_notes.update",
  "label": "Edit Design Note",
  "panel": "",
  "params": "id, text?: what was decided and why (at most 4000 characters), request?: what was asked, features?: [feature ids it is about] → entry. What is left out stays; the features and parameters the turn changed always stay",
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
