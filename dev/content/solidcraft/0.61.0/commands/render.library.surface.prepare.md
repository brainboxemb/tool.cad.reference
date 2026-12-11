{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.library.surface.prepare",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.library.surface.prepare.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.library.surface.prepare.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.library.surface.prepare.json)

## Input JSON Schema

Prepare a library surface's original maps as a temporary planar binding on a body, for the GPU path tracer, and as the source \`render.library.surface.bind\` saves. Nothing in the design changes. Height and displacement maps and true anisotropy are not included. The body must be opaque.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body_index ` | ` integer ` | Yes | The body's place in the render scene, as \`render.library.targets\` gives it, from 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` body_name ` | ` string ` | Yes | The body's exact name, which must be the one at \`body\_index\`. |  |
| ` id ` | ` string ` | Yes | The surface, as \`render.library.list\` gives its id (\`SURF-…\`). | pattern: ` "^[A-Za-z0-9_-]{1,128}$" ` |
| ` origin ` | ` array ` of (` number `) \| ` null ` | No | The point the maps start from, in mm. Default: the centre of the body's bounds. |  |
| ` plane ` | [` Plane `](#input-json-schema-type-plane) | No | The plane the maps lie in. Default: xy. | default: ` "xy" ` |
| ` rotation_rad ` | ` number ` | No | The grain's rotation about the plane's normal, in radians, positive around the normal: finite, within ±1000000. Default: 0. | default: ` 0.0 `; minimum: ` -1000000.0 `; maximum: ` 1000000.0 `; format: ` "double" ` |
| ` scale ` | ` number ` | No | The repeat scale: 0.001 to 1000. Default: 1. | default: ` 1.0 `; minimum: ` 0.001 `; maximum: ` 1000.0 `; format: ` "double" ` |


### Structure: ` origin `

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: minimum: ` -1.7976931348623157e+308 `; maximum: ` 1.7976931348623157e+308 `
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Plane

` "xy" ` \| ` "yz" ` \| ` "zx" `

Which plane a surface's maps lie in.

- ` oneOf 1 ` — ` "xy" `: The XY plane, repeating along X and Y.
- ` oneOf 2 ` — ` "yz" `: The YZ plane.
- ` oneOf 3 ` — ` "zx" `: The ZX plane.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Plane": {
      "description": "Which plane a surface's maps lie in.",
      "oneOf": [
        {
          "const": "xy",
          "description": "The XY plane, repeating along X and Y.",
          "type": "string"
        },
        {
          "const": "yz",
          "description": "The YZ plane.",
          "type": "string"
        },
        {
          "const": "zx",
          "description": "The ZX plane.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Prepare a library surface's original maps as a temporary planar binding on a body, for the\nGPU path tracer, and as the source `render.library.surface.bind` saves. Nothing in the design\nchanges. Height and displacement maps and true anisotropy are not included. The body must be\nopaque.",
  "properties": {
    "body_index": {
      "description": "The body's place in the render scene, as `render.library.targets` gives it, from 0.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "body_name": {
      "description": "The body's exact name, which must be the one at `body_index`.",
      "type": "string"
    },
    "id": {
      "description": "The surface, as `render.library.list` gives its id (`SURF-…`).",
      "pattern": "^[A-Za-z0-9_-]{1,128}$",
      "type": "string"
    },
    "origin": {
      "anyOf": [
        {
          "items": {
            "maximum": 1.7976931348623157e+308,
            "minimum": -1.7976931348623157e+308,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "description": "The point the maps start from, in mm. Default: the centre of the body's bounds."
    },
    "plane": {
      "$ref": "#/$defs/Plane",
      "default": "xy",
      "description": "The plane the maps lie in. Default: xy."
    },
    "rotation_rad": {
      "default": 0.0,
      "description": "The grain's rotation about the plane's normal, in radians, positive around the normal:\nfinite, within ±1000000. Default: 0.",
      "format": "double",
      "maximum": 1000000.0,
      "minimum": -1000000.0,
      "type": "number"
    },
    "scale": {
      "default": 1.0,
      "description": "The repeat scale: 0.001 to 1000. Default: 1.",
      "format": "double",
      "maximum": 1000.0,
      "minimum": 0.001,
      "type": "number"
    }
  },
  "required": [
    "id",
    "body_index",
    "body_name"
  ],
  "title": "SurfacePrepareParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.surface.prepare\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` compatible_saved_methods ` | ` array ` of (` string `) | Yes | The setups the maps can be saved in: both in a build with the bundled render library, none without. |  |
| ` cpu_maps ` | ` string ` | Yes | What a saved CPU setup does with the maps. |  |
| ` dielectric_ior ` | ` string ` | Yes | Always \`captured\_body\_value\`: the body's own refractive index is used. |  |
| ` executor ` | ` string ` | Yes | Always \`gpu-path\`. |  |
| ` id ` | ` string ` | Yes | The surface's id. |  |
| ` omitted ` | ` array ` of (` string `) | Yes | What the binding leaves out. |  |
| ` persistence ` | ` string ` | Yes | Always says the binding is a request's, not saved. |  |
| ` revision ` | ` integer ` | Yes | The design's revision the body was read at. | minimum: ` 0 `; format: ` "uint64" ` |
| ` source_maps ` | ` object ` | Yes | The surface's source maps by role (\`base\_color\`, \`normal\_open\_gl\`, \`roughness\`, \`metallic\`, \`height\`): the file, size, encoding and hashes the library records. |  |
| ` texture ` | [` PreparedTexture `](#output-json-schema-type-preparedtexture) | Yes | The binding, as \`render.library.surface.bind\` and the GPU render take it. |  |
| ` variant ` | ` string ` | Yes | Always \`gpu\_planar\_maps\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` compatible_saved_methods `

- ` Array item ` — ` string `

### Structure: ` omitted `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type PreparedTexture

` object `

A planar binding of a surface's maps to a body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` base_color_mode ` | ` string ` | Yes | Always \`replace\`: the map is the base colour. |  |
| ` base_color_srgb ` | ` string ` | Yes | The base-colour map, by its built-in address. |  |
| ` body_index ` | ` integer ` | Yes | The body's place in the render scene. | minimum: ` 0 `; format: ` "uint" ` |
| ` body_name ` | ` string ` | Yes | The body's name. |  |
| ` flip_v ` | ` boolean ` | Yes | Always true: image v increases downward. |  |
| ` frame ` | ` object ` | Yes | The maps' origin and the two repeat vectors, in world mm. |  |
| ` metallic_linear ` | ` string ` | Yes | The metallic map, linear. |  |
| ` normal_opengl ` | ` string ` | Yes | The normal map, OpenGL convention. |  |
| ` normal_strength ` | ` number ` | Yes | Always 1. | format: ` "double" ` |
| ` roughness_linear ` | ` string ` | Yes | The roughness map, linear. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PreparedTexture": {
      "description": "A planar binding of a surface's maps to a body.",
      "properties": {
        "base_color_mode": {
          "description": "Always `replace`: the map is the base colour.",
          "type": "string"
        },
        "base_color_srgb": {
          "description": "The base-colour map, by its built-in address.",
          "type": "string"
        },
        "body_index": {
          "description": "The body's place in the render scene.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "body_name": {
          "description": "The body's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "flip_v": {
          "description": "Always true: image v increases downward.",
          "type": "boolean"
        },
        "frame": {
          "additionalProperties": false,
          "description": "The maps' origin and the two repeat vectors, in world mm.",
          "properties": {
            "origin": {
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
            "origin",
            "u",
            "v"
          ],
          "type": "object"
        },
        "metallic_linear": {
          "description": "The metallic map, linear.",
          "type": "string"
        },
        "normal_opengl": {
          "description": "The normal map, OpenGL convention.",
          "type": "string"
        },
        "normal_strength": {
          "description": "Always 1.",
          "format": "double",
          "type": "number"
        },
        "roughness_linear": {
          "description": "The roughness map, linear.",
          "type": "string"
        }
      },
      "required": [
        "body_index",
        "body_name",
        "frame",
        "normal_strength",
        "flip_v",
        "base_color_mode",
        "base_color_srgb",
        "normal_opengl",
        "roughness_linear",
        "metallic_linear"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.library.surface.prepare` returns.",
  "properties": {
    "compatible_saved_methods": {
      "description": "The setups the maps can be saved in: both in a build with the bundled render library, none\nwithout.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "cpu_maps": {
      "description": "What a saved CPU setup does with the maps.",
      "type": "string"
    },
    "dielectric_ior": {
      "description": "Always `captured_body_value`: the body's own refractive index is used.",
      "type": "string"
    },
    "executor": {
      "description": "Always `gpu-path`.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The surface's id.",
      "type": "string"
    },
    "omitted": {
      "description": "What the binding leaves out.",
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
    "persistence": {
      "description": "Always says the binding is a request's, not saved.",
      "type": "string"
    },
    "revision": {
      "description": "The design's revision the body was read at.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "source_maps": {
      "additionalProperties": {
        "type": "object"
      },
      "description": "The surface's source maps by role (`base_color`, `normal_open_gl`, `roughness`,\n`metallic`, `height`): the file, size, encoding and hashes the library records.",
      "type": "object"
    },
    "texture": {
      "$ref": "#/$defs/PreparedTexture",
      "description": "The binding, as `render.library.surface.bind` and the GPU render take it."
    },
    "variant": {
      "description": "Always `gpu_planar_maps`.",
      "type": "string"
    }
  },
  "required": [
    "id",
    "revision",
    "executor",
    "variant",
    "texture",
    "source_maps",
    "omitted",
    "dielectric_ior",
    "persistence",
    "compatible_saved_methods",
    "cpu_maps"
  ],
  "title": "SurfacePrepared",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: SURF-*; body_index and body_name from render.scene; origin?:[0,0,0]; plane?:xy/yz/zx; scale?:1; rotation_rad?:0 (positive around the plane normal). Returns an explicit GPU temporary planar binding and a source usable by saved CPU/GPU surface.bind, with source hashes, original millimetre scale, image-up normal orientation and absolute base-color semantics. No document change; height/displacement and true anisotropy are not included.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "render.library.surface.prepare",
  "label": "Prepare Authored Surface Maps",
  "panel": "",
  "params": "id: SURF-*; body_index and body_name from render.scene; origin?:[0,0,0]; plane?:xy/yz/zx; scale?:1; rotation_rad?:0 (positive around the plane normal). Returns an explicit GPU temporary planar binding and a source usable by saved CPU/GPU surface.bind, with source hashes, original millimetre scale, image-up normal orientation and absolute base-color semantics. No document change; height/displacement and true anisotropy are not included.",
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
| [0.57.0](../../0.57.0/commands/render.library.surface.prepare.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.library.surface.prepare.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.library.surface.prepare.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.library.surface.prepare.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.library.surface.prepare.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.library.surface.prepare.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.library.surface.prepare.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.library.surface.prepare.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.library.surface.prepare.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.library.surface.prepare.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.library.surface.prepare.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
