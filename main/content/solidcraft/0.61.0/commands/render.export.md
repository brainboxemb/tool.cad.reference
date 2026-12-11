{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.export",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.export.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.export.json)

## Input JSON Schema

Export Render Image (\`render.export\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The file to write. At most 4096 bytes, with no control characters, ending in the format's extension (\`.png\` or \`.exr\`, in any case), and within the paths this session may write. |  |
| ` format ` | [` ExportFormat `](#input-json-schema-type-exportformat) | No | The file format. Default: \`png\`. | default: ` "png" ` |
| ` job ` | [` RenderJob `](#input-json-schema-type-renderjob) \| ` null ` | No | The finished job whose image to write. Without it, or with \`null\`: the selected result. |  |
| ` overwrite ` | ` boolean ` | No | Replace a file already at \`path\`. Default: false, which refuses one. Either way the file is written whole or not at all. | default: ` false ` |


### Structure: ` job `

- ` anyOf 1 ` — [` RenderJob `](#input-json-schema-type-renderjob)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ExportFormat

` string `

The file format Export Render Image writes: \`png\`, the finished image as shown; \`exr\`, the raw linear FLOAT32 master, which the job must have kept (\`linear\_exr\`); or \`denoise\_mask\`, the categorical PNG guide mask kept with \`denoise\_diagnostics\`. The handler reads it as this type. enum: ` ["png", "exr", "denoise_mask"] `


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
    "ExportFormat": {
      "description": "The file format Export Render Image writes: `png`, the finished image as shown; `exr`,\nthe raw linear FLOAT32 master, which the job must have kept (`linear_exr`); or\n`denoise_mask`, the categorical PNG guide mask kept with `denoise_diagnostics`.\nThe handler reads it as this type.",
      "enum": [
        "png",
        "exr",
        "denoise_mask"
      ],
      "type": "string"
    },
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
  "description": "Export Render Image (`render.export`).",
  "properties": {
    "format": {
      "$ref": "#/$defs/ExportFormat",
      "default": "png",
      "description": "The file format. Default: `png`."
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
      "description": "The finished job whose image to write. Without it, or with `null`: the selected result."
    },
    "overwrite": {
      "default": false,
      "description": "Replace a file already at `path`. Default: false, which refuses one. Either way the\nfile is written whole or not at all.",
      "type": "boolean"
    },
    "path": {
      "description": "The file to write. At most 4096 bytes, with no control characters, ending in the\nformat's extension (`.png` or `.exr`, in any case), and within the paths this session\nmay write.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "ExportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.export\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` alpha ` | ` string ` | Yes | The file's alpha: \`straight\` for a colour PNG, \`coverage\_premultiplied\` for an EXR, or \`opaque\` for a guide mask. |  |
| ` bytes ` | ` integer ` | Yes | How many bytes were written. | minimum: ` 0 `; format: ` "uint" ` |
| ` denoise_mask ` | ` object \| null ` | Yes | The guide mask the job kept, including its PNG byte count, dimensions and SHA, or \`null\`. |  |
| ` encoding ` | ` string ` | Yes | The file's colour encoding: \`srgb\` for a colour PNG, \`scene\_linear\_srgb\_d65\` for an EXR, or \`categorical\_srgb\` for a guide mask. |  |
| ` format ` | [` ExportFormat `](#output-json-schema-type-exportformat) | Yes |  |  |
| ` frame ` | [` Frame `](#output-json-schema-type-frame) | Yes | The parent finished colour image, including its colour PNG hash when a guide mask is exported. The separate mask metadata describes the exported mask bytes. |  |
| ` job ` | [` RenderJob `](#output-json-schema-type-renderjob) | Yes |  |  |
| ` linear_master ` | ` object \| null ` | Yes | The linear master the job kept, as the render crate describes it, or \`null\`. |  |
| ` path ` | ` string ` | Yes | The file written, as given. |  |
| ` presentation ` | ` object \| null ` | Yes | How a regraded image was presented, as the render crate describes it, or \`null\` for an image rendered directly. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ExportFormat

` string `

The file format Export Render Image writes: \`png\`, the finished image as shown; \`exr\`, the raw linear FLOAT32 master, which the job must have kept (\`linear\_exr\`); or \`denoise\_mask\`, the categorical PNG guide mask kept with \`denoise\_diagnostics\`. The handler reads it as this type. enum: ` ["png", "exr", "denoise_mask"] `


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
    "ExportFormat": {
      "description": "The file format Export Render Image writes: `png`, the finished image as shown; `exr`,\nthe raw linear FLOAT32 master, which the job must have kept (`linear_exr`); or\n`denoise_mask`, the categorical PNG guide mask kept with `denoise_diagnostics`.\nThe handler reads it as this type.",
      "enum": [
        "png",
        "exr",
        "denoise_mask"
      ],
      "type": "string"
    },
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
  "description": "What `render.export` returns.",
  "properties": {
    "alpha": {
      "description": "The file's alpha: `straight` for a colour PNG, `coverage_premultiplied` for an EXR,\nor `opaque` for a guide mask.",
      "type": "string"
    },
    "bytes": {
      "description": "How many bytes were written.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "denoise_mask": {
      "additionalProperties": true,
      "description": "The guide mask the job kept, including its PNG byte count, dimensions and SHA, or `null`.",
      "type": [
        "object",
        "null"
      ]
    },
    "encoding": {
      "description": "The file's colour encoding: `srgb` for a colour PNG, `scene_linear_srgb_d65` for an\nEXR, or `categorical_srgb` for a guide mask.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "$ref": "#/$defs/ExportFormat"
    },
    "frame": {
      "$ref": "#/$defs/Frame",
      "description": "The parent finished colour image, including its colour PNG hash when a guide mask\nis exported. The separate mask metadata describes the exported mask bytes."
    },
    "job": {
      "$ref": "#/$defs/RenderJob"
    },
    "linear_master": {
      "additionalProperties": true,
      "description": "The linear master the job kept, as the render crate describes it, or `null`.",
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
    "path": {
      "description": "The file written, as given.",
      "type": "string"
    },
    "presentation": {
      "additionalProperties": true,
      "description": "How a regraded image was presented, as the render crate describes it, or `null` for an\nimage rendered directly.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "job",
    "path",
    "bytes",
    "format",
    "encoding",
    "alpha",
    "frame",
    "linear_master",
    "presentation",
    "denoise_mask"
  ],
  "title": "ImageExported",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
job?: {session, serial, generation} (default selected result), path: destination matching format?: png (default), exr or denoise_mask (PNG extension), overwrite?: false. Guide masks require denoise_diagnostics captured during rendering; their separate bytes, dimensions and SHA are returned under denoise_mask, while frame identifies the parent colour result. EXR requires an opt-in raw linear master retained by that completed CPU or GPU job; never converts PNG pixels. Exports a retained completed image atomically; an existing destination is preserved on failure. See docs/render-jobs.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "render.export",
  "label": "Export Render Image",
  "panel": "",
  "params": "job?: {session, serial, generation} (default selected result), path: destination matching format?: png (default), exr or denoise_mask (PNG extension), overwrite?: false. Guide masks require denoise_diagnostics captured during rendering; their separate bytes, dimensions and SHA are returned under denoise_mask, while frame identifies the parent colour result. EXR requires an opt-in raw linear master retained by that completed CPU or GPU job; never converts PNG pixels. Exports a retained completed image atomically; an existing destination is preserved on failure. See docs/render-jobs.md",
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
| [0.57.0](../../0.57.0/commands/render.export.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.export.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.export.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.export.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.export.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.export.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.export.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.export.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.export.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.export.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.export.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
