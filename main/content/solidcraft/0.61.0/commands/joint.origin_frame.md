{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "joint.origin_frame",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/joint.origin_frame.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/joint.origin_frame.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/joint.origin_frame.json)

## Input JSON Schema

Mark a named joint origin as a frame of its own in robot exports (a tool tip, a sensor mount), or stop marking it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | ` boolean ` | Yes | Whether robot exports write it. |  |
| ` origin ` | ` string ` | Yes | The named joint origin. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Mark a named joint origin as a frame of its own in robot exports (a tool tip, a sensor mount),\nor stop marking it.",
  "properties": {
    "frame": {
      "description": "Whether robot exports write it.",
      "type": "boolean"
    },
    "origin": {
      "description": "The named joint origin.",
      "type": "string"
    }
  },
  "required": [
    "origin",
    "frame"
  ],
  "title": "OriginFrameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.origin\_frame\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | ` boolean ` | Yes | Whether robot exports now write it. |  |
| ` origin ` | ` string ` | Yes | The joint origin. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.origin_frame` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frame": {
      "description": "Whether robot exports now write it.",
      "type": "boolean"
    },
    "origin": {
      "description": "The joint origin.",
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
    "origin",
    "frame"
  ],
  "title": "OriginFrameResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
origin: a named joint origin; frame: bool: robot exports write it as a frame of its own (a tool tip, a sensor mount)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "joint_origin",
  "id": "joint.origin_frame",
  "label": "Export Origin as Frame",
  "panel": "",
  "params": "origin: a named joint origin; frame: bool: robot exports write it as a frame of its own (a tool tip, a sensor mount)",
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
| [0.57.0](../../0.57.0/commands/joint.origin_frame.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/joint.origin_frame.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/joint.origin_frame.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/joint.origin_frame.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/joint.origin_frame.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/joint.origin_frame.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/joint.origin_frame.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
