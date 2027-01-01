{
  "referenceBackend": "solidcraft",
  "referenceCategory": "design_notes",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "design_notes.clear",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/design_notes.clear.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/design_notes.clear.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/design_notes.clear.json)

## Input JSON Schema

Delete every entry of the design's notes. No parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete every entry of the design's notes. No parameters.",
  "title": "DesignNotesClearParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`design\_notes.clear\` deleted, and whether the design still records notes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` integer ` | Yes | How many entries were deleted. | minimum: ` 0 `; format: ` "uint" ` |
| ` on ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `design_notes.clear` deleted, and whether the design still records notes.",
  "properties": {
    "deleted": {
      "description": "How many entries were deleted.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "deleted",
    "on"
  ],
  "title": "DesignNotesCleared",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters: deletes every entry of the design's notes as one undo step (none when there are none); recording stays on or off as it was → deleted: how many, on. The design's file keeps them until it is saved
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "design_notes.clear",
  "label": "Delete Saved Notes",
  "panel": "",
  "params": "no parameters: deletes every entry of the design's notes as one undo step (none when there are none); recording stays on or off as it was → deleted: how many, on. The design's file keeps them until it is saved",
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
