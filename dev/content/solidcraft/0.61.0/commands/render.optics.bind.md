{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.optics.bind",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.optics.bind.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.optics.bind.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.optics.bind.json)

## Input JSON Schema

Bind a body of a render setup to optical numbers (glass, tinted media, subsurface scattering), for the CPU or GPU renderer, in one undo step. The design's geometry and engineering materials don't change. The setup may render on the CPU or GPU.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body_index ` | ` integer ` | Yes | The body's place in the render scene, from 0, as \`render.library.targets\` gives it. | minimum: ` 0 `; format: ` "uint" ` |
| ` body_name ` | ` string ` | Yes | The body's name at that place; a body that moved in the list is refused. |  |
| ` expected_revision ` | ` integer ` | Yes | The design's revision when the caller last read it, as \`document.inspect\` gives it. If the design changed since, the call is refused: read it again and retry. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The render setup, saved or new. |  |
| ` optics ` | ` object ` | Yes | The body's optical numbers, for the CPU or GPU renderer. Each field has a default: \`\{\}\` is clear glass with a refractive index of 1.5. These are render-only numbers, not an engineering material. |  |
| ` replace ` | ` boolean ` | No | Replace optics the body already has. Without it, such a body is refused. | default: ` false ` |
| ` set ` | ` object ` | No | Changes to the setup made with the binding, as \`render.settings.set\` takes them: at most 13 of the setup's fields. Default: none. | default: ` {} ` |


### Structure: ` optics `

- ` absorption_per_mm ` — ` array ` of (` number `): How much light the inside absorbs per mm, as linear red, green and blue: each 0 or more. Default: none. minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: minimum: ` 0 `
- ` boundary ` — ` string `: How the body's surface bounds the medium: \`thin\_sheet\` (a sheet of \`thickness\_mm\`), \`closed\_box\` or \`closed\_mesh\` (the thickness comes from the geometry). Default: closed\_mesh. enum: ` ["thin_sheet", "closed_box", "closed_mesh"] `
- ` ior ` — ` number `: Refractive index. Default: 1.5.
- ` model ` — ` object \| null `: Advanced Glass interface. Default: null (no model). A model requires the interface IOR to stay in \[1, 3\], including the full 380 to 780 nm range when dispersion is enabled. default: ` null `
    - ` dispersion ` — ` object \| null `: Three-band chromatic dispersion. Default: null (no dispersion). default: ` null `
        - ` abbe_number ` — ` number ` (required in this object): Abbe number, from 5 to 200. minimum: ` 5 `; maximum: ` 200 `
    - ` roughness ` — ` number `: Isotropic roughness, from 0 (smooth) to 1. Very small positive values can exceed transport precision. Default: 0. default: ` 0 `; minimum: ` 0 `; maximum: ` 1 `
    - ` thin_film ` — ` object \| null `: One lossless film. Default: null (no film). default: ` null `
        - ` ior ` — ` number ` (required in this object): Film refractive index, from 1 to 3. minimum: ` 1 `; maximum: ` 3 `
        - ` thickness_nm ` — ` number ` (required in this object): Film thickness in nm, from 0 to 100000. Zero has no film effect. minimum: ` 0 `; maximum: ` 100000 `
- ` shadow_transmission ` — ` boolean `: Let light through for shadows too. Default: false.
- ` subsurface ` — ` object ` \| ` null `: Light scattering inside the body, as in wax or skin; \`null\` for none. Default: none.
    - ` anyOf 1 ` — ` object `
        - ` anisotropy ` — ` number `: Which way it scatters: -0.95 (back) to 0.95 (forward). Default: 0, every way alike. minimum: ` -0.95 `; maximum: ` 0.95 `
        - ` scattering_per_mm ` — ` number ` (required in this object): How often light scatters per mm: 0 to 100. minimum: ` 0 `; maximum: ` 100 `
    - ` anyOf 2 ` — ` null `
- ` thickness_mm ` — ` number `: A thin sheet's thickness (mm); 0 for a closed boundary. Default: 0. minimum: ` 0 `

### Structure: ` set `

- ` backend ` — ` not specified `
- ` background ` — ` not specified `
- ` camera ` — ` not specified `
- ` environment_intensity ` — ` not specified `
- ` environment_rotation ` — ` not specified `
- ` exposure_ev ` — ` not specified `
- ` format ` — ` not specified `
- ` height ` — ` not specified `
- ` job ` — ` not specified `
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
  "description": "Bind a body of a render setup to optical numbers (glass, tinted media, subsurface\nscattering), for the CPU or GPU renderer, in one undo step. The design's geometry and engineering\nmaterials don't change. The setup may render on the CPU or GPU.",
  "properties": {
    "body_index": {
      "description": "The body's place in the render scene, from 0, as `render.library.targets` gives it.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "body_name": {
      "description": "The body's name at that place; a body that moved in the list is refused.",
      "type": "string"
    },
    "expected_revision": {
      "description": "The design's revision when the caller last read it, as `document.inspect` gives it. If\nthe design changed since, the call is refused: read it again and retry.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "The render setup, saved or new.",
      "type": "string"
    },
    "optics": {
      "additionalProperties": false,
      "description": "The body's optical numbers, for the CPU or GPU renderer. Each field has a default: `{}` is clear glass with a refractive index of 1.5. These are render-only numbers, not an engineering material.",
      "properties": {
        "absorption_per_mm": {
          "description": "How much light the inside absorbs per mm, as linear red, green and blue: each 0 or more. Default: none.",
          "items": {
            "minimum": 0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "boundary": {
          "description": "How the body's surface bounds the medium: `thin_sheet` (a sheet of `thickness_mm`), `closed_box` or `closed_mesh` (the thickness comes from the geometry). Default: closed_mesh.",
          "enum": [
            "thin_sheet",
            "closed_box",
            "closed_mesh"
          ],
          "type": "string"
        },
        "ior": {
          "description": "Refractive index. Default: 1.5.",
          "type": "number"
        },
        "model": {
          "additionalProperties": false,
          "default": null,
          "description": "Advanced Glass interface. Default: null (no model). A model requires the interface IOR to stay in [1, 3], including the full 380 to 780 nm range when dispersion is enabled.",
          "properties": {
            "dispersion": {
              "additionalProperties": false,
              "default": null,
              "description": "Three-band chromatic dispersion. Default: null (no dispersion).",
              "properties": {
                "abbe_number": {
                  "description": "Abbe number, from 5 to 200.",
                  "maximum": 200,
                  "minimum": 5,
                  "type": "number"
                }
              },
              "required": [
                "abbe_number"
              ],
              "type": [
                "object",
                "null"
              ]
            },
            "roughness": {
              "default": 0,
              "description": "Isotropic roughness, from 0 (smooth) to 1. Very small positive values can exceed transport precision. Default: 0.",
              "maximum": 1,
              "minimum": 0,
              "type": "number"
            },
            "thin_film": {
              "additionalProperties": false,
              "default": null,
              "description": "One lossless film. Default: null (no film).",
              "properties": {
                "ior": {
                  "description": "Film refractive index, from 1 to 3.",
                  "maximum": 3,
                  "minimum": 1,
                  "type": "number"
                },
                "thickness_nm": {
                  "description": "Film thickness in nm, from 0 to 100000. Zero has no film effect.",
                  "maximum": 100000,
                  "minimum": 0,
                  "type": "number"
                }
              },
              "required": [
                "ior",
                "thickness_nm"
              ],
              "type": [
                "object",
                "null"
              ]
            }
          },
          "type": [
            "object",
            "null"
          ]
        },
        "shadow_transmission": {
          "description": "Let light through for shadows too. Default: false.",
          "type": "boolean"
        },
        "subsurface": {
          "anyOf": [
            {
              "additionalProperties": false,
              "properties": {
                "anisotropy": {
                  "description": "Which way it scatters: -0.95 (back) to 0.95 (forward). Default: 0, every way alike.",
                  "maximum": 0.95,
                  "minimum": -0.95,
                  "type": "number"
                },
                "scattering_per_mm": {
                  "description": "How often light scatters per mm: 0 to 100.",
                  "maximum": 100,
                  "minimum": 0,
                  "type": "number"
                }
              },
              "required": [
                "scattering_per_mm"
              ],
              "type": "object"
            },
            {
              "type": "null"
            }
          ],
          "description": "Light scattering inside the body, as in wax or skin; `null` for none. Default: none."
        },
        "thickness_mm": {
          "description": "A thin sheet's thickness (mm); 0 for a closed boundary. Default: 0.",
          "minimum": 0,
          "type": "number"
        }
      },
      "type": "object"
    },
    "replace": {
      "default": false,
      "description": "Replace optics the body already has. Without it, such a body is refused.",
      "type": "boolean"
    },
    "set": {
      "additionalProperties": false,
      "default": {},
      "description": "Changes to the setup made with the binding, as `render.settings.set` takes them: at most 13 of the setup's fields. Default: none.",
      "maxProperties": 13,
      "properties": {
        "backend": {},
        "background": {},
        "camera": {},
        "environment_intensity": {},
        "environment_rotation": {},
        "exposure_ev": {},
        "format": {},
        "height": {},
        "job": {},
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
    "body_index",
    "body_name",
    "optics",
    "expected_revision"
  ],
  "title": "OpticsBindParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.optics.bind\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` certification ` | ` string ` | Yes | What the image producer checks before it draws the body: closed topology and nested containment. |  |
| ` geometry_and_engineering_unchanged ` | ` boolean ` | Yes | Always true: the design's geometry and engineering data don't change. |  |
| ` name ` | ` string ` | Yes | The render setup. |  |
| ` setup ` | ` not specified ` | Yes | The setup as saved, as the render settings commands give it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.optics.bind` returns.",
  "properties": {
    "certification": {
      "description": "What the image producer checks before it draws the body: closed topology and nested\ncontainment.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "geometry_and_engineering_unchanged": {
      "description": "Always true: the design's geometry and engineering data don't change.",
      "type": "boolean"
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
    "setup": {
      "description": "The setup as saved, as the render settings commands give it."
    }
  },
  "required": [
    "name",
    "setup",
    "geometry_and_engineering_unchanged",
    "certification"
  ],
  "title": "OpticsBindingSaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name: CPU or GPU setup; set?: complete numerical setup patch; body_index and body_name: exact captured target; expected_revision; optics:{ior,absorption_per_mm:[r,g,b],boundary:closed_mesh|closed_box|thin_sheet,thickness_mm,shadow_transmission,subsurface?:{scattering_per_mm,anisotropy},model?:{roughness:0..1,dispersion?:{abbe_number:5..200},thin_film?:{ior:1..3,thickness_nm:0..100000}}}; replace?:false. The optional model adds isotropic rough transmission, three-band dispersion and one lossless coherent film. CPU models require explicit Path; rough sheets require straight transmitted shadows off. See docs/render-glass-material-models.md. Stores stable definition/feature/occurrence identity in one undo without modifying engineering geometry/materials. CPU Path consumes at most 128 certified optical targets; the legacy non-Path producer retains eight. Without options.path, sheets and axis-aligned boxes retain the existing transport. Explicit progressive options.path enables exact closed-mesh certification, bounded nested convex-parent media, Beer/Snell/Fresnel and thin transmitted shadows; touching or unproven boundaries and closed transmitted-shadow connections refuse explicitly. Existing subsurface parameters may be consumed on certified closed Path media with denoising explicitly off; scalar free-flight/HG walks and separate Beer absorption are supported without refracting-boundary next-event approximation. A zero scattering rate preserves transport. GPU nested media require separate job.options.nested_media and producer certification. Unresolved or incompatible targets refuse atomically.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "render.optics.bind",
  "label": "Save Optical Binding",
  "panel": "",
  "params": "name: CPU or GPU setup; set?: complete numerical setup patch; body_index and body_name: exact captured target; expected_revision; optics:{ior,absorption_per_mm:[r,g,b],boundary:closed_mesh|closed_box|thin_sheet,thickness_mm,shadow_transmission,subsurface?:{scattering_per_mm,anisotropy},model?:{roughness:0..1,dispersion?:{abbe_number:5..200},thin_film?:{ior:1..3,thickness_nm:0..100000}}}; replace?:false. The optional model adds isotropic rough transmission, three-band dispersion and one lossless coherent film. CPU models require explicit Path; rough sheets require straight transmitted shadows off. See docs/render-glass-material-models.md. Stores stable definition/feature/occurrence identity in one undo without modifying engineering geometry/materials. CPU Path consumes at most 128 certified optical targets; the legacy non-Path producer retains eight. Without options.path, sheets and axis-aligned boxes retain the existing transport. Explicit progressive options.path enables exact closed-mesh certification, bounded nested convex-parent media, Beer/Snell/Fresnel and thin transmitted shadows; touching or unproven boundaries and closed transmitted-shadow connections refuse explicitly. Existing subsurface parameters may be consumed on certified closed Path media with denoising explicitly off; scalar free-flight/HG walks and separate Beer absorption are supported without refracting-boundary next-event approximation. A zero scattering rate preserves transport. GPU nested media require separate job.options.nested_media and producer certification. Unresolved or incompatible targets refuse atomically.",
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
| [0.57.0](../../0.57.0/commands/render.optics.bind.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.optics.bind.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.optics.bind.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.optics.bind.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.optics.bind.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.optics.bind.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.optics.bind.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.optics.bind.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.optics.bind.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.optics.bind.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.optics.bind.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
