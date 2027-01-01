{
  "referenceBackend": "solidcraft",
  "referenceCategory": "design_notes",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "design_notes.delete",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/design_notes.delete.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/design_notes.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/design_notes.delete.json)

## Input JSON Schema

Delete single notes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ids ` | ` array ` of (` integer `) | Yes | The notes' ids, as \`design\_notes.list\` gives them. |  |


### Structure: ` ids `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete single notes.",
  "properties": {
    "ids": {
      "description": "The notes' ids, as `design_notes.list` gives them.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "ids"
  ],
  "title": "DesignNotesDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

How many notes were deleted, and how many the design still keeps.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` entries ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "How many notes were deleted, and how many the design still keeps.",
  "properties": {
    "deleted": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "entries": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "deleted",
    "entries"
  ],
  "title": "DesignNotesDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
ids: [note ids, from design_notes.list] → deleted, entries: how many are left. One undo step; the design's file keeps them until it is saved
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "design_notes.delete",
  "label": "Delete Design Note",
  "panel": "",
  "params": "ids: [note ids, from design_notes.list] → deleted, entries: how many are left. One undo step; the design's file keeps them until it is saved",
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
