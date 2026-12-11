{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.shot.duplicate",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.shot.duplicate.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.shot.duplicate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.shot.duplicate.json)

## Input JSON Schema

Duplicate, rename or remove a saved render shot (a named render setup) in one undo step. The resources it uses, the camera in the view, captured render results and the design's engineering data stay as they are.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expected_revision ` | ` integer ` | Yes | The design's revision when the caller last read it, as \`document.inspect\` gives it. If the design changed since, the call is refused: read it again and retry. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The saved shot's exact name. |  |
| ` new_name ` | ` string \| null ` | No | The name for the copy or the renamed shot: 1 to 128 bytes, without spaces at either end or control characters, and not in use. A name in use is refused, never replaced. Duplicate and rename need it; remove refuses it. A design holds at most 32 shots. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Duplicate, rename or remove a saved render shot (a named render setup) in one undo step. The\nresources it uses, the camera in the view, captured render results and the design's\nengineering data stay as they are.",
  "properties": {
    "expected_revision": {
      "description": "The design's revision when the caller last read it, as `document.inspect` gives it. If\nthe design changed since, the call is refused: read it again and retry.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "The saved shot's exact name.",
      "type": "string"
    },
    "new_name": {
      "default": null,
      "description": "The name for the copy or the renamed shot: 1 to 128 bytes, without spaces at either end or\ncontrol characters, and not in use. A name in use is refused, never replaced. Duplicate\nand rename need it; remove refuses it. A design holds at most 32 shots.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "name",
    "expected_revision"
  ],
  "title": "ShotParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.shot.duplicate\`, \`render.shot.rename\` and \`render.shot.remove\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera_navigation_unchanged ` | ` boolean ` | Yes | Always true: the camera in the view doesn't move. |  |
| ` captured_jobs_unchanged ` | ` boolean ` | Yes | Always true: captured render results are kept. |  |
| ` engineering_properties_unchanged ` | ` boolean ` | Yes | Always true: the design's engineering data doesn't change. |  |
| ` name ` | ` string \| null ` | Yes | The copy's or the renamed shot's name; \`null\` after a removal. |  |
| ` operation ` | [` ShotOperation `](#output-json-schema-type-shotoperation) | Yes |  |  |
| ` resources_preserved ` | ` boolean ` | Yes | Always true: the resources the shot uses are kept. |  |
| ` source ` | ` string ` | Yes | The shot's name before the change. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ShotOperation

` string `

What was done to the shot. enum: ` ["duplicate", "rename", "remove"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ShotOperation": {
      "description": "What was done to the shot.",
      "enum": [
        "duplicate",
        "rename",
        "remove"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.shot.duplicate`, `render.shot.rename` and `render.shot.remove` return.",
  "properties": {
    "camera_navigation_unchanged": {
      "description": "Always true: the camera in the view doesn't move.",
      "type": "boolean"
    },
    "captured_jobs_unchanged": {
      "description": "Always true: captured render results are kept.",
      "type": "boolean"
    },
    "engineering_properties_unchanged": {
      "description": "Always true: the design's engineering data doesn't change.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The copy's or the renamed shot's name; `null` after a removal.",
      "type": [
        "string",
        "null"
      ]
    },
    "operation": {
      "$ref": "#/$defs/ShotOperation"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "resources_preserved": {
      "description": "Always true: the resources the shot uses are kept.",
      "type": "boolean"
    },
    "source": {
      "description": "The shot's name before the change.",
      "type": "string"
    }
  },
  "required": [
    "operation",
    "source",
    "name",
    "resources_preserved",
    "camera_navigation_unchanged",
    "engineering_properties_unchanged",
    "captured_jobs_unchanged"
  ],
  "title": "ShotChange",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name, new_name, expected_revision:u64. Copies exact saved setup and resource references in one undo. Existing destinations refuse; captured jobs and camera navigation are unchanged.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "copy",
  "id": "render.shot.duplicate",
  "label": "Duplicate Render Shot",
  "panel": "",
  "params": "name, new_name, expected_revision:u64. Copies exact saved setup and resource references in one undo. Existing destinations refuse; captured jobs and camera navigation are unchanged.",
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
| [0.61.0](../../0.61.0/commands/render.shot.duplicate.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.shot.duplicate.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.shot.duplicate.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.shot.duplicate.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.shot.duplicate.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.shot.duplicate.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.shot.duplicate.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.shot.duplicate.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.shot.duplicate.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.shot.duplicate.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.shot.duplicate.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
