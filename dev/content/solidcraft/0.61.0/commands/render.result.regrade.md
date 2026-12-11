{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.result.regrade",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.result.regrade.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.result.regrade.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.result.regrade.json)

## Input JSON Schema

Regrade Linear Master (\`render.result.regrade\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` presentation ` | [` RenderPresentation `](#input-json-schema-type-renderpresentation) | Yes |  |  |
| ` job ` | [` RenderJob `](#input-json-schema-type-renderjob) \| ` null ` | No | The finished job whose linear master to regrade: it must have kept one (a CPU or GPU job with \`linear\_exr\`). Without it, or with \`null\`: the selected result. |  |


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


#### Input JSON Schema type RenderPresentation

` object `

How to present the image again from its linear master. Every key is optional, and a key left out takes its default, not the first image's value. Transparent output can't have a backdrop, bloom or photographic effects.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` backdrop ` | ` object \| null ` | No | A gradient behind the product, or \`null\` for none (the default): \`mode\` (\`vertical\`, \`horizontal\` or \`radial\`), \`first\_srgb\` and \`second\_srgb\` colours, and for \`radial\`, its \`center\` \[x, y\] as fractions of the image and its \`radius\`. |  |
| ` background ` | ` array ` of (` integer `) | No | The background colour, \[r, g, b\] from 0 to 255. Default: \[240, 243, 248\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` exposure_ev ` | ` number ` | No | Exposure, in stops, from -32 to 32. Default: 0. | default: ` 0.0 ` |
| ` finishing ` | ` object ` | No | Creative finishing: \`looks\` (at most 8 layers), \`photographic\`, \`bloom\`, \`rgb\_gain\` \[r, g, b\], \`contrast\`, \`saturation\` and \`vignette\`. \`render.effects.describe\` lists the looks and the photographic defaults. Default: none. |  |
| ` tone_map ` | ` string ` | No | The tone response. Default: \`reinhard\`. | default: ` "reinhard" `; enum: ` ["reinhard", "aces_fitted"] ` |
| ` transparent_background ` | ` boolean ` | No | Leave the background transparent. Default: false. | default: ` false ` |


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
    },
    "RenderPresentation": {
      "additionalProperties": false,
      "description": "How to present the image again from its linear master. Every key is optional, and a key left out takes its default, not the first image's value. Transparent output can't have a backdrop, bloom or photographic effects.",
      "properties": {
        "backdrop": {
          "additionalProperties": false,
          "description": "A gradient behind the product, or `null` for none (the default): `mode` (`vertical`, `horizontal` or `radial`), `first_srgb` and `second_srgb` colours, and for `radial`, its `center` [x, y] as fractions of the image and its `radius`.",
          "properties": {
            "center": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "first_srgb": {
              "description": "The first colour, [r, g, b] from 0 to 255.",
              "items": {
                "maximum": 255,
                "minimum": 0,
                "type": "integer"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "mode": {
              "enum": [
                "vertical",
                "horizontal",
                "radial"
              ],
              "type": "string"
            },
            "radius": {
              "type": "number"
            },
            "second_srgb": {
              "description": "The second colour, [r, g, b] from 0 to 255.",
              "items": {
                "maximum": 255,
                "minimum": 0,
                "type": "integer"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "type": [
            "object",
            "null"
          ]
        },
        "background": {
          "description": "The background colour, [r, g, b] from 0 to 255. Default: [240, 243, 248].",
          "items": {
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "exposure_ev": {
          "default": 0.0,
          "description": "Exposure, in stops, from -32 to 32. Default: 0.",
          "type": "number"
        },
        "finishing": {
          "additionalProperties": false,
          "description": "Creative finishing: `looks` (at most 8 layers), `photographic`, `bloom`, `rgb_gain` [r, g, b], `contrast`, `saturation` and `vignette`. `render.effects.describe` lists the looks and the photographic defaults. Default: none.",
          "properties": {
            "bloom": {
              "type": [
                "object",
                "null"
              ]
            },
            "contrast": {
              "type": "number"
            },
            "looks": {
              "items": {
                "type": "object"
              },
              "maxItems": 8,
              "type": "array"
            },
            "photographic": {
              "type": "object"
            },
            "rgb_gain": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "saturation": {
              "type": "number"
            },
            "vignette": {
              "type": "number"
            }
          },
          "type": "object"
        },
        "tone_map": {
          "default": "reinhard",
          "description": "The tone response. Default: `reinhard`.",
          "enum": [
            "reinhard",
            "aces_fitted"
          ],
          "type": "string"
        },
        "transparent_background": {
          "default": false,
          "description": "Leave the background transparent. Default: false.",
          "type": "boolean"
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Regrade Linear Master (`render.result.regrade`).",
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
      "description": "The finished job whose linear master to regrade: it must have kept one (a CPU or GPU job\nwith `linear_exr`). Without it, or with `null`: the selected result."
    },
    "presentation": {
      "$ref": "#/$defs/RenderPresentation"
    }
  },
  "required": [
    "presentation"
  ],
  "title": "RegradeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A render job's status: what Render Progress gives for a job, and what Cancel Render and Regrade Linear Master return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | [` JobFailure `](#output-json-schema-type-jobfailure) \| ` null ` | Yes | Why it failed, or \`null\`. |  |
| ` frame ` | [` Frame `](#output-json-schema-type-frame) \| ` null ` | Yes | Its finished image, or \`null\` until it completes. |  |
| ` job ` | [` RenderJob `](#output-json-schema-type-renderjob) | Yes |  |  |
| ` options ` | ` object ` | Yes | Its options, as the render crate gives them. |  |
| ` preview_retention_skips ` | ` integer ` | Yes | Preview passes left out because both preview images were still in use. The final image is complete all the same. | minimum: ` 0 `; format: ` "uint32" ` |
| ` progress ` | [` JobProgress `](#output-json-schema-type-jobprogress) | Yes |  |  |
| ` request ` | ` object ` | Yes | The image request it runs, as the render crate gives it. |  |
| ` resolved ` | ` object ` | Yes | The backend and executor the request resolved to, and their limits. |  |
| ` scene_generation ` | ` integer ` | Yes | The design revision its scene was captured from. | minimum: ` 0 `; format: ` "uint64" ` |
| ` textures ` | ` object \| null ` | Yes | The textures it uploaded, or \`null\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` error `

- ` anyOf 1 ` — [` JobFailure `](#output-json-schema-type-jobfailure)
- ` anyOf 2 ` — ` null `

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
      "description": "Its options, as the render crate gives them.",
      "type": "object"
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
    "options",
    "textures",
    "preview_retention_skips"
  ],
  "title": "JobState",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
job?: exact completed JobId (default selected result); presentation: {exposure_ev?,tone_map?,finishing?,backdrop?,background?,transparent_background?}. Queues cancellable nondestructive PNG presentation from that retained native FLOAT32 master, not from PNG. Captured geometry/camera/lighting and source EXR remain unchanged; no path tracing, denoising, external EXR import or automatic file writes. Returns a distinct job with source identity and original-master digest. Existing frame retention and export rules still apply.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_image",
  "id": "render.result.regrade",
  "label": "Regrade Linear Master",
  "panel": "",
  "params": "job?: exact completed JobId (default selected result); presentation: {exposure_ev?,tone_map?,finishing?,backdrop?,background?,transparent_background?}. Queues cancellable nondestructive PNG presentation from that retained native FLOAT32 master, not from PNG. Captured geometry/camera/lighting and source EXR remain unchanged; no path tracing, denoising, external EXR import or automatic file writes. Returns a distinct job with source identity and original-master digest. Existing frame retention and export rules still apply.",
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
| [0.57.0](../../0.57.0/commands/render.result.regrade.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.result.regrade.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.result.regrade.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.result.regrade.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.result.regrade.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.result.regrade.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.result.regrade.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.result.regrade.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.result.regrade.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.result.regrade.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.result.regrade.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
