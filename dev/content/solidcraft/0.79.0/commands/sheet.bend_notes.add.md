{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sheet",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sheet.bend_notes.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sheet.bend_notes.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sheet.bend_notes.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sheet.bend_notes.add.json)

## Input JSON Schema

Add a note on every bend of a sheet-metal body, as one undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No | The sheet-metal body (default: the last one). | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Add a note on every bend of a sheet-metal body, as one undo step.",
  "properties": {
    "body": {
      "default": null,
      "description": "The sheet-metal body (default: the last one).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "BendNotesAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`sheet.bend\_notes.add\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` notes ` | ` array ` of (` integer `) | Yes | The new notes' ids, in the bend table's order. A bend that already has a note gets none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` notes `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of `sheet.bend_notes.add`.",
  "properties": {
    "body": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "notes": {
      "description": "The new notes' ids, in the bend table's order. A bend that already has a note gets none.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "body",
    "notes"
  ],
  "title": "BendNotesAdded",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: a sheet metal body (default: the last one) → body, notes: [id] (one per bend that has none yet, in the bend table's order; one undo step)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drawing_note",
  "id": "sheet.bend_notes.add",
  "label": "Bend Notes",
  "panel": "",
  "params": "body?: a sheet metal body (default: the last one) → body, notes: [id] (one per bend that has none yet, in the bend table's order; one undo step)",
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
