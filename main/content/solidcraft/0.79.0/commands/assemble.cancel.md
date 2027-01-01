{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assemble",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "assemble.cancel",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/assemble.cancel.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/assemble.cancel.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/assemble.cancel.json)

## Input JSON Schema

No parameters: an empty object, as the handlers take it.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "No parameters: an empty object, as the handlers take it.",
  "title": "NoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`assemble.begin\`, \`assemble.finish\` and \`assemble.cancel\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` assembling ` | ` boolean ` | Yes | Whether Assemble mode is open now. |  |
| ` steps ` | ` integer ` | Yes | How many changes were made in the mode: kept as one undo step by Finish, dropped by Cancel; 0 from Begin. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `assemble.begin`, `assemble.finish` and `assemble.cancel` return.",
  "properties": {
    "assembling": {
      "description": "Whether Assemble mode is open now.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "steps": {
      "description": "How many changes were made in the mode: kept as one undo step by Finish, dropped by\nCancel; 0 from Begin.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "assembling",
    "steps"
  ],
  "title": "ModeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Leaves Assemble mode without keeping what changed in it: every part goes back to where it was when the mode began, as one step that Undo brings back. Refused when the undo history no longer leads back there (use Undo instead).
```

```json
{
  "disabled_reason": "not in Assemble mode (Assemble Mode first)",
  "enabled": false,
  "icon": "sketch_cancel",
  "id": "assemble.cancel",
  "label": "Cancel Assemble",
  "panel": "",
  "params": "Leaves Assemble mode without keeping what changed in it: every part goes back to where it was when the mode began, as one step that Undo brings back. Refused when the undo history no longer leads back there (use Undo instead).",
  "ribbon": [
    {
      "group": "Finish Assemble",
      "in_menu": false,
      "label": "Cancel",
      "tab": "Assemble Mode"
    }
  ],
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
