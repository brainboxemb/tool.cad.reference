{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "select.mode",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/select.mode.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/select.mode.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/select.mode.json)

## Input JSON Schema

Choose what a click on the model picks while no dialog or tool takes the pick: faces, edges and vertices; the face's whole body; the feature that made it; the innermost placement or the top-level component holding it; or sketch geometry only. A window setting: the design, its history and the selection are untouched.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | ` string ` | Yes | The selection mode. | enum: ` ["faces", "bodies", "features", "parts", "components", "sketch"] ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Choose what a click on the model picks while no dialog or tool takes the pick: faces, edges\nand vertices; the face's whole body; the feature that made it; the innermost placement or the\ntop-level component holding it; or sketch geometry only. A window setting: the design, its\nhistory and the selection are untouched.",
  "properties": {
    "mode": {
      "description": "The selection mode.",
      "enum": [
        "faces",
        "bodies",
        "features",
        "parts",
        "components",
        "sketch"
      ],
      "type": "string"
    }
  },
  "required": [
    "mode"
  ],
  "title": "SelectModeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.mode\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | ` string ` | Yes | The selection mode now on. | enum: ` ["faces", "bodies", "features", "parts", "components", "sketch"] ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.mode` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "mode": {
      "description": "The selection mode now on.",
      "enum": [
        "faces",
        "bodies",
        "features",
        "parts",
        "components",
        "sketch"
      ],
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
  "required": [
    "mode"
  ],
  "title": "SelectModeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
mode: faces|bodies|features|parts|components|sketch → mode; what a click on the model picks: faces, edges and vertices, the face's whole body, the feature that made it, the innermost placement or the top-level component holding it, or sketch geometry only. A window setting: the design is untouched
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.mode",
  "label": "Selection Mode",
  "panel": "",
  "params": "mode: faces|bodies|features|parts|components|sketch → mode; what a click on the model picks: faces, edges and vertices, the face's whole body, the feature that made it, the innermost placement or the top-level component holding it, or sketch geometry only. A window setting: the design is untouched",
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
| [0.61.0](../../0.61.0/commands/select.mode.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/select.mode.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/select.mode.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/select.mode.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/select.mode.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/select.mode.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/select.mode.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/select.mode.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
