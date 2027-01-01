{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "render.cancel",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/render.cancel.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/render.cancel.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/render.cancel.json)

## Input JSON Schema

Cancel Render (\`render.cancel\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` job ` | [` RenderJob `](#input-json-schema-type-renderjob) \| ` null ` | No | The job to cancel. Without it, or with \`null\`: the shot queue's job, and its waiting shots are dropped. A job that has already finished is left as it is. |  |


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
  "description": "Cancel Render (`render.cancel`).",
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
      "description": "The job to cancel. Without it, or with `null`: the shot queue's job, and its waiting\nshots are dropped. A job that has already finished is left as it is."
    }
  },
  "title": "CancelParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.cancel\` returns: the job's status once asked to stop (a job that had finished is unchanged), or, while the shot queue prepares its first job, that preparation stopping.

- ` anyOf 1 ` — [` JobState `](#output-json-schema-type-jobstate)
- ` anyOf 2 ` — [` PreparationCancelled `](#output-json-schema-type-preparationcancelled)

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


#### Output JSON Schema type JobFailure

` object `

Why a job failed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` code ` | ` string ` | Yes | The kind of failure, in snake\_case: \`invalid\_request\`, \`limit\_exceeded\`, \`cancelled\`, \`not\_completed\` and others. |  |
| ` message ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JobPhase

` string `

Where a job is. It has finished once \`cancelled\`, \`completed\` (its image is done) or \`failed\` (see \`error\`). enum: ` ["queued", "preparing", "running", "encoding", "cancelling", "cancelled", "completed", "failed"] `


#### Output JSON Schema type JobProgress

` object `

A job's progress.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` done ` | ` integer ` | Yes | The work done, of \`total\`, in the job's own units (passes or tiles). | minimum: ` 0 `; format: ` "uint64" ` |
| ` phase ` | [` JobPhase `](#output-json-schema-type-jobphase) | Yes |  |  |
| ` total ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JobState

` object `

A render job's status: what Render Progress gives for a job, and what Cancel Render and Regrade Linear Master return.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | [` JobFailure `](#output-json-schema-type-jobfailure) \| ` null ` | Yes | Why it failed, or \`null\`. |  |
| ` frame ` | [` Frame `](#output-json-schema-type-frame) \| ` null ` | Yes | Its finished image, or \`null\` until it completes. |  |
| ` job ` | [` RenderJob `](#output-json-schema-type-renderjob) | Yes |  |  |
| ` preview_retention_skips ` | ` integer ` | Yes | Preview passes left out because both preview images were still in use. The final image is complete all the same. | minimum: ` 0 `; format: ` "uint32" ` |
| ` progress ` | [` JobProgress `](#output-json-schema-type-jobprogress) | Yes |  |  |
| ` request ` | ` object ` | Yes | The image request it runs, as the render crate gives it. |  |
| ` resolved ` | ` object ` | Yes | The backend and executor the request resolved to, and their limits. |  |
| ` scene_generation ` | ` integer ` | Yes | The design revision its scene was captured from. | minimum: ` 0 `; format: ` "uint64" ` |
| ` textures ` | ` object \| null ` | Yes | The textures it uploaded, or \`null\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` options ` | ` object \| null ` | No | Its options, as the render crate gives them. Left out for a job that takes none: a CPU ray-traced or raster job, whose settings are in \`request\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type PreparationCancelled

` object `

Cancel Render while the shot queue is still preparing its first job, before it has one.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cancel_requested ` | ` boolean ` | Yes | Always true: the preparation was asked to stop. |  |
| ` preparing ` | ` boolean ` | Yes | Always true. |  |
| ` queue ` | [` RenderQueueState `](#output-json-schema-type-renderqueuestate) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type RenderJob

` object `

A render job, exactly as \`render.start\` returned it. It belongs to the open design: a job of another design, or of this one before it was opened again, is refused.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` generation ` | ` integer ` | Yes | The job's render generation. | minimum: ` 0 ` |
| ` serial ` | ` integer ` | Yes | The job's number among that design's jobs. | minimum: ` 0 ` |
| ` session ` | ` integer ` | Yes | The open design's render identity. | minimum: ` 0 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RenderQueueState

` object `

The shot queue (\`render.batch\`), as Render Progress and Cancel Render report it. Its schema is part of their replies (\`schema::render\_jobs\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string \| null ` | Yes | Why the queue stopped, or \`null\`. |  |
| ` job ` | [` RenderJob `](#output-json-schema-type-renderjob) \| ` null ` | Yes | The queue's current job, or \`null\`. |  |
| ` running ` | ` integer ` | Yes | How many of this design's jobs are still running. | minimum: ` 0 `; format: ` "uint" ` |
| ` shot ` | ` string \| null ` | Yes | The name of the shot that job renders, or \`null\`. |  |
| ` waiting ` | ` integer ` | Yes | How many shots wait for their turn. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` preparing ` | ` boolean ` | No | A real native preparation claim, separate from an invented running job. Present, and true, only while the queue prepares a shot that has no job yet. |  |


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
    "JobFailure": {
      "description": "Why a job failed.",
      "properties": {
        "code": {
          "description": "The kind of failure, in snake_case: `invalid_request`, `limit_exceeded`, `cancelled`,\n`not_completed` and others.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "type": "string"
        }
      },
      "required": [
        "code",
        "message"
      ],
      "type": "object"
    },
    "JobPhase": {
      "description": "Where a job is. It has finished once `cancelled`, `completed` (its image is done) or\n`failed` (see `error`).",
      "enum": [
        "queued",
        "preparing",
        "running",
        "encoding",
        "cancelling",
        "cancelled",
        "completed",
        "failed"
      ],
      "type": "string"
    },
    "JobProgress": {
      "description": "A job's progress.",
      "properties": {
        "done": {
          "description": "The work done, of `total`, in the job's own units (passes or tiles).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "phase": {
          "$ref": "#/$defs/JobPhase"
        },
        "total": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "phase",
        "done",
        "total"
      ],
      "type": "object"
    },
    "JobState": {
      "additionalProperties": true,
      "description": "A render job's status: what Render Progress gives for a job, and what Cancel Render and\nRegrade Linear Master return.",
      "properties": {
        "error": {
          "anyOf": [
            {
              "$ref": "#/$defs/JobFailure"
            },
            {
              "type": "null"
            }
          ],
          "description": "Why it failed, or `null`."
        },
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
          "description": "Its finished image, or `null` until it completes."
        },
        "job": {
          "$ref": "#/$defs/RenderJob"
        },
        "options": {
          "additionalProperties": true,
          "description": "Its options, as the render crate gives them. Left out for a job that takes none: a CPU\nray-traced or raster job, whose settings are in `request`.",
          "type": [
            "object",
            "null"
          ]
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "preview_retention_skips": {
          "description": "Preview passes left out because both preview images were still in use. The final image\nis complete all the same.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "progress": {
          "$ref": "#/$defs/JobProgress"
        },
        "request": {
          "additionalProperties": true,
          "description": "The image request it runs, as the render crate gives it.",
          "type": "object"
        },
        "resolved": {
          "additionalProperties": true,
          "description": "The backend and executor the request resolved to, and their limits.",
          "type": "object"
        },
        "scene_generation": {
          "description": "The design revision its scene was captured from.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "textures": {
          "additionalProperties": true,
          "description": "The textures it uploaded, or `null`.",
          "type": [
            "object",
            "null"
          ]
        }
      },
      "required": [
        "job",
        "scene_generation",
        "progress",
        "error",
        "frame",
        "request",
        "resolved",
        "textures",
        "preview_retention_skips"
      ],
      "type": "object"
    },
    "PreparationCancelled": {
      "description": "Cancel Render while the shot queue is still preparing its first job, before it has one.",
      "properties": {
        "cancel_requested": {
          "description": "Always true: the preparation was asked to stop.",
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
        },
        "preparing": {
          "description": "Always true.",
          "type": "boolean"
        },
        "queue": {
          "$ref": "#/$defs/RenderQueueState"
        }
      },
      "required": [
        "preparing",
        "cancel_requested",
        "queue"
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
    },
    "RenderQueueState": {
      "description": "The shot queue (`render.batch`), as Render Progress and Cancel Render report it. Its schema\nis part of their replies (`schema::render_jobs`).",
      "properties": {
        "error": {
          "description": "Why the queue stopped, or `null`.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "job": {
          "anyOf": [
            {
              "$ref": "#/$defs/RenderJob"
            },
            {
              "type": "null"
            }
          ],
          "description": "The queue's current job, or `null`."
        },
        "preparing": {
          "description": "A real native preparation claim, separate from an invented running job. Present, and\ntrue, only while the queue prepares a shot that has no job yet.",
          "type": "boolean"
        },
        "running": {
          "description": "How many of this design's jobs are still running.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "shot": {
          "description": "The name of the shot that job renders, or `null`.",
          "type": [
            "string",
            "null"
          ]
        },
        "waiting": {
          "description": "How many shots wait for their turn.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "running",
        "waiting",
        "job",
        "shot",
        "error"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/JobState"
    },
    {
      "$ref": "#/$defs/PreparationCancelled"
    }
  ],
  "description": "What `render.cancel` returns: the job's status once asked to stop (a job that had finished\nis unchanged), or, while the shot queue prepares its first job, that preparation stopping.",
  "title": "RenderCancelled"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
job?: {session, serial, generation}, default the active render.batch job. Requests cooperative cancellation and drops its waiting shots; completed jobs remain completed. Late cancelled frames cannot be published.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "render.cancel",
  "label": "Cancel Render",
  "panel": "",
  "params": "job?: {session, serial, generation}, default the active render.batch job. Requests cooperative cancellation and drops its waiting shots; completed jobs remain completed. Late cancelled frames cannot be published.",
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
| 0.73.0 | metadata changed | output: modified |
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
