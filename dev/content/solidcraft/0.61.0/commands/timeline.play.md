{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "timeline.play",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/timeline.play.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/timeline.play.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/timeline.play.json)

Play History

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` PlaybackAction `](#input-json-schema-type-playbackaction) | No | Omit to toggle; explicit play/stop requests are idempotent. | default: ` "toggle" ` |


### Referenced types

#### Input JSON Schema type PlaybackAction

` string `

Display-only timeline playback requests. The connected UI owns the animation clock. enum: ` ["toggle", "play", "stop"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "PlaybackAction": {
      "description": "Display-only timeline playback requests. The connected UI owns the animation clock.",
      "enum": [
        "toggle",
        "play",
        "stop"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "action": {
      "$ref": "#/$defs/PlaybackAction",
      "default": "toggle",
      "description": "Omit to toggle; explicit play/stop requests are idempotent."
    }
  },
  "title": "TimelinePlayParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` PlaybackAction `](#output-json-schema-type-playbackaction) | Yes | Validated display request. A connected UI applies it; a headless engine has no clock. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Referenced types

#### Output JSON Schema type PlaybackAction

` string `

Display-only timeline playback requests. The connected UI owns the animation clock. enum: ` ["toggle", "play", "stop"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PlaybackAction": {
      "description": "Display-only timeline playback requests. The connected UI owns the animation clock.",
      "enum": [
        "toggle",
        "play",
        "stop"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "action": {
      "$ref": "#/$defs/PlaybackAction",
      "description": "Validated display request. A connected UI applies it; a headless engine has no clock."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "title": "TimelinePlayResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
action?: toggle|play|stop (default toggle) → action: validated display request; the connected UI plays from the marker to the end with a half-second pause per rebuilt step. Headless callers only validate the request; no dialog, document edit or animation clock is created
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "timeline_play",
  "id": "timeline.play",
  "label": "Play History",
  "panel": "HISTORY",
  "params": "action?: toggle|play|stop (default toggle) → action: validated display request; the connected UI plays from the marker to the end with a half-second pause per rebuilt step. Headless callers only validate the request; no dialog, document edit or animation clock is created",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "INSPECT"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/timeline.play.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/timeline.play.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/timeline.play.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/timeline.play.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/timeline.play.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/timeline.play.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/timeline.play.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/timeline.play.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/timeline.play.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/timeline.play.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/timeline.play.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
