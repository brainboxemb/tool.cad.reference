{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "plugin.screen_run",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/plugin.screen_run.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/plugin.screen_run.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/plugin.screen_run.json)

## Input JSON Schema

Start, pause or stop a live-screen plugin's screen in the app.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` ScreenAction `](#input-json-schema-type-screenaction) | Yes | \`play\`: run it on the face \`plugin.screen\` marked and give it the keys (it goes on where it was paused); \`pause\`: take the keys back and pause it; \`stop\`: stop it and forget its face. |  |
| ` plugin ` | ` string ` | Yes | The plugin, by id. |  |


### Referenced types

#### Input JSON Schema type ScreenAction

` string `

What \`plugin.screen\_run\` does. enum: ` ["play", "pause", "stop"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ScreenAction": {
      "description": "What `plugin.screen_run` does.",
      "enum": [
        "play",
        "pause",
        "stop"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Start, pause or stop a live-screen plugin's screen in the app.",
  "properties": {
    "action": {
      "$ref": "#/$defs/ScreenAction",
      "description": "`play`: run it on the face `plugin.screen` marked and give it the keys (it goes on where it\nwas paused); `pause`: take the keys back and pause it; `stop`: stop it and forget its face."
    },
    "plugin": {
      "description": "The plugin, by id.",
      "type": "string"
    }
  },
  "required": [
    "plugin",
    "action"
  ],
  "title": "ScreenRunParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`plugin.screen\_run\` returns: the request, which the app carries out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` ScreenAction `](#output-json-schema-type-screenaction) | Yes |  |  |
| ` plugin ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ScreenAction

` string `

What \`plugin.screen\_run\` does. enum: ` ["play", "pause", "stop"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ScreenAction": {
      "description": "What `plugin.screen_run` does.",
      "enum": [
        "play",
        "pause",
        "stop"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `plugin.screen_run` returns: the request, which the app carries out.",
  "properties": {
    "action": {
      "$ref": "#/$defs/ScreenAction"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "plugin": {
      "type": "string"
    }
  },
  "required": [
    "plugin",
    "action"
  ],
  "title": "ScreenRunResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plugin: id of a live-screen plugin (screen@0.1); action: play | pause | stop → {plugin, action}: the app runs the screen on the face plugin.screen marked and gives it the keys (play), takes the keys back and pauses it (pause), or stops it and forgets its face (stop); without the app it changes nothing
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "play",
  "id": "plugin.screen_run",
  "label": "Run Plugin Screen",
  "panel": "",
  "params": "plugin: id of a live-screen plugin (screen@0.1); action: play | pause | stop → {plugin, action}: the app runs the screen on the face plugin.screen marked and gives it the keys (play), takes the keys back and pauses it (pause), or stops it and forgets its face (stop); without the app it changes nothing",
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
