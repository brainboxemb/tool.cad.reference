{
  "referenceBackend": "solidcraft",
  "referenceCategory": "bend_note",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "bend_note.delete",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/bend_note.delete.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/bend_note.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/bend_note.delete.json)

## Input JSON Schema

Delete a bend note: its placement only, never the bend.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The note's id. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete a bend note: its placement only, never the bend.",
  "properties": {
    "id": {
      "description": "The note's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "id"
  ],
  "title": "BendNoteDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`bend\_note.delete\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of `bend_note.delete`.",
  "properties": {
    "deleted": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "deleted"
  ],
  "title": "BendNoteDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: bend note id (removes the note's placement; the bend is untouched) → deleted
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "bend_note.delete",
  "label": "Delete Bend Note",
  "panel": "",
  "params": "id: bend note id (removes the note's placement; the bend is untouched) → deleted",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
