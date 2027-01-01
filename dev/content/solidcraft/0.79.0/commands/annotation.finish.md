{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.finish",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.finish.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.finish.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.finish.json)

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

What \`annotation.begin\`, \`annotation.finish\` and \`annotation.cancel\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` annotating ` | ` boolean ` | Yes | Whether Annotate mode is open now. |  |
| ` plane ` | ` integer \| null ` | Yes | Its active annotation plane. | minimum: ` 0 `; format: ` "uint64" ` |
| ` steps ` | ` integer ` | Yes | The changes made in the mode that Finish kept as one step, or Cancel took back. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `annotation.begin`, `annotation.finish` and `annotation.cancel` return.",
  "properties": {
    "annotating": {
      "description": "Whether Annotate mode is open now.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "plane": {
      "description": "Its active annotation plane.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "steps": {
      "description": "The changes made in the mode that Finish kept as one step, or Cancel took back.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "annotating",
    "plane",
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
Leaves Annotate mode, keeping what it did as one undo step → steps: how many changes were made in it.
```

```json
{
  "disabled_reason": "not in Annotate mode (Annotate first)",
  "enabled": false,
  "icon": "finish",
  "id": "annotation.finish",
  "label": "Finish Annotate",
  "panel": "",
  "params": "Leaves Annotate mode, keeping what it did as one undo step → steps: how many changes were made in it.",
  "ribbon": [
    {
      "group": "Finish Annotate",
      "in_menu": false,
      "label": "Finish",
      "tab": "Annotate"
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
