{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.result.pin",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.result.pin.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.result.pin.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.result.pin.json)

## Input JSON Schema

Retain Displayed Render Result (\`render.result.pin\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` job ` | [` RenderJob `](#input-json-schema-type-renderjob) \| ` null ` | No | The finished job to select among the eight results kept (the oldest is dropped first). Without it: the result already selected. \`null\` clears the selection. |  |


### Structure: ` job `

- ` anyOf 1 ` — [` RenderJob `](#input-json-schema-type-renderjob)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type RenderJob

` object `

A render job, exactly as \`render.start\` returned it. It belongs to the open design: a job of another design, or of this one before it was opened again, is refused.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` generation ` | ` integer ` | Yes | The job's render generation. | minimum: ` 0 ` |
| ` serial ` | ` integer ` | Yes | The job's number among that design's jobs. | minimum: ` 0 ` |
| ` session ` | ` integer ` | Yes | The open design's render identity. | minimum: ` 0 ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "RenderJob": {
      "additionalProperties": false,
      "description": "A render job, exactly as `render.start` returned it. It belongs to the open design: a job of another design, or of this one before it was opened again, is refused.",
      "properties": {
        "generation": {
          "description": "The job's render generation.",
          "minimum": 0,
          "type": "integer"
        },
        "serial": {
          "description": "The job's number among that design's jobs.",
          "minimum": 0,
          "type": "integer"
        },
        "session": {
          "description": "The open design's render identity.",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "session",
        "serial",
        "generation"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Retain Displayed Render Result (`render.result.pin`).",
  "properties": {
    "job": {
      "anyOf": [
        {
          "$ref": "#/$defs/RenderJob"
        },
        {
          "type": "null"
        }
      ],
      "description": "The finished job to select among the eight results kept (the oldest is dropped first).\nWithout it: the result already selected. `null` clears the selection."
    }
  },
  "title": "PinParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.result.pin\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | [` Frame `](#output-json-schema-type-frame) \| ` null ` | Yes | The selected result's image, or \`null\` when the selection was cleared. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` frame `

- ` anyOf 1 ` — [` Frame `](#output-json-schema-type-frame)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Frame

` object `

A finished image.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` alpha ` | ` string ` | Yes | Its PNG's alpha: \`straight\`. |  |
| ` backend ` | ` string ` | Yes | The render backend and executor that made it (\`builtin\`, \`cpu-raytrace\`, …). |  |
| ` encoding ` | ` string ` | Yes | Its PNG's colour encoding: \`srgb\`. |  |
| ` executor ` | ` string ` | Yes |  |  |
| ` height ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` job ` | [` RenderJob `](#output-json-schema-type-renderjob) | Yes | The job that made it. |  |
| ` png_bytes ` | ` integer ` | Yes | The length of its PNG, in bytes. | minimum: ` 0 `; format: ` "uint64" ` |
| ` png_sha256 ` | ` string ` | Yes | The SHA-256 of its PNG, in lowercase hex. |  |
| ` scene_generation ` | ` integer ` | Yes | The design revision its scene was captured from. | minimum: ` 0 `; format: ` "uint64" ` |
| ` width ` | ` integer ` | Yes | Its size, in pixels. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RenderJob

` object `

A render job, exactly as \`render.start\` returned it. It belongs to the open design: a job of another design, or of this one before it was opened again, is refused.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` generation ` | ` integer ` | Yes | The job's render generation. | minimum: ` 0 ` |
| ` serial ` | ` integer ` | Yes | The job's number among that design's jobs. | minimum: ` 0 ` |
| ` session ` | ` integer ` | Yes | The open design's render identity. | minimum: ` 0 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Frame": {
      "description": "A finished image.",
      "properties": {
        "alpha": {
          "description": "Its PNG's alpha: `straight`.",
          "type": "string"
        },
        "backend": {
          "description": "The render backend and executor that made it (`builtin`, `cpu-raytrace`, …).",
          "type": "string"
        },
        "encoding": {
          "description": "Its PNG's colour encoding: `srgb`.",
          "type": "string"
        },
        "executor": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "height": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "job": {
          "$ref": "#/$defs/RenderJob",
          "description": "The job that made it."
        },
        "png_bytes": {
          "description": "The length of its PNG, in bytes.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "png_sha256": {
          "description": "The SHA-256 of its PNG, in lowercase hex.",
          "type": "string"
        },
        "scene_generation": {
          "description": "The design revision its scene was captured from.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "width": {
          "description": "Its size, in pixels.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "job",
        "scene_generation",
        "backend",
        "executor",
        "width",
        "height",
        "encoding",
        "alpha",
        "png_bytes",
        "png_sha256"
      ],
      "type": "object"
    },
    "RenderJob": {
      "additionalProperties": false,
      "description": "A render job, exactly as `render.start` returned it. It belongs to the open design: a job of another design, or of this one before it was opened again, is refused.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "generation": {
          "description": "The job's render generation.",
          "minimum": 0,
          "type": "integer"
        },
        "serial": {
          "description": "The job's number among that design's jobs.",
          "minimum": 0,
          "type": "integer"
        },
        "session": {
          "description": "The open design's render identity.",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "session",
        "serial",
        "generation"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.result.pin` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frame": {
      "anyOf": [
        {
          "$ref": "#/$defs/Frame"
        },
        {
          "type": "null"
        }
      ],
      "description": "The selected result's image, or `null` when the selection was cleared."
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
    "frame"
  ],
  "title": "ResultPinned",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
job?: completed JobId (default selected result), or null to clear selection. Selects within the eight retained completed results; oldest is evicted first. Preserves exact export bytes and original host memory accounting. No design/undo change; preview or foreign jobs refuse.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "render.result.pin",
  "label": "Retain Displayed Render Result",
  "panel": "",
  "params": "job?: completed JobId (default selected result), or null to clear selection. Selects within the eight retained completed results; oldest is evicted first. Preserves exact export bytes and original host memory accounting. No design/undo change; preview or foreign jobs refuse.",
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
| [0.61.0](../../0.61.0/commands/render.result.pin.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.result.pin.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.result.pin.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.result.pin.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.result.pin.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.result.pin.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.result.pin.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.result.pin.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.result.pin.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.result.pin.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.result.pin.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
