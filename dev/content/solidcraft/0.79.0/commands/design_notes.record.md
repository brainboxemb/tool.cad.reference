{
  "referenceBackend": "solidcraft",
  "referenceCategory": "design_notes",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "design_notes.record",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/design_notes.record.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/design_notes.record.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/design_notes.record.json)

## Input JSON Schema

Turn recording of design notes on or off, or read whether it is on.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean \| null ` | No | True: record an entry at the end of each Assistant turn that changes the design; false: stop. Without it the setting is only read. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turn recording of design notes on or off, or read whether it is on.",
  "properties": {
    "on": {
      "default": null,
      "description": "True: record an entry at the end of each Assistant turn that changes the design; false:\nstop. Without it the setting is only read.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "DesignNotesRecordParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Whether the design records notes, and how many entries it keeps.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entries ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` on ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Whether the design records notes, and how many entries it keeps.",
  "properties": {
    "entries": {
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
    "on",
    "entries"
  ],
  "title": "DesignNotesRecord",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
on?: bool (true: each Assistant turn that changes the design adds an entry to the design's notes: the time, the request, the features and parameters it changed; false: stop; neither: reads it) → on, entries: how many the design keeps. Saved with the design; off by default
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drawing_note",
  "id": "design_notes.record",
  "label": "Save Notes",
  "panel": "",
  "params": "on?: bool (true: each Assistant turn that changes the design adds an entry to the design's notes: the time, the request, the features and parameters it changed; false: stop; neither: reads it) → on, entries: how many the design keeps. Saved with the design; off by default",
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
