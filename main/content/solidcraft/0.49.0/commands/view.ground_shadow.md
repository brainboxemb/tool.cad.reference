{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.49.0",
  "title": "view.ground_shadow",
  "type": "reference",
  "url": "/solidcraft/0.49.0/commands/view.ground_shadow.html"
}

[Registry JSON](../../../../solidcraft/0.49.0/commands/view.ground_shadow.json) · [Exact engine.describe JSON](../../../../solidcraft/0.49.0/describe/view.ground_shadow.json)

## Input JSON Schema

Show or hide a viewport display setting: the Grid, the Ground Shadow or Continuous Orbit. The three commands read the one key the same way (\`cmd/view\_navigation.rs\`'s \`view\_toggle\`), so one contract describes all three. Omitting the key asks the UI to toggle the setting; \`null\` is not omitting it, which is what the handlers have always refused.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean ` | No | True shows it or starts it, false hides it or stops it; omitted toggles it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide a viewport display setting: the Grid, the Ground Shadow or Continuous Orbit. The\nthree commands read the one key the same way (`cmd/view_navigation.rs`'s `view_toggle`), so one\ncontract describes all three. Omitting the key asks the UI to toggle the setting; `null` is not\nomitting it, which is what the handlers have always refused.",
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
on?: bool (omitted: toggle) → on?; show the ground shadow
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "style",
  "id": "view.ground_shadow",
  "label": "Ground Shadow",
  "panel": "",
  "params": "on?: bool (omitted: toggle) → on?; show the ground shadow",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/view.ground_shadow.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.ground_shadow.md) | metadata changed | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| 0.49.0 (current) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.ground_shadow.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.ground_shadow.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
