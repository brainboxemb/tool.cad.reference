{
  "referenceBackend": "solidcraft",
  "referenceCategory": "note",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "note.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/note.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/note.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/note.list.json)

## Input JSON Schema

List the design's notes (takes nothing).


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the design's notes (takes nothing).",
  "title": "NoteListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`note.list\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` notes ` | ` array ` of ([` NoteItem `](#output-json-schema-type-noteitem)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` notes `

- ` Array item ` — [` NoteItem `](#output-json-schema-type-noteitem)

### Referenced types

#### Output JSON Schema type NoteItem

` object `

One note as \`note.list\` returns it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor ` | ` array ` of (` number `) | Yes | The anchor point \`\[x, y, z\]\` (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` component ` | ` integer ` | Yes | The component it belongs to (0 = the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` hidden ` | ` boolean ` | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` text ` | ` string ` | Yes |  |  |
| ` color ` | ` string \| null ` | No | The colour its callout is filled with, when it has one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` plane ` | ` integer \| null ` | No | The annotation plane it lies on, when it has one. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "NoteItem": {
      "description": "One note as `note.list` returns it.",
      "properties": {
        "anchor": {
          "description": "The anchor point `[x, y, z]` (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "color": {
          "description": "The colour its callout is filled with, when it has one.",
          "type": [
            "string",
            "null"
          ]
        },
        "component": {
          "description": "The component it belongs to (0 = the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hidden": {
          "type": "boolean"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "plane": {
          "description": "The annotation plane it lies on, when it has one.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "anchor",
        "text",
        "hidden",
        "component"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of `note.list`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "notes": {
      "items": {
        "$ref": "#/$defs/NoteItem"
      },
      "type": "array"
    }
  },
  "required": [
    "notes"
  ],
  "title": "NotesList",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ notes: [{id, anchor: [x,y,z], text, hidden, component, plane?, color?}] in creation order
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "note.list",
  "label": "List Notes",
  "panel": "",
  "params": "→ notes: [{id, anchor: [x,y,z], text, hidden, component, plane?, color?}] in creation order",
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
| 0.77.0 | metadata changed | output: modified |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | metadata changed | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
