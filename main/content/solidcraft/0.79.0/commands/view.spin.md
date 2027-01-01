{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.spin",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.spin.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.spin.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.spin.json)

## Input JSON Schema

Viewport settings such as Grid and Quick Measurement share \`view\_toggle\` and this contract. Omitting the key asks the UI to toggle the setting. An explicit \`null\` is invalid.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean ` | No | True shows it or starts it, false hides it or stops it; omitted toggles it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Viewport settings such as Grid and Quick Measurement share `view_toggle` and this contract.\nOmitting the key asks the UI to toggle the setting. An explicit `null` is invalid.",
  "properties": {
    "on": {
      "description": "True shows it or starts it, false hides it or stops it; omitted toggles it.",
      "type": "boolean"
    }
  },
  "title": "DisplayToggleParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the viewport display toggles answer: the flag they were given, and nothing when the call asked for a toggle. The UI applies the echo; the setting is the app's, never saved in the design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` on ` | ` boolean \| null ` | No |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the viewport display toggles answer: the flag they were given, and nothing when the call\nasked for a toggle. The UI applies the echo; the setting is the app's, never saved in the design.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "DisplayToggleResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
on?: bool (omitted: toggle) → on?; continuous orbit until the next click or key
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "spin",
  "id": "view.spin",
  "label": "Continuous Orbit",
  "panel": "",
  "params": "on?: bool (omitted: toggle) → on?; continuous orbit until the next click or key",
  "ribbon": [
    {
      "group": "Views",
      "in_menu": true,
      "label": "Continuous Orbit",
      "tab": "View"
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
