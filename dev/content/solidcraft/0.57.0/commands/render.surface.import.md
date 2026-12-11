{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.surface.import",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.surface.import.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.surface.import.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.surface.import.json)

Import Surface Maps

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body_index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` body_name ` | ` string ` | Yes |  |  |
| ` frame ` | [` SurfaceFrame `](#input-json-schema-type-surfaceframe) | Yes |  |  |
| ` maps ` | [` TextureFiles `](#input-json-schema-type-texturefiles) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` provenance ` | [` Provenance `](#input-json-schema-type-provenance) | Yes |  |  |
| ` flip_v ` | ` boolean ` | No |  | default: ` false ` |
| ` normal_strength ` | ` number ` | No |  | default: ` 1.0 `; format: ` "double" ` |
| ` replace ` | ` boolean ` | No |  | default: ` false ` |
| ` set ` | ` not specified ` | No |  | default: ` {} ` |


### Referenced types

#### Input JSON Schema type Provenance

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` author ` | ` string ` | Yes |  |  |
| ` license ` | ` string ` | Yes | User-declared license or ownership; does not certify permission. |  |
| ` source ` | ` string ` | Yes | Inert source locator; importing never fetches this address. |  |


#### Input JSON Schema type SurfaceFrame

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` u ` | ` array ` of (` number `) | Yes | One physical repeat in world millimetres. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` v ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |


#### Input JSON Schema type TextureFile

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | Scoped local image path, read once and never saved in the design. |  |
| ` expected_sha256 ` | ` string \| null ` | No | Optional lowercase SHA-256 from an earlier selection or inspection. |  |


#### Input JSON Schema type TextureFiles

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` base_color_srgb ` | [` TextureFile `](#input-json-schema-type-texturefile) \| ` null ` | No | Encoded sRGB color; normalized before interpolation. |  |
| ` metallic_linear ` | [` TextureFile `](#input-json-schema-type-texturefile) \| ` null ` | No |  |  |
| ` normal_opengl ` | [` TextureFile `](#input-json-schema-type-texturefile) \| ` null ` | No | OpenGL tangent normal; linear data, never a color image. |  |
| ` roughness_linear ` | [` TextureFile `](#input-json-schema-type-texturefile) \| ` null ` | No |  |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Provenance": {
      "additionalProperties": false,
      "properties": {
        "author": {
          "type": "string"
        },
        "license": {
          "description": "User-declared license or ownership; does not certify permission.",
          "type": "string"
        },
        "source": {
          "description": "Inert source locator; importing never fetches this address.",
          "type": "string"
        }
      },
      "required": [
        "author",
        "source",
        "license"
      ],
      "type": "object"
    },
    "SurfaceFrame": {
      "additionalProperties": false,
      "properties": {
        "origin": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "u": {
          "description": "One physical repeat in world millimetres.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "v": {
          "items": {
            "format": "double",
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
    "TextureFile": {
      "additionalProperties": false,
      "properties": {
        "expected_sha256": {
          "description": "Optional lowercase SHA-256 from an earlier selection or inspection.",
          "type": [
            "string",
            "null"
          ]
        },
        "path": {
          "description": "Scoped local image path, read once and never saved in the design.",
          "type": "string"
        }
      },
      "required": [
        "path"
      ],
      "type": "object"
    },
    "TextureFiles": {
      "additionalProperties": false,
      "properties": {
        "base_color_srgb": {
          "anyOf": [
            {
              "$ref": "#/$defs/TextureFile"
            },
            {
              "type": "null"
            }
          ],
          "description": "Encoded sRGB color; normalized before interpolation."
        },
        "metallic_linear": {
          "anyOf": [
            {
              "$ref": "#/$defs/TextureFile"
            },
            {
              "type": "null"
            }
          ]
        },
        "normal_opengl": {
          "anyOf": [
            {
              "$ref": "#/$defs/TextureFile"
            },
            {
              "type": "null"
            }
          ],
          "description": "OpenGL tangent normal; linear data, never a color image."
        },
        "roughness_linear": {
          "anyOf": [
            {
              "$ref": "#/$defs/TextureFile"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "body_index": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "body_name": {
      "type": "string"
    },
    "flip_v": {
      "default": false,
      "type": "boolean"
    },
    "frame": {
      "$ref": "#/$defs/SurfaceFrame"
    },
    "maps": {
      "$ref": "#/$defs/TextureFiles"
    },
    "name": {
      "type": "string"
    },
    "normal_strength": {
      "default": 1.0,
      "format": "double",
      "type": "number"
    },
    "provenance": {
      "$ref": "#/$defs/Provenance"
    },
    "replace": {
      "default": false,
      "type": "boolean"
    },
    "set": {
      "default": {}
    }
  },
  "required": [
    "name",
    "body_index",
    "body_name",
    "frame",
    "maps",
    "provenance"
  ],
  "title": "ImportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mapping_space ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` resources ` | ` array ` of (` string `) | Yes |  |  |
| ` self_contained ` | ` boolean ` | Yes |  |  |
| ` setup ` | ` any ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` resources `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "mapping_space": {
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "resources": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "self_contained": {
      "type": "boolean"
    },
    "setup": true
  },
  "required": [
    "name",
    "setup",
    "resources",
    "self_contained",
    "mapping_space"
  ],
  "title": "ImportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name; set?: typed CPU raytrace or GPU path setup patch; body_index and body_name from render.scene; frame: world-mm origin/u/v physical repeat vectors; maps: explicit base_color_srgb/normal_opengl/roughness_linear/metallic_linear {path,expected_sha256?}; provenance:{author,source,license}; normal_strength?:1; flip_v?:false; replace?:false. Captures exact PNG/JPEG bytes and saves definition-local binding in one undo. CPU maps require noninterlaced 8-bit PNG. Saved designs reopen without the source files.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "render.surface.import",
  "label": "Import Surface Maps",
  "panel": "",
  "params": "name; set?: typed CPU raytrace or GPU path setup patch; body_index and body_name from render.scene; frame: world-mm origin/u/v physical repeat vectors; maps: explicit base_color_srgb/normal_opengl/roughness_linear/metallic_linear {path,expected_sha256?}; provenance:{author,source,license}; normal_strength?:1; flip_v?:false; replace?:false. Captures exact PNG/JPEG bytes and saves definition-local binding in one undo. CPU maps require noninterlaced 8-bit PNG. Saved designs reopen without the source files.",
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
| [0.61.0](../../0.61.0/commands/render.surface.import.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.surface.import.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.surface.import.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.surface.import.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.surface.import.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.surface.import.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.surface.import.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.surface.import.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.surface.import.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.surface.import.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.surface.import.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
