{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.library.studio.prepare",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.library.studio.prepare.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.library.studio.prepare.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.library.studio.prepare.json)

## Input JSON Schema

Convert an authored lighting rig to the numbers the renderers use, for a subject: its rectangular lights, a sun, and its passive cards as a stage. With \`name\`, also the setup a CPU raytrace would save, and what adopting a sun's indirect lighting needs. Nothing is changed. Rigs whose calibration is unresolved or that use an external sun are refused, and a light brighter than the CPU takes is refused, not scaled.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center_mm ` | ` array ` of (` number `) | Yes | The subject's centre, in mm: each within ±1e12. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` id ` | ` string ` | Yes | The rig (\`RIG-…\`). | pattern: ` "^[A-Za-z0-9_-]{1,128}$" ` |
| ` subject_extent_mm ` | ` number ` | Yes | The subject's largest size, in mm: 0.001 to 1000000. | minimum: ` 0.001 `; maximum: ` 1000000.0 `; format: ` "double" ` |
| ` variant ` | ` string ` | Yes | \`complete\`, or \`emitters\_only\` for a rig with passive cards, which it leaves out. | enum: ` ["complete", "emitters_only"] ` |
| ` enable_indirect ` | ` boolean ` | No | Has no effect when \`name\` is given: the reply's \`cpu.indirect\_adoption\` already shows what \`render.library.studio.apply\` would adopt. Without \`name\`, \`true\` is refused (as is a non-empty \`set\`). Default: false. | default: ` false ` |
| ` name ` | ` string \| null ` | No | The render setup to work out the CPU projection in, saved or new. Without it, only the rig's numbers are returned, and \`set\` and \`enable\_indirect\` are refused. Default: none. |  |
| ` set ` | ` object ` | No | Changes to the setup before the rig is projected, as \`render.settings.set\` takes them: an object of at most 15 of the setup's fields. Only with \`name\`; the setup must render with the CPU raytracer. Default: none. | default: ` {} ` |


### Structure: ` center_mm `

- ` Array item ` — ` number `: minimum: ` -1000000000000.0 `; maximum: ` 1000000000000.0 `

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
  "description": "Convert an authored lighting rig to the numbers the renderers use, for a subject: its\nrectangular lights, a sun, and its passive cards as a stage. With `name`, also the setup a\nCPU raytrace would save, and what adopting a sun's indirect lighting needs. Nothing is\nchanged. Rigs whose calibration is unresolved or that use an external sun are refused, and a\nlight brighter than the CPU takes is refused, not scaled.",
  "properties": {
    "center_mm": {
      "description": "The subject's centre, in mm: each within ±1e12.",
      "items": {
        "maximum": 1000000000000.0,
        "minimum": -1000000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "enable_indirect": {
      "default": false,
      "description": "Has no effect when `name` is given: the reply's `cpu.indirect_adoption` already shows what\n`render.library.studio.apply` would adopt. Without `name`, `true` is refused (as is a\nnon-empty `set`). Default: false.",
      "type": "boolean"
    },
    "id": {
      "description": "The rig (`RIG-…`).",
      "pattern": "^[A-Za-z0-9_-]{1,128}$",
      "type": "string"
    },
    "name": {
      "description": "The render setup to work out the CPU projection in, saved or new. Without it, only the\nrig's numbers are returned, and `set` and `enable_indirect` are refused. Default: none.",
      "type": [
        "string",
        "null"
      ]
    },
    "set": {
      "additionalProperties": false,
      "default": {},
      "description": "Changes to the setup before the rig is projected, as `render.settings.set` takes them: an\nobject of at most 15 of the setup's fields. Only with `name`; the setup must render with\nthe CPU raytracer. Default: none.",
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
    },
    "subject_extent_mm": {
      "description": "The subject's largest size, in mm: 0.001 to 1000000.",
      "format": "double",
      "maximum": 1000000.0,
      "minimum": 0.001,
      "type": "number"
    },
    "variant": {
      "description": "`complete`, or `emitters_only` for a rig with passive cards, which it leaves out.",
      "enum": [
        "complete",
        "emitters_only"
      ],
      "type": "string"
    }
  },
  "required": [
    "id",
    "variant",
    "center_mm",
    "subject_extent_mm"
  ],
  "title": "StudioPrepareParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.studio.prepare\` returns. With \`name\`, also the CPU projection.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_changed ` | ` boolean ` | Yes | Always false. |  |
| ` lighting ` | ` object ` | Yes | The rig's lights as the renderers take them. |  |
| ` projection ` | [` RigProjection `](#output-json-schema-type-rigprojection) | Yes | What the rig was scaled to. |  |
| ` requires_geometry_clearance_review ` | ` boolean ` | Yes | Always true: the lights' distance from the subject needs a look. |  |
| ` stage ` | ` array ` of (` object `) | Yes | The rig's passive cards as stage panels; empty for \`emitters\_only\` and for a rig without cards. |  |
| ` executor ` | ` string ` | No | Always \`cpu-raytrace\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` indirect_adoption ` | [` IndirectAdoption `](#output-json-schema-type-indirectadoption) \| ` null ` | No | What \`enable\_indirect\` adopts; \`null\` when no sun needs it. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` requires_indirect ` | ` boolean ` | No | Whether a sun needs indirect lighting the setup lacks. |  |
| ` revision ` | ` integer ` | No | The design's revision it was read at: pass it as \`expected\_revision\` to apply. | minimum: ` 0 `; format: ` "uint64" ` |
| ` setup ` | ` object ` | No | The setup the rig would give, not saved. |  |


### Structure: ` indirect_adoption `

- ` anyOf 1 ` — [` IndirectAdoption `](#output-json-schema-type-indirectadoption)
- ` anyOf 2 ` — ` null `

### Structure: ` lighting `

- ` area_lights ` — ` array ` of (` object `) (required in this object)
    - ` Array item ` — ` object `
        - ` center ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `: minimum: ` -1.7976931348623157e+308 `; maximum: ` 1.7976931348623157e+308 `
        - ` radiance ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `: minimum: ` -1.7976931348623157e+308 `; maximum: ` 1.7976931348623157e+308 `
        - ` u ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `: minimum: ` -1.7976931348623157e+308 `; maximum: ` 1.7976931348623157e+308 `
        - ` v ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `: minimum: ` -1.7976931348623157e+308 `; maximum: ` 1.7976931348623157e+308 `
- ` environment ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: minimum: ` -1.7976931348623157e+308 `; maximum: ` 1.7976931348623157e+308 `
- ` sun ` — ` object ` \| ` null ` (required in this object): A distant disk; \`null\` when the rig has none.
    - ` anyOf 1 ` — ` object `
        - ` angular_radius_rad ` — ` number ` (required in this object)
        - ` direction ` — ` array ` of (` number `) (required in this object): Unit vector toward the sun. minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` radiance ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `: minimum: ` -1.7976931348623157e+308 `; maximum: ` 1.7976931348623157e+308 `
    - ` anyOf 2 ` — ` null `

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

### Structure: ` stage `

- ` Array item ` — ` object `
    - ` center_mm ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: minimum: ` -1.7976931348623157e+308 `; maximum: ` 1.7976931348623157e+308 `
    - ` half_u_mm ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: minimum: ` -1.7976931348623157e+308 `; maximum: ` 1.7976931348623157e+308 `
    - ` half_v_mm ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: minimum: ` -1.7976931348623157e+308 `; maximum: ` 1.7976931348623157e+308 `
    - ` id ` — ` string ` (required in this object)
    - ` reflectance_linear ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: minimum: ` -1.7976931348623157e+308 `; maximum: ` 1.7976931348623157e+308 `

### Referenced types

#### Output JSON Schema type IndirectAdoption

` object `

The indirect lighting a CPU sun rig adopts.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path_depth ` | ` integer ` | Yes | Always 8. | minimum: ` 0 `; format: ` "uint32" ` |
| ` primary_samples ` | ` integer ` | Yes | Always 1. | minimum: ` 0 `; format: ` "uint32" ` |
| ` progressive_if_absent ` | [` ProgressiveDefaults `](#output-json-schema-type-progressivedefaults) | Yes | The progressive settings given when the setup has none. |  |
| ` shadows ` | ` boolean ` | Yes | Always true. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ProgressiveDefaults

` object `

The progressive sampling a CPU setup gets when it has none.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` samples_per_pixel ` | ` integer ` | Yes | Always 16. | minimum: ` 0 `; format: ` "uint32" ` |
| ` seed ` | ` integer ` | Yes | Always 0. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RigProjection

` object `

What a rig was scaled to.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | The rig. |  |
| ` passive_cards_included ` | ` integer ` | Yes | The passive cards in the stage: all of them for \`complete\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` passive_cards_omitted ` | ` integer ` | Yes | The passive cards left out: all of them for \`emitters\_only\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` physical_units ` | ` string ` | Yes | Always says the lengths are world millimetres and the radiance is relative linear sRGB. |  |
| ` reference_calibration_not_remeasured ` | ` boolean ` | Yes | Always true: the rig's calibration is as authored. |  |
| ` scale ` | ` number ` | Yes | The rig's size in mm divided by 1000. | format: ` "double" ` |
| ` variant ` | ` string ` | Yes | The variant asked for. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "IndirectAdoption": {
      "description": "The indirect lighting a CPU sun rig adopts.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path_depth": {
          "description": "Always 8.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "primary_samples": {
          "description": "Always 1.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "progressive_if_absent": {
          "$ref": "#/$defs/ProgressiveDefaults",
          "description": "The progressive settings given when the setup has none."
        },
        "shadows": {
          "description": "Always true.",
          "type": "boolean"
        }
      },
      "required": [
        "path_depth",
        "progressive_if_absent",
        "primary_samples",
        "shadows"
      ],
      "type": "object"
    },
    "ProgressiveDefaults": {
      "description": "The progressive sampling a CPU setup gets when it has none.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "samples_per_pixel": {
          "description": "Always 16.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "seed": {
          "description": "Always 0.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "samples_per_pixel",
        "seed"
      ],
      "type": "object"
    },
    "RigProjection": {
      "description": "What a rig was scaled to.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The rig.",
          "type": "string"
        },
        "passive_cards_included": {
          "description": "The passive cards in the stage: all of them for `complete`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "passive_cards_omitted": {
          "description": "The passive cards left out: all of them for `emitters_only`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "physical_units": {
          "description": "Always says the lengths are world millimetres and the radiance is relative linear sRGB.",
          "type": "string"
        },
        "reference_calibration_not_remeasured": {
          "description": "Always true: the rig's calibration is as authored.",
          "type": "boolean"
        },
        "scale": {
          "description": "The rig's size in mm divided by 1000.",
          "format": "double",
          "type": "number"
        },
        "variant": {
          "description": "The variant asked for.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "variant",
        "passive_cards_omitted",
        "passive_cards_included",
        "scale",
        "physical_units",
        "reference_calibration_not_remeasured"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.library.studio.prepare` returns. With `name`, also the CPU projection.",
  "properties": {
    "document_changed": {
      "description": "Always false.",
      "type": "boolean"
    },
    "executor": {
      "description": "Always `cpu-raytrace`.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "indirect_adoption": {
      "anyOf": [
        {
          "$ref": "#/$defs/IndirectAdoption"
        },
        {
          "type": "null"
        }
      ],
      "description": "What `enable_indirect` adopts; `null` when no sun needs it."
    },
    "lighting": {
      "description": "The rig's lights as the renderers take them.",
      "properties": {
        "area_lights": {
          "items": {
            "properties": {
              "center": {
                "items": {
                  "maximum": 1.7976931348623157e+308,
                  "minimum": -1.7976931348623157e+308,
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "radiance": {
                "items": {
                  "maximum": 1.7976931348623157e+308,
                  "minimum": -1.7976931348623157e+308,
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "u": {
                "items": {
                  "maximum": 1.7976931348623157e+308,
                  "minimum": -1.7976931348623157e+308,
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "v": {
                "items": {
                  "maximum": 1.7976931348623157e+308,
                  "minimum": -1.7976931348623157e+308,
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              }
            },
            "required": [
              "center",
              "u",
              "v",
              "radiance"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "environment": {
          "items": {
            "maximum": 1.7976931348623157e+308,
            "minimum": -1.7976931348623157e+308,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "sun": {
          "anyOf": [
            {
              "properties": {
                "angular_radius_rad": {
                  "type": "number"
                },
                "direction": {
                  "description": "Unit vector toward the sun.",
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                },
                "radiance": {
                  "items": {
                    "maximum": 1.7976931348623157e+308,
                    "minimum": -1.7976931348623157e+308,
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              },
              "required": [
                "direction",
                "angular_radius_rad",
                "radiance"
              ],
              "type": "object"
            },
            {
              "type": "null"
            }
          ],
          "description": "A distant disk; `null` when the rig has none."
        }
      },
      "required": [
        "sun",
        "environment",
        "area_lights"
      ],
      "type": "object"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "projection": {
      "$ref": "#/$defs/RigProjection",
      "description": "What the rig was scaled to."
    },
    "requires_geometry_clearance_review": {
      "description": "Always true: the lights' distance from the subject needs a look.",
      "type": "boolean"
    },
    "requires_indirect": {
      "description": "Whether a sun needs indirect lighting the setup lacks.",
      "type": "boolean"
    },
    "revision": {
      "description": "The design's revision it was read at: pass it as `expected_revision` to apply.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "setup": {
      "description": "The setup the rig would give, not saved.",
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
    "stage": {
      "description": "The rig's passive cards as stage panels; empty for `emitters_only` and for a rig without\ncards.",
      "items": {
        "properties": {
          "center_mm": {
            "items": {
              "maximum": 1.7976931348623157e+308,
              "minimum": -1.7976931348623157e+308,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "half_u_mm": {
            "items": {
              "maximum": 1.7976931348623157e+308,
              "minimum": -1.7976931348623157e+308,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "half_v_mm": {
            "items": {
              "maximum": 1.7976931348623157e+308,
              "minimum": -1.7976931348623157e+308,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "id": {
            "type": "string"
          },
          "reflectance_linear": {
            "items": {
              "maximum": 1.7976931348623157e+308,
              "minimum": -1.7976931348623157e+308,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "id",
          "center_mm",
          "half_u_mm",
          "half_v_mm",
          "reflectance_linear"
        ],
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "lighting",
    "stage",
    "projection",
    "requires_geometry_clearance_review",
    "document_changed"
  ],
  "title": "StudioPrepared",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: RIG-*; variant: complete for emitter-only rigs, emitters_only for rigs with passive cards; center_mm and subject_extent_mm required. Converts exact rectangular half-edges and solar direction/radius. Optional name and typed CPU set return the complete CPU projection and explicit indirect-lighting adoption plan; authored radiance beyond CPU intensity64 refuses without scaling. Blocked calibration and external-sun rigs refuse. Returns a geometry-clearance review requirement; does not create cards or modify the scene.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "render.library.studio.prepare",
  "label": "Prepare Authored Studio Lights",
  "panel": "",
  "params": "id: RIG-*; variant: complete for emitter-only rigs, emitters_only for rigs with passive cards; center_mm and subject_extent_mm required. Converts exact rectangular half-edges and solar direction/radius. Optional name and typed CPU set return the complete CPU projection and explicit indirect-lighting adoption plan; authored radiance beyond CPU intensity64 refuses without scaling. Blocked calibration and external-sun rigs refuse. Returns a geometry-clearance review requirement; does not create cards or modify the scene.",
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
| [0.57.0](../../0.57.0/commands/render.library.studio.prepare.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.library.studio.prepare.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.library.studio.prepare.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.library.studio.prepare.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/render.library.studio.prepare.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.library.studio.prepare.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.library.studio.prepare.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.library.studio.prepare.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.library.studio.prepare.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.library.studio.prepare.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.library.studio.prepare.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
