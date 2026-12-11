{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.angle_readout",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.angle_readout.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.angle_readout.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.angle_readout.json)

## Input JSON Schema

Show or hide the View angles readout under the orientation gizmo (#6032): the view's pitch, yaw and roll in degrees (the angles of \`view.apply\`'s camera, which takes them in radians) and Ortho or Persp for the projection. A display setting the app keeps: not saved with the design, not an undo step, and it never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | True shows the readout, false hides it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide the View angles readout under the orientation gizmo (#6032): the view's pitch, yaw\nand roll in degrees (the angles of `view.apply`'s camera, which takes them in radians) and Ortho\nor Persp for the projection. A display setting the app keeps: not saved with the design, not an\nundo step, and it never opens a dialog.",
  "properties": {
    "enabled": {
      "description": "True shows the readout, false hides it.",
      "type": "boolean"
    }
  },
  "required": [
    "enabled"
  ],
  "title": "AngleReadoutParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.angle\_readout\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | Whether the readout is shown now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.angle_readout` returns.",
  "properties": {
    "enabled": {
      "description": "Whether the readout is shown now.",
      "type": "boolean"
    },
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
  "required": [
    "enabled"
  ],
  "title": "AngleReadoutResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
enabled: bool → enabled; show the view's pitch, yaw and roll (degrees, as view.apply's camera in radians) and Ortho or Persp under the orientation gizmo; display only, never opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "view.angle_readout",
  "label": "View Angles",
  "panel": "",
  "params": "enabled: bool → enabled; show the view's pitch, yaw and roll (degrees, as view.apply's camera in radians) and Ortho or Persp under the orientation gizmo; display only, never opens a dialog",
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
| [0.57.0](../../0.57.0/commands/view.angle_readout.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.angle_readout.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.angle_readout.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.angle_readout.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.angle_readout.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.angle_readout.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.angle_readout.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.angle_readout.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.angle_readout.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.angle_readout.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.angle_readout.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
