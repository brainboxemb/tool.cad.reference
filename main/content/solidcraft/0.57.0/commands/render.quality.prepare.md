{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.quality.prepare",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.quality.prepare.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.quality.prepare.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.quality.prepare.json)

## Input JSON Schema

Work out the GPU path tracer's fixed sampling budget for a quality profile: the image size, samples, depth and seed it asks for. Nothing is saved, and the design doesn't change. A profile the GPU path tracer can't meet whole is refused, never silently reduced.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` acknowledge_omissions ` | ` boolean ` | Yes | Agree that the budget leaves out what the profile asks for beyond a fixed budget (see \`omitted\` in the reply). Required as true. |  |
| ` id ` | ` string ` | Yes | The quality profile: \`Q-\` and its number, as \`render.library.list\` with \`kind: quality\` gives it. |  |
| ` variant ` | ` string ` | Yes | \`fixed\_samples\_png\` for GPU or \`cpu\_progressive\_png\` for CPU cost budgets. | enum: ` ["fixed_samples_png", "cpu_progressive_png"] ` |
| ` cpu ` | [` CpuQuality `](#input-json-schema-type-cpuquality) \| ` null ` | No | Optional CPU budget/adaptive context; refused for the GPU variant. |  |


### Structure: ` cpu `

- ` anyOf 1 ` — [` CpuQuality `](#input-json-schema-type-cpuquality)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CpuQuality

` object `

CPU quality context, deserialized with the renderer's original field types.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` adaptive ` | ` null ` \| ` object ` | No |  | default: ` null ` |
| ` minimum_budget ` | ` string ` | No |  | default: ` "compact" `; enum: ` ["compact", "studio", "workstation"] ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CpuQuality": {
      "additionalProperties": false,
      "description": "CPU quality context, deserialized with the renderer's original field types.",
      "properties": {
        "adaptive": {
          "anyOf": [
            {
              "type": "null"
            },
            {
              "additionalProperties": false,
              "properties": {
                "absolute_error": {
                  "type": "number"
                },
                "coverage_error": {
                  "type": "number"
                },
                "min_samples": {
                  "maximum": 4294967295,
                  "minimum": 0,
                  "type": "integer"
                },
                "pilot_samples": {
                  "maximum": 4294967295,
                  "minimum": 0,
                  "type": "integer"
                },
                "relative_error": {
                  "type": "number"
                }
              },
              "type": "object"
            }
          ],
          "default": null
        },
        "minimum_budget": {
          "default": "compact",
          "enum": [
            "compact",
            "studio",
            "workstation"
          ],
          "type": "string"
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Work out the GPU path tracer's fixed sampling budget for a quality profile: the image size,\nsamples, depth and seed it asks for. Nothing is saved, and the design doesn't change. A\nprofile the GPU path tracer can't meet whole is refused, never silently reduced.",
  "properties": {
    "acknowledge_omissions": {
      "description": "Agree that the budget leaves out what the profile asks for beyond a fixed budget (see\n`omitted` in the reply). Required as true.",
      "type": "boolean"
    },
    "cpu": {
      "anyOf": [
        {
          "$ref": "#/$defs/CpuQuality"
        },
        {
          "type": "null"
        }
      ],
      "description": "Optional CPU budget/adaptive context; refused for the GPU variant."
    },
    "id": {
      "description": "The quality profile: `Q-` and its number, as `render.library.list` with `kind: quality`\ngives it.",
      "type": "string"
    },
    "variant": {
      "description": "`fixed_samples_png` for GPU or `cpu_progressive_png` for CPU cost budgets.",
      "enum": [
        "fixed_samples_png",
        "cpu_progressive_png"
      ],
      "type": "string"
    }
  },
  "required": [
    "id",
    "variant",
    "acknowledge_omissions"
  ],
  "title": "QualityParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Both quality command projections; each serialized branch retains its existing fields.

- ` anyOf 1 ` — [` QualityPlan `](#output-json-schema-type-qualityplan)
- ` anyOf 2 ` — [` CpuQualityPlan `](#output-json-schema-type-cpuqualityplan)

### Referenced types

#### Output JSON Schema type CpuProgressive

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` samples_per_pixel ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` seed ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CpuQualityContext

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` adaptive ` | ` null ` \| ` object ` | Yes |  |  |
| ` minimum_budget ` | ` string ` | Yes |  | enum: ` ["compact", "studio", "workstation"] ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CpuQualityOptions

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` budget ` | ` string ` | Yes |  | enum: ` ["compact", "studio", "workstation"] ` |
| ` progressive ` | [` CpuProgressive `](#output-json-schema-type-cpuprogressive) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CpuQualityPlan

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed_fields ` | ` array ` of (` string `) | Yes |  |  |
| ` cpu_context ` | [` CpuQualityContext `](#output-json-schema-type-cpuqualitycontext) | Yes |  |  |
| ` cpu_options ` | [` CpuQualityOptions `](#output-json-schema-type-cpuqualityoptions) | Yes |  |  |
| ` document_changed ` | ` boolean ` | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |
| ` name ` | ` string \| null ` | Yes |  |  |
| ` omitted ` | ` array ` of (` string `) | Yes |  |  |
| ` preserves ` | ` array ` of (` string `) | Yes |  |  |
| ` requires_progressive ` | ` boolean ` | Yes |  |  |
| ` revision ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` settings ` | [` QualitySize `](#output-json-schema-type-qualitysize) | Yes |  |  |
| ` source ` | ` object ` | Yes |  |  |
| ` source_unchanged ` | ` boolean ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  |  |
| ` variant ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


#### Output JSON Schema type QualityOptions

` object `

The GPU path tracer's options of a quality budget.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` denoise ` | ` boolean \| null ` | Yes | Whether the profile asks for denoising; \`null\` when it doesn't say. |  |
| ` max_depth ` | ` integer ` | Yes | The most bounces a path takes: 1 to 16. | minimum: ` 0 `; format: ` "uint32" ` |
| ` samples ` | ` integer ` | Yes | Samples per pixel: 1 to 4096. | minimum: ` 0 `; format: ` "uint32" ` |
| ` seed ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type QualityPlan

` object `

What \`render.quality.prepare\` returns: the fixed budget, to give to the render commands.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_changed ` | ` boolean ` | Yes | Always false. |  |
| ` gpu_options ` | [` QualityOptions `](#output-json-schema-type-qualityoptions) | Yes | The GPU path tracer's options the budget sets. |  |
| ` id ` | ` string ` | Yes | The quality profile. |  |
| ` name ` | ` string \| null ` | Yes | Its name. |  |
| ` omitted ` | ` array ` of (` string `) | Yes | What the profile asks for that a fixed budget leaves out. |  |
| ` preserves ` | ` array ` of (` string `) | Yes | What the budget keeps as the setup has it. |  |
| ` revision ` | ` integer ` | Yes | The design's revision when the budget was prepared. | minimum: ` 0 `; format: ` "uint64" ` |
| ` settings ` | [` QualitySize `](#output-json-schema-type-qualitysize) | Yes | The render setup fields the budget sets. |  |
| ` source ` | ` object ` | Yes | The quality profile as its catalog holds it, unchanged. |  |
| ` source_unchanged ` | ` boolean ` | Yes | Always true: the profile itself isn't changed. |  |
| ` status ` | ` string ` | Yes | Always \`fixed\_budget\_projection\_not\_full\_quality\_profile\`. |  |
| ` variant ` | ` string ` | Yes | Always \`fixed\_samples\_png\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type QualitySize

` object `

The image size of a quality budget (pixels).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` height ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` width ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CpuProgressive": {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "samples_per_pixel": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "seed": {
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
    "CpuQualityContext": {
      "properties": {
        "adaptive": {
          "anyOf": [
            {
              "type": "null"
            },
            {
              "additionalProperties": false,
              "properties": {
                "absolute_error": {
                  "type": "number"
                },
                "coverage_error": {
                  "type": "number"
                },
                "min_samples": {
                  "maximum": 4294967295,
                  "minimum": 0,
                  "type": "integer"
                },
                "pilot_samples": {
                  "maximum": 4294967295,
                  "minimum": 0,
                  "type": "integer"
                },
                "relative_error": {
                  "type": "number"
                }
              },
              "type": "object"
            }
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "minimum_budget": {
          "enum": [
            "compact",
            "studio",
            "workstation"
          ],
          "type": "string"
        }
      },
      "required": [
        "minimum_budget",
        "adaptive"
      ],
      "type": "object"
    },
    "CpuQualityOptions": {
      "properties": {
        "budget": {
          "enum": [
            "compact",
            "studio",
            "workstation"
          ],
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "progressive": {
          "$ref": "#/$defs/CpuProgressive"
        }
      },
      "required": [
        "progressive",
        "budget"
      ],
      "type": "object"
    },
    "CpuQualityPlan": {
      "properties": {
        "changed_fields": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "cpu_context": {
          "$ref": "#/$defs/CpuQualityContext"
        },
        "cpu_options": {
          "$ref": "#/$defs/CpuQualityOptions"
        },
        "document_changed": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "name": {
          "type": [
            "string",
            "null"
          ]
        },
        "omitted": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "param_warnings": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "preserves": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "requires_progressive": {
          "type": "boolean"
        },
        "revision": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "settings": {
          "$ref": "#/$defs/QualitySize"
        },
        "source": {
          "additionalProperties": true,
          "type": "object"
        },
        "source_unchanged": {
          "type": "boolean"
        },
        "status": {
          "type": "string"
        },
        "variant": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "variant",
        "status",
        "revision",
        "document_changed",
        "source_unchanged",
        "settings",
        "cpu_options",
        "cpu_context",
        "requires_progressive",
        "changed_fields",
        "preserves",
        "omitted",
        "source"
      ],
      "type": "object"
    },
    "QualityOptions": {
      "description": "The GPU path tracer's options of a quality budget.",
      "properties": {
        "denoise": {
          "description": "Whether the profile asks for denoising; `null` when it doesn't say.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_depth": {
          "description": "The most bounces a path takes: 1 to 16.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "samples": {
          "description": "Samples per pixel: 1 to 4096.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "seed": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "samples",
        "max_depth",
        "seed",
        "denoise"
      ],
      "type": "object"
    },
    "QualityPlan": {
      "description": "What `render.quality.prepare` returns: the fixed budget, to give to the render commands.",
      "properties": {
        "document_changed": {
          "description": "Always false.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gpu_options": {
          "$ref": "#/$defs/QualityOptions",
          "description": "The GPU path tracer's options the budget sets."
        },
        "id": {
          "description": "The quality profile.",
          "type": "string"
        },
        "name": {
          "description": "Its name.",
          "type": [
            "string",
            "null"
          ]
        },
        "omitted": {
          "description": "What the profile asks for that a fixed budget leaves out.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "preserves": {
          "description": "What the budget keeps as the setup has it.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "revision": {
          "description": "The design's revision when the budget was prepared.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "settings": {
          "$ref": "#/$defs/QualitySize",
          "description": "The render setup fields the budget sets."
        },
        "source": {
          "additionalProperties": true,
          "description": "The quality profile as its catalog holds it, unchanged.",
          "type": "object"
        },
        "source_unchanged": {
          "description": "Always true: the profile itself isn't changed.",
          "type": "boolean"
        },
        "status": {
          "description": "Always `fixed_budget_projection_not_full_quality_profile`.",
          "type": "string"
        },
        "variant": {
          "description": "Always `fixed_samples_png`.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "variant",
        "status",
        "revision",
        "document_changed",
        "source_unchanged",
        "settings",
        "gpu_options",
        "preserves",
        "omitted",
        "source"
      ],
      "type": "object"
    },
    "QualitySize": {
      "description": "The image size of a quality budget (pixels).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "height": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "width": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "width",
        "height"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/QualityPlan"
    },
    {
      "$ref": "#/$defs/CpuQualityPlan"
    }
  ],
  "description": "Both quality command projections; each serialized branch retains its existing fields.",
  "title": "QualityResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: Q-*; variant:fixed_samples_png for the existing GPU projection, or cpu_progressive_png for Q-001/002/003 CPU cost budgets; acknowledge_omissions:true. Optional cpu:{minimum_budget:compact|studio|workstation,adaptive?:captured AdaptiveSampling} selects the smallest existing profile admitting pilots plus production without lowering minimum_budget. CPU budgets use authored sizes, 16/32/64 production samples and seed21026; preserve transport depth, denoise, optics and effects. Read-only numerical projections, not convergence/time guarantees or complete quality acceptance. Never switches executor, adopts fixed CPU sampling or mutates a shot.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "render.quality.prepare",
  "label": "Review Fixed Sampling Budget",
  "panel": "",
  "params": "id: Q-*; variant:fixed_samples_png for the existing GPU projection, or cpu_progressive_png for Q-001/002/003 CPU cost budgets; acknowledge_omissions:true. Optional cpu:{minimum_budget:compact|studio|workstation,adaptive?:captured AdaptiveSampling} selects the smallest existing profile admitting pilots plus production without lowering minimum_budget. CPU budgets use authored sizes, 16/32/64 production samples and seed21026; preserve transport depth, denoise, optics and effects. Read-only numerical projections, not convergence/time guarantees or complete quality acceptance. Never switches executor, adopts fixed CPU sampling or mutates a shot.",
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
| [0.61.0](../../0.61.0/commands/render.quality.prepare.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.quality.prepare.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.quality.prepare.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.quality.prepare.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.quality.prepare.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.quality.prepare.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.quality.prepare.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.quality.prepare.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.quality.prepare.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.quality.prepare.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.quality.prepare.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
