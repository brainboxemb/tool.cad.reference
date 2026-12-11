{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.library.environment.apply",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.library.environment.apply.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.library.environment.apply.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.library.environment.apply.json)

## Input JSON Schema

Save a built-in HDR environment (a library \`HDR-…\`) in a CPU raytrace or GPU path setup, in one undo step. The image's original bytes are checked against their hash and kept in the design, so it reopens without the library. The setup's existing environment is replaced only with \`replace\_environment\`. An HDR that carries the sun cannot be used beside an analytic sun.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | The HDR, as \`render.library.list\` gives its id (\`HDR-…\`). | pattern: ` "^[A-Za-z0-9_-]{1,128}$" ` |
| ` name ` | ` string ` | Yes | The render setup, saved or new: trimmed, 1 to 128 bytes, without control characters. |  |
| ` intensity ` | ` number ` | No | The environment's brightness, linear: 0 to 64 for a CPU setup, 0 to 100 for a GPU one. Default: 1. | default: ` 1.0 `; minimum: ` 0.0 `; maximum: ` 100.0 `; format: ` "double" ` |
| ` replace_environment ` | ` boolean ` | No | Replace an environment the setup already has: an HDR, a sky or a constant one. Without it, such a setup is refused. Default: false. | default: ` false ` |
| ` rotation_rad ` | ` number ` | No | The image's rotation as authored, in radians: finite, within ±1000000. The reply gives the rotation the renderers use, which has the image's origin offset by π. Default: 0. | default: ` 0.0 `; minimum: ` -1000000.0 `; maximum: ` 1000000.0 `; format: ` "double" ` |
| ` samples ` | ` integer ` | No | A CPU setup's samples per lighting estimate: 1, 4, 16 or 64. A GPU setup reads it and ignores it. Default: 16. This is independent of camera sampling: set.job.options.primary\_samples defaults to 1; choose 4 or 16 for fixed CPU antialiasing, or configure progressive sampling. | default: ` 16 `; minimum: ` 0 `; format: ` "uint32" ` |
| ` set ` | ` object ` | No | Changes to the setup before the HDR is added, as \`render.settings.set\` takes them: an object of at most 15 of the setup's fields. The setup must render with the CPU raytracer or the GPU path tracer. Default: none. | default: ` {} ` |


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
  "description": "Save a built-in HDR environment (a library `HDR-…`) in a CPU raytrace or GPU path setup, in\none undo step. The image's original bytes are checked against their hash and kept in the\ndesign, so it reopens without the library. The setup's existing environment is replaced only\nwith `replace_environment`. An HDR that carries the sun cannot be used beside an analytic sun.",
  "properties": {
    "id": {
      "description": "The HDR, as `render.library.list` gives its id (`HDR-…`).",
      "pattern": "^[A-Za-z0-9_-]{1,128}$",
      "type": "string"
    },
    "intensity": {
      "default": 1.0,
      "description": "The environment's brightness, linear: 0 to 64 for a CPU setup, 0 to 100 for a GPU one.\nDefault: 1.",
      "format": "double",
      "maximum": 100.0,
      "minimum": 0.0,
      "type": "number"
    },
    "name": {
      "description": "The render setup, saved or new: trimmed, 1 to 128 bytes, without control characters.",
      "type": "string"
    },
    "replace_environment": {
      "default": false,
      "description": "Replace an environment the setup already has: an HDR, a sky or a constant one. Without\nit, such a setup is refused. Default: false.",
      "type": "boolean"
    },
    "rotation_rad": {
      "default": 0.0,
      "description": "The image's rotation as authored, in radians: finite, within ±1000000. The reply gives the\nrotation the renderers use, which has the image's origin offset by π. Default: 0.",
      "format": "double",
      "maximum": 1000000.0,
      "minimum": -1000000.0,
      "type": "number"
    },
    "samples": {
      "default": 16,
      "description": "A CPU setup's samples per lighting estimate: 1, 4, 16 or 64. A GPU setup reads it and\nignores it. Default: 16. This is independent of camera sampling:\nset.job.options.primary_samples defaults to 1; choose 4 or 16 for\nfixed CPU antialiasing, or configure progressive sampling.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "set": {
      "additionalProperties": false,
      "default": {},
      "description": "Changes to the setup before the HDR is added, as `render.settings.set` takes them: an\nobject of at most 15 of the setup's fields. The setup must render with the CPU raytracer\nor the GPU path tracer. Default: none.",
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
    "id",
    "name"
  ],
  "title": "EnvironmentApplyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.environment.apply\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` author_rotation_rad ` | ` number ` | Yes | The rotation as given, in radians. | format: ` "double" ` |
| ` id ` | ` string ` | Yes | The HDR's id. |  |
| ` name ` | ` string ` | Yes | The render setup. |  |
| ` native_rotation_rad ` | ` number ` | Yes | The rotation the setup keeps: the authored one plus \`orientation\_offset\_rad\`, within 0 to 2π. | format: ` "double" ` |
| ` orientation_offset_rad ` | ` number ` | Yes | Always π: where the image's origin sits in the renderers. | format: ` "double" ` |
| ` resource ` | ` string ` | Yes | The image's SHA-256 in hex, the id the design keeps its bytes under. |  |
| ` self_contained ` | ` boolean ` | Yes | Always true: the design keeps the image's bytes. |  |
| ` setup ` | ` object ` | Yes | The setup as saved, as the render settings commands give it. |  |
| ` source_sha256 ` | ` string ` | Yes | The SHA-256 the library records for the image, in hex: the same as \`resource\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` setup `

- ` backend ` — ` string ` (required in this object)
- ` background ` — ` array ` of (` integer `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `
- ` camera ` — ` object ` (required in this object)
- ` coats ` — ` not specified `
- ` environment_intensity ` — ` number ` (required in this object)
- ` environment_rotation ` — ` number ` (required in this object)
- ` exposure_ev ` — ` number ` (required in this object)
- ` format ` — ` string ` (required in this object)
- ` height ` — ` integer ` (required in this object): minimum: ` 0 `
- ` job ` — ` object `
- ` mode ` — ` string ` (required in this object)
- ` optics ` — ` not specified `
- ` stage ` — ` array<not specified> `
- ` surfaces ` — ` not specified `
- ` width ` — ` integer ` (required in this object): minimum: ` 0 `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.library.environment.apply` returns.",
  "properties": {
    "author_rotation_rad": {
      "description": "The rotation as given, in radians.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The HDR's id.",
      "type": "string"
    },
    "name": {
      "description": "The render setup.",
      "type": "string"
    },
    "native_rotation_rad": {
      "description": "The rotation the setup keeps: the authored one plus `orientation_offset_rad`, within 0 to\n2π.",
      "format": "double",
      "type": "number"
    },
    "orientation_offset_rad": {
      "description": "Always π: where the image's origin sits in the renderers.",
      "format": "double",
      "type": "number"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "resource": {
      "description": "The image's SHA-256 in hex, the id the design keeps its bytes under.",
      "type": "string"
    },
    "self_contained": {
      "description": "Always true: the design keeps the image's bytes.",
      "type": "boolean"
    },
    "setup": {
      "description": "The setup as saved, as the render settings commands give it.",
      "properties": {
        "backend": {
          "type": "string"
        },
        "background": {
          "items": {
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "camera": {
          "type": "object"
        },
        "coats": {},
        "environment_intensity": {
          "type": "number"
        },
        "environment_rotation": {
          "type": "number"
        },
        "exposure_ev": {
          "type": "number"
        },
        "format": {
          "type": "string"
        },
        "height": {
          "minimum": 0,
          "type": "integer"
        },
        "job": {
          "type": "object"
        },
        "mode": {
          "type": "string"
        },
        "optics": {},
        "stage": {
          "type": "array"
        },
        "surfaces": {},
        "width": {
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "backend",
        "mode",
        "camera",
        "width",
        "height",
        "format",
        "exposure_ev",
        "environment_rotation",
        "environment_intensity",
        "background"
      ],
      "type": "object"
    },
    "source_sha256": {
      "description": "The SHA-256 the library records for the image, in hex: the same as `resource`.",
      "type": "string"
    }
  },
  "required": [
    "id",
    "name",
    "setup",
    "resource",
    "author_rotation_rad",
    "native_rotation_rad",
    "orientation_offset_rad",
    "self_contained",
    "source_sha256"
  ],
  "title": "EnvironmentApplied",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: HDR-*; name: saved setup; set?: typed CPU/GPU setup patch; rotation_rad?: authored rotation (native origin offset is explicit in the reply); intensity?:1; samples?:16 for CPU; replace_environment?:false. Hash-verifies and embeds original bytes, saves one atomic undo without external files or a render device. An HDR-owned sun cannot duplicate an analytic sun.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "render.library.environment.apply",
  "label": "Apply Built-in HDR Environment",
  "panel": "",
  "params": "id: HDR-*; name: saved setup; set?: typed CPU/GPU setup patch; rotation_rad?: authored rotation (native origin offset is explicit in the reply); intensity?:1; samples?:16 for CPU; replace_environment?:false. Hash-verifies and embeds original bytes, saves one atomic undo without external files or a render device. An HDR-owned sun cannot duplicate an analytic sun.",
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
| [0.61.0](../../0.61.0/commands/render.library.environment.apply.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.library.environment.apply.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.library.environment.apply.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.library.environment.apply.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/render.library.environment.apply.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.library.environment.apply.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.library.environment.apply.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.library.environment.apply.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.library.environment.apply.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.library.environment.apply.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.library.environment.apply.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
