{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "plugin.screens",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/plugin.screens.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/plugin.screens.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/plugin.screens.json)

## Input JSON Schema

List the faces live-screen plugins draw on (\`plugin.screen\`). Read-only.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the faces live-screen plugins draw on (`plugin.screen`). Read-only.",
  "title": "ScreensParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`plugin.screens\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` screens ` | ` array ` of ([` ScreenFace `](#output-json-schema-type-screenface)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` screens `

- ` Array item ` — [` ScreenFace `](#output-json-schema-type-screenface)

### Referenced types

#### Output JSON Schema type ScreenFace

` object `

One plugin's screen.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, as the design last named it. |  |
| ` face ` | ` string ` | Yes | The face's persistent name. |  |
| ` plugin ` | ` string ` | Yes |  |  |
| ` status ` | [` ScreenStatus `](#output-json-schema-type-screenstatus) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` problem ` | ` string \| null ` | No | For \`lost\` only: why the face can't be found. |  |


#### Output JSON Schema type ScreenStatus

` "set" ` \| ` "lost" `

Whether a screen's face can still be found.

- ` oneOf 1 ` — ` "set" `: The face is there: the screen draws on it.
- ` oneOf 2 ` — ` "lost" `: The face was cut away or its body removed: mark a new one.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "ScreenFace": {
      "description": "One plugin's screen.",
      "properties": {
        "body": {
          "description": "The body, as the design last named it.",
          "type": "string"
        },
        "face": {
          "description": "The face's persistent name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "plugin": {
          "type": "string"
        },
        "problem": {
          "description": "For `lost` only: why the face can't be found.",
          "type": [
            "string",
            "null"
          ]
        },
        "status": {
          "$ref": "#/$defs/ScreenStatus"
        }
      },
      "required": [
        "plugin",
        "body",
        "face",
        "status"
      ],
      "type": "object"
    },
    "ScreenStatus": {
      "description": "Whether a screen's face can still be found.",
      "oneOf": [
        {
          "const": "set",
          "description": "The face is there: the screen draws on it.",
          "type": "string"
        },
        {
          "const": "lost",
          "description": "The face was cut away or its body removed: mark a new one.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `plugin.screens` returns.",
  "properties": {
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
    "screens": {
      "items": {
        "$ref": "#/$defs/ScreenFace"
      },
      "type": "array"
    }
  },
  "required": [
    "screens"
  ],
  "title": "ScreensResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
No parameters → {screens: [{plugin, body, face, status: set | lost, problem?}]}: the faces live-screen plugins draw on (plugin.screen); lost: the face was cut away or its body removed. Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "plugin.screens",
  "label": "List Plugin Screens",
  "panel": "",
  "params": "No parameters → {screens: [{plugin, body, face, status: set | lost, problem?}]}: the faces live-screen plugins draw on (plugin.screen); lost: the face was cut away or its body removed. Read-only",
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
