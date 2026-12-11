{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.settings.get",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.settings.get.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.settings.get.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.settings.get.json)

## Input JSON Schema

Give every saved render setup and the defaults a new one starts from, or one setup by name. Nothing is changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` \| ` null ` | No | The saved setup, by name: trimmed, at most 128 bytes, with no control characters. Left out or \`null\`: every setup and the defaults. | default: ` null ` |


### Structure: ` name `

- ` anyOf 1 ` — ` string `: minLength: ` 1 `; maxLength: ` 128 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 2 ` — ` null `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Give every saved render setup and the defaults a new one starts from, or one setup by name.\nNothing is changed.",
  "properties": {
    "name": {
      "anyOf": [
        {
          "maxLength": 128,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "The saved setup, by name: trimmed, at most 128 bytes, with no control characters. Left out\nor `null`: every setup and the defaults."
    }
  },
  "title": "GetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.settings.get\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "Without `name`: every saved setup, by name, and the defaults a new setup starts from.",
      "properties": {
        "defaults": {
          "additionalProperties": true,
          "type": "object"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "setups": {
          "additionalProperties": {
            "additionalProperties": true,
            "type": "object"
          },
          "type": "object"
        }
      },
      "required": [
        "setups",
        "defaults"
      ],
      "type": "object"
    },
    {
      "description": "With `name`: that setup.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "setup": {
          "additionalProperties": true,
          "type": "object"
        }
      },
      "required": [
        "name",
        "setup"
      ],
      "type": "object"
    }
  ],
  "description": "What `render.settings.get` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "RenderSettingsGot",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?: saved setup. Without name returns {setups, defaults}; with name returns {name, setup}. Does not evaluate the model or apply a camera. See docs/render-settings.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "render.settings.get",
  "label": "Render Settings",
  "panel": "",
  "params": "name?: saved setup. Without name returns {setups, defaults}; with name returns {name, setup}. Does not evaluate the model or apply a camera. See docs/render-settings.md",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/render.settings.get.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.settings.get.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.settings.get.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.settings.get.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.settings.get.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.settings.get.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.settings.get.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.settings.get.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.settings.get.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.settings.get.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.settings.get.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
