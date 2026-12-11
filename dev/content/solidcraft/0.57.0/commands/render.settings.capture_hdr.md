{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.settings.capture_hdr",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.settings.capture_hdr.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.settings.capture_hdr.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.settings.capture_hdr.json)

## Input JSON Schema

Copy an HDR file's bytes into the design and save a render setup that lights the product with them, in one undo step. The design keeps the bytes, so the setup still renders when the file is gone. No render device is needed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The render setup, saved or new. |  |
| ` path ` | ` string ` | Yes | The HDR file, as \`render.hdr.inspect\` takes it. |  |
| ` set ` | ` object ` | Yes | Changes to the setup the HDR is saved into, as \`render.settings.set\` takes them: at most 15 of the setup's fields. The setup they make (a saved one keeps the fields left out) must have a \`job\` with method \`cpu\_raytrace\` or \`gpu\_path\`, without an \`hdr\` or an \`environment\`. |  |
| ` assume_linear_srgb ` | ` boolean \| null ` | No | The GPU path tracer only: treat a file that declares no primaries as linear sRGB. Default: false. Refused for the CPU raytracer, even as \`null\`; the CPU raytracer needs primaries the file declares. | default: ` null ` |
| ` expected_sha256 ` | ` string \| null ` | No | The file's SHA-256 as \`render.hdr.inspect\` gave it: 64 lowercase hex digits. A file whose bytes changed since is refused, so the saved setup uses the file the caller checked. Default: no check. | default: ` null `; pattern: ` "^[0-9a-f]{64}$" ` |
| ` intensity ` | ` number ` | No | How bright the environment is, linear: 0 to 64 for the CPU raytracer, 0 to 100 for the GPU path tracer. Default: 1. | default: ` 1.0 `; format: ` "double" ` |
| ` rotation_rad ` | ` number ` | No | The environment's turn about the up axis (radians): at most 1000000 in size. Default: 0. | default: ` 0.0 `; format: ` "double" ` |
| ` samples ` | ` integer \| null ` | No | The CPU raytracer's environment samples: 1, 4, 16 or 64. Default: 16. Refused for the GPU path tracer, even as \`null\`. | default: ` null `; minimum: ` 0 `; format: ` "uint32" ` |


### Structure: ` set `

- ` backend ` — ` not specified `
- ` background ` — ` not specified `
- ` camera ` — ` not specified `
- ` coats ` — ` not specified `
- ` environment_intensity ` — ` not specified `
- ` environment_rotation ` — ` not specified `
- ` exposure_ev ` — ` not specified `
- ` format ` — ` not specified `
- ` height ` — ` not specified `
- ` job ` — ` null ` \| ` object ` \| ` object ` \| ` object `: Saved render job. Use method (raster, cpu\_raytrace or gpu\_path), not the runtime integrator key. Null clears the job. See docs/render-settings.md.
    - ` anyOf 1 ` — ` null `
    - ` anyOf 2 ` — ` object `
        - ` method ` — ` enum ` (required in this object): enum: ` ["raster"] `
        - ` transparent_background ` — ` boolean `: default: ` false `
    - ` anyOf 3 ` — ` object `
        - ` method ` — ` enum ` (required in this object): enum: ` ["cpu_raytrace"] `
        - ` options ` — ` object `: CPU options; HDR lighting samples are independent of camera samples. Progressive sampling requires primary\_samples: 1.
            - ` primary_samples ` — ` integer `: Camera rays per pixel for fixed sampling. default: ` 1 `; enum: ` [1, 4, 16] `
        - ` transparent_background ` — ` boolean `: default: ` false `
    - ` anyOf 4 ` — ` object `
        - ` method ` — ` enum ` (required in this object): enum: ` ["gpu_path"] `
        - ` options ` — ` object `: Saved GPU path tracing options.
        - ` transparent_background ` — ` boolean `: default: ` false `
- ` mode ` — ` not specified `
- ` optics ` — ` not specified `
- ` stage ` — ` not specified `
- ` surfaces ` — ` not specified `
- ` width ` — ` not specified `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copy an HDR file's bytes into the design and save a render setup that lights the product with\nthem, in one undo step. The design keeps the bytes, so the setup still renders when the file\nis gone. No render device is needed.",
  "properties": {
    "assume_linear_srgb": {
      "default": null,
      "description": "The GPU path tracer only: treat a file that declares no primaries as linear sRGB. Default:\nfalse. Refused for the CPU raytracer, even as `null`; the CPU raytracer needs primaries the\nfile declares.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "expected_sha256": {
      "default": null,
      "description": "The file's SHA-256 as `render.hdr.inspect` gave it: 64 lowercase hex digits. A file whose bytes changed since is refused, so the saved setup uses the file the caller checked. Default: no check.",
      "pattern": "^[0-9a-f]{64}$",
      "type": [
        "string",
        "null"
      ]
    },
    "intensity": {
      "default": 1.0,
      "description": "How bright the environment is, linear: 0 to 64 for the CPU raytracer, 0 to 100 for the GPU\npath tracer. Default: 1.",
      "format": "double",
      "type": "number"
    },
    "name": {
      "description": "The render setup, saved or new.",
      "type": "string"
    },
    "path": {
      "description": "The HDR file, as `render.hdr.inspect` takes it.",
      "type": "string"
    },
    "rotation_rad": {
      "default": 0.0,
      "description": "The environment's turn about the up axis (radians): at most 1000000 in size. Default: 0.",
      "format": "double",
      "type": "number"
    },
    "samples": {
      "default": null,
      "description": "The CPU raytracer's environment samples: 1, 4, 16 or 64. Default: 16. Refused for the GPU\npath tracer, even as `null`.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "set": {
      "additionalProperties": false,
      "description": "Changes to the setup the HDR is saved into, as `render.settings.set` takes them: at most 15 of the setup's fields. The setup they make (a saved one keeps the fields left out) must have a `job` with method `cpu_raytrace` or `gpu_path`, without an `hdr` or an `environment`.",
      "maxProperties": 15,
      "properties": {
        "backend": {},
        "background": {},
        "camera": {},
        "coats": {},
        "environment_intensity": {},
        "environment_rotation": {},
        "exposure_ev": {},
        "format": {},
        "height": {},
        "job": {
          "anyOf": [
            {
              "type": "null"
            },
            {
              "additionalProperties": false,
              "properties": {
                "method": {
                  "enum": [
                    "raster"
                  ]
                },
                "transparent_background": {
                  "default": false,
                  "type": "boolean"
                }
              },
              "required": [
                "method"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "method": {
                  "enum": [
                    "cpu_raytrace"
                  ]
                },
                "options": {
                  "description": "CPU options; HDR lighting samples are independent of camera samples. Progressive sampling requires primary_samples: 1.",
                  "properties": {
                    "primary_samples": {
                      "default": 1,
                      "description": "Camera rays per pixel for fixed sampling.",
                      "enum": [
                        1,
                        4,
                        16
                      ],
                      "type": "integer"
                    }
                  },
                  "type": "object"
                },
                "transparent_background": {
                  "default": false,
                  "type": "boolean"
                }
              },
              "required": [
                "method"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "method": {
                  "enum": [
                    "gpu_path"
                  ]
                },
                "options": {
                  "description": "Saved GPU path tracing options.",
                  "type": "object"
                },
                "transparent_background": {
                  "default": false,
                  "type": "boolean"
                }
              },
              "required": [
                "method"
              ],
              "type": "object"
            }
          ],
          "description": "Saved render job. Use method (raster, cpu_raytrace or gpu_path), not the runtime integrator key. Null clears the job. See docs/render-settings.md."
        },
        "mode": {},
        "optics": {},
        "stage": {},
        "surfaces": {},
        "width": {}
      },
      "type": "object"
    }
  },
  "required": [
    "name",
    "set",
    "path"
  ],
  "title": "HdrCaptureParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.settings.capture\_hdr\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The render setup. |  |
| ` resource ` | [` HdrSourceInfo `](#output-json-schema-type-hdrsourceinfo) | Yes | The HDR the design now keeps. |  |
| ` setup ` | ` not specified ` | Yes | The setup as saved, as the render settings commands give it, with its \`hdr\` set. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type HdrSourceInfo

` object `

An HDR file as \`render.hdr.inspect\` reads it, and as \`render.settings.capture\_hdr\` saves it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` encoded_bytes ` | ` integer ` | Yes | The file's size in bytes. | minimum: ` 0 `; format: ` "uint64" ` |
| ` height ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` primaries ` | ` array \| null ` | Yes | The colour primaries the file declares (Rx, Ry, Gx, Gy, Bx, By, Wx, Wy); \`null\` when it declares none. | minItems: ` 8 `; maxItems: ` 8 ` |
| ` sha256 ` | ` string ` | Yes | Its SHA-256: 64 lowercase hex digits. |  |
| ` width ` | ` integer ` | Yes | Its size in pixels. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "HdrSourceInfo": {
      "description": "An HDR file as `render.hdr.inspect` reads it, and as `render.settings.capture_hdr` saves it.",
      "properties": {
        "encoded_bytes": {
          "description": "The file's size in bytes.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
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
        "primaries": {
          "description": "The colour primaries the file declares (Rx, Ry, Gx, Gy, Bx, By, Wx, Wy); `null` when it\ndeclares none.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 8,
          "minItems": 8,
          "type": [
            "array",
            "null"
          ]
        },
        "sha256": {
          "description": "Its SHA-256: 64 lowercase hex digits.",
          "type": "string"
        },
        "width": {
          "description": "Its size in pixels.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sha256",
        "width",
        "height",
        "encoded_bytes",
        "primaries"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.settings.capture_hdr` returns.",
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
    "resource": {
      "$ref": "#/$defs/HdrSourceInfo",
      "description": "The HDR the design now keeps."
    },
    "setup": {
      "description": "The setup as saved, as the render settings commands give it, with its `hdr` set."
    }
  },
  "required": [
    "name",
    "setup",
    "resource"
  ],
  "title": "HdrCaptured",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name, set: typed CPU/GPU setup patch with hdr/environment unset; path: scoped HDR; expected_sha256?: digest returned by render.hdr.inspect (changed sources refuse); rotation_rad?:0, intensity?:1; samples?:1/4/16/64 for CPU only (default16); assume_linear_srgb?:false for GPU only. Captures immutable bytes and saves resource plus setup atomically in one undo, without a host; returns name/setup/resource metadata, never source bytes
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "render.settings.capture_hdr",
  "label": "Save Render Settings with HDR",
  "panel": "",
  "params": "name, set: typed CPU/GPU setup patch with hdr/environment unset; path: scoped HDR; expected_sha256?: digest returned by render.hdr.inspect (changed sources refuse); rotation_rad?:0, intensity?:1; samples?:1/4/16/64 for CPU only (default16); assume_linear_srgb?:false for GPU only. Captures immutable bytes and saves resource plus setup atomically in one undo, without a host; returns name/setup/resource metadata, never source bytes",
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
| [0.61.0](../../0.61.0/commands/render.settings.capture_hdr.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.settings.capture_hdr.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.settings.capture_hdr.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.settings.capture_hdr.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/render.settings.capture_hdr.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.settings.capture_hdr.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.settings.capture_hdr.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.settings.capture_hdr.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.settings.capture_hdr.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.settings.capture_hdr.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.settings.capture_hdr.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
