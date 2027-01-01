{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "plugin.screen",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/plugin.screen.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/plugin.screen.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/plugin.screen.json)

## Input JSON Schema

Mark the face a live-screen plugin (\`screen@0.1\`) draws on, or clear it. The face is kept with the design by its persistent name, so it is found again after edits; the app shows the plugin's frames on it while the screen runs.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plugin ` | ` string ` | Yes | The plugin, by id. |  |
| ` body ` | ` string \| null ` | No | The body the face is on, by name. Omit with \`point\` to clear the plugin's screen. | default: ` null ` |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point on the face, in mm. |  |


### Structure: ` point `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Mark the face a live-screen plugin (`screen@0.1`) draws on, or clear it. The face is kept with\nthe design by its persistent name, so it is found again after edits; the app shows the\nplugin's frames on it while the screen runs.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body the face is on, by name. Omit with `point` to clear the plugin's screen.",
      "type": [
        "string",
        "null"
      ]
    },
    "plugin": {
      "description": "The plugin, by id.",
      "type": "string"
    },
    "point": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point on the face, in mm."
    }
  },
  "required": [
    "plugin"
  ],
  "title": "ScreenParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`plugin.screen\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plugin ` | ` string ` | Yes |  |  |
| ` body ` | ` string \| null ` | No | The body the screen is on. Absent when it was cleared. |  |
| ` face ` | ` string \| null ` | No | The persistent name of the face now marked. Absent when it was cleared. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `plugin.screen` returns.",
  "properties": {
    "body": {
      "description": "The body the screen is on. Absent when it was cleared.",
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "description": "The persistent name of the face now marked. Absent when it was cleared.",
      "type": [
        "string",
        "null"
      ]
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
    "plugin"
  ],
  "title": "ScreenResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plugin: id of a live-screen plugin (screen@0.1); body?, point?: [x, y, z] in mm on a face of that body (omit both to clear) → {plugin, body?, face?}: marks the face the plugin's screen is drawn on, kept with the design by the face's persistent name so edits that keep the face keep the screen; one face per plugin, replacing the last; solid bodies only. The app shows the plugin's frames on it while the screen runs
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "plugin.screen",
  "label": "Plugin Screen",
  "panel": "",
  "params": "plugin: id of a live-screen plugin (screen@0.1); body?, point?: [x, y, z] in mm on a face of that body (omit both to clear) → {plugin, body?, face?}: marks the face the plugin's screen is drawn on, kept with the design by the face's persistent name so edits that keep the face keep the screen; one face per plugin, replacing the last; solid bodies only. The app shows the plugin's frames on it while the screen runs",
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
