{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.optics.unbind",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.optics.unbind.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.optics.unbind.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.optics.unbind.json)

## Input JSON Schema

Remove one body's optical binding from a saved render setup, in one undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expected_revision ` | ` integer ` | Yes | The design's revision when the caller last read it, as \`document.inspect\` gives it. If the design changed since, the call is refused: read it again and retry. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The saved render setup. |  |
| ` target ` | ` object ` | Yes | A body, by the identity a render setup keeps for it, as the setup's \`surfaces\` or \`optics\` list gives it. A component and its occurrence path are both 0 and empty for a body outside components. |  |


### Structure: ` target `

- ` component ` — ` integer ` (required in this object): The id of the component the body is in, or 0 outside components. minimum: ` 0 `
- ` definition ` — ` string ` (required in this object): The design or component definition that holds the body: 1 to 1024 bytes, without control characters.
- ` feature ` — ` integer ` (required in this object): The id of the feature that made the body: 1 or more. minimum: ` 1 `
- ` occurrence_path ` — ` array ` of (` integer `) (required in this object): The occurrence ids from the top of the design down to the body's occurrence, each 1 or more and none twice; empty outside components.
    - ` Array item ` — ` integer `: minimum: ` 1 `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove one body's optical binding from a saved render setup, in one undo step.",
  "properties": {
    "expected_revision": {
      "description": "The design's revision when the caller last read it, as `document.inspect` gives it. If\nthe design changed since, the call is refused: read it again and retry.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "The saved render setup.",
      "type": "string"
    },
    "target": {
      "additionalProperties": false,
      "description": "A body, by the identity a render setup keeps for it, as the setup's `surfaces` or `optics` list gives it. A component and its occurrence path are both 0 and empty for a body outside components.",
      "properties": {
        "component": {
          "description": "The id of the component the body is in, or 0 outside components.",
          "minimum": 0,
          "type": "integer"
        },
        "definition": {
          "description": "The design or component definition that holds the body: 1 to 1024 bytes, without control characters.",
          "type": "string"
        },
        "feature": {
          "description": "The id of the feature that made the body: 1 or more.",
          "minimum": 1,
          "type": "integer"
        },
        "occurrence_path": {
          "description": "The occurrence ids from the top of the design down to the body's occurrence, each 1 or more and none twice; empty outside components.",
          "items": {
            "minimum": 1,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "definition",
        "feature",
        "component",
        "occurrence_path"
      ],
      "type": "object"
    }
  },
  "required": [
    "name",
    "target",
    "expected_revision"
  ],
  "title": "OpticsUnbindParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.optics.unbind\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The render setup. |  |
| ` removed ` | ` boolean ` | Yes | Whether the body had optics to remove; \`false\` leaves the setup as it was. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.optics.unbind` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The render setup.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "removed": {
      "description": "Whether the body had optics to remove; `false` leaves the setup as it was.",
      "type": "boolean"
    }
  },
  "required": [
    "name",
    "removed"
  ],
  "title": "OpticsUnbound",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name: saved setup; target: exact saved definition/feature/component/occurrence_path; expected_revision. Removes only that optical assignment in one undo without a device or file access.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "render.optics.unbind",
  "label": "Remove Optical Binding",
  "panel": "",
  "params": "name: saved setup; target: exact saved definition/feature/component/occurrence_path; expected_revision. Removes only that optical assignment in one undo without a device or file access.",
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
| [0.57.0](../../0.57.0/commands/render.optics.unbind.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.optics.unbind.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.optics.unbind.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.optics.unbind.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.optics.unbind.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.optics.unbind.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.optics.unbind.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.optics.unbind.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.optics.unbind.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.optics.unbind.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.optics.unbind.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
