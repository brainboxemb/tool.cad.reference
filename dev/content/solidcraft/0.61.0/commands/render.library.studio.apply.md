{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.library.studio.apply",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.library.studio.apply.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.library.studio.apply.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.library.studio.apply.json)

## Input JSON Schema

Save an authored lighting rig in a CPU raytrace or GPU path setup for a subject, in one undo step: its lights, and its passive cards as the setup's stage. The setup's existing lighting and environment go, and with them an existing stage only with \`replace\_stage\`. The subject's clearance from the lights is checked against bounding boxes, not exact geometry.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The render setup, saved or new. |  |
| ` replace_lighting_and_environment ` | ` true ` | Yes | Must be true: the rig replaces the setup's lighting and environment, so that one thing owns the energy. |  |
| ` rig ` | [` RigInput `](#input-json-schema-type-riginput) | Yes | The rig and the subject it is scaled to. |  |
| ` enable_indirect ` | ` boolean ` | No | Adopt the indirect lighting a CPU sun rig needs, as \`render.library.studio.prepare\` reports it. Without it, such a rig is refused. Default: false. | default: ` false ` |
| ` expected_revision ` | ` integer \| null ` | No | The design's revision when the caller last read it, as \`render.library.studio.prepare\` gives it. If the design changed since, the call is refused. Default: not checked. | minimum: ` 0 ` |
| ` replace_stage ` | ` boolean ` | No | Replace a stage the setup already has. Without it, such a setup is refused. Default: false. | default: ` false ` |
| ` set ` | ` object ` | No | Changes to the setup before the rig is added, as \`render.settings.set\` takes them: an object of at most 15 of the setup's fields. The setup must render with the CPU raytracer or the GPU path tracer. Default: none. | default: ` {} ` |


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

### Referenced types

#### Input JSON Schema type RigInput

` object `

A rig as the studio commands take it: which authored rig, how much of it, and where the subject is.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center_mm ` | ` array ` of (` number `) | Yes | The subject's centre, in mm: each within ±1e12. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` id ` | ` string ` | Yes | The rig, as \`render.library.list\` gives its id with \`kind\` \`rigs\` (\`RIG-…\`). | pattern: ` "^[A-Za-z0-9_-]{1,128}$" ` |
| ` subject_extent_mm ` | ` number ` | Yes | The subject's largest size, in mm: 0.001 to 1000000. The rig scales to it. | minimum: ` 0.001 `; maximum: ` 1000000.0 `; format: ` "double" ` |
| ` variant ` | ` string ` | Yes | \`complete\` for every rig, \`emitters\_only\` for a rig with passive cards, which it leaves out. | enum: ` ["complete", "emitters_only"] ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "RigInput": {
      "additionalProperties": false,
      "description": "A rig as the studio commands take it: which authored rig, how much of it, and where the\nsubject is.",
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
        "id": {
          "description": "The rig, as `render.library.list` gives its id with `kind` `rigs` (`RIG-…`).",
          "pattern": "^[A-Za-z0-9_-]{1,128}$",
          "type": "string"
        },
        "subject_extent_mm": {
          "description": "The subject's largest size, in mm: 0.001 to 1000000. The rig scales to it.",
          "format": "double",
          "maximum": 1000000.0,
          "minimum": 0.001,
          "type": "number"
        },
        "variant": {
          "description": "`complete` for every rig, `emitters_only` for a rig with passive cards, which it leaves\nout.",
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
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Save an authored lighting rig in a CPU raytrace or GPU path setup for a subject, in one undo\nstep: its lights, and its passive cards as the setup's stage. The setup's existing lighting\nand environment go, and with them an existing stage only with `replace_stage`. The subject's\nclearance from the lights is checked against bounding boxes, not exact geometry.",
  "properties": {
    "enable_indirect": {
      "default": false,
      "description": "Adopt the indirect lighting a CPU sun rig needs, as `render.library.studio.prepare`\nreports it. Without it, such a rig is refused. Default: false.",
      "type": "boolean"
    },
    "expected_revision": {
      "description": "The design's revision when the caller last read it, as `render.library.studio.prepare`\ngives it. If the design changed since, the call is refused. Default: not checked.",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "name": {
      "description": "The render setup, saved or new.",
      "type": "string"
    },
    "replace_lighting_and_environment": {
      "const": true,
      "description": "Must be true: the rig replaces the setup's lighting and environment, so that one thing\nowns the energy.",
      "type": "boolean"
    },
    "replace_stage": {
      "default": false,
      "description": "Replace a stage the setup already has. Without it, such a setup is refused. Default: false.",
      "type": "boolean"
    },
    "rig": {
      "$ref": "#/$defs/RigInput",
      "description": "The rig and the subject it is scaled to."
    },
    "set": {
      "additionalProperties": false,
      "default": {},
      "description": "Changes to the setup before the rig is added, as `render.settings.set` takes them: an\nobject of at most 15 of the setup's fields. The setup must render with the CPU raytracer\nor the GPU path tracer. Default: none.",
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
    "rig",
    "name",
    "replace_lighting_and_environment"
  ],
  "title": "StudioApplyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.studio.apply\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clearance ` | ` string ` | Yes | Says the clearance was checked against bounding boxes, not exact geometry. |  |
| ` name ` | ` string ` | Yes | The render setup. |  |
| ` projection ` | [` RigProjection `](#output-json-schema-type-rigprojection) | Yes | What the rig was scaled to. |  |
| ` setup ` | ` object ` | Yes | The setup as saved, as the render settings commands give it. |  |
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

### Referenced types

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
  "description": "What `render.library.studio.apply` returns.",
  "properties": {
    "clearance": {
      "description": "Says the clearance was checked against bounding boxes, not exact geometry.",
      "type": "string"
    },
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
    "projection": {
      "$ref": "#/$defs/RigProjection",
      "description": "What the rig was scaled to."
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
    }
  },
  "required": [
    "name",
    "setup",
    "projection",
    "clearance"
  ],
  "title": "StudioApplied",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
rig: id, variant, center_mm and subject_extent_mm; name; set?: typed CPU/GPU setup patch; expected_revision?:u64; enable_indirect?:false (explicit CPU Sun adoption after review); replace_lighting_and_environment:true required. Saves the explicit rig projection in one undo, removing prior lighting/environment only with that confirmation. Subject clearance still needs review; passive cards are never silently omitted.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "render.library.studio.apply",
  "label": "Apply Authored Studio Lights",
  "panel": "",
  "params": "rig: id, variant, center_mm and subject_extent_mm; name; set?: typed CPU/GPU setup patch; expected_revision?:u64; enable_indirect?:false (explicit CPU Sun adoption after review); replace_lighting_and_environment:true required. Saves the explicit rig projection in one undo, removing prior lighting/environment only with that confirmation. Subject clearance still needs review; passive cards are never silently omitted.",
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
| [0.57.0](../../0.57.0/commands/render.library.studio.apply.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.library.studio.apply.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.library.studio.apply.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.library.studio.apply.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/render.library.studio.apply.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.library.studio.apply.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.library.studio.apply.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.library.studio.apply.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.library.studio.apply.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.library.studio.apply.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.library.studio.apply.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
