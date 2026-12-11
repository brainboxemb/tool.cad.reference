{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.lights.duplicate",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.lights.duplicate.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.lights.duplicate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.lights.duplicate.json)

Duplicate Render Light

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` expected_revision ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` id ` | ` string \| null ` | No |  |  |
| ` set ` | [` LightPatch `](#input-json-schema-type-lightpatch) \| ` null ` | No |  |  |
| ` settings ` | ` object \| null ` | No | Complete unsaved setup, used as the edit's starting point without losing other controls. |  |


### Structure: ` set `

- ` anyOf 1 ` — [` LightPatch `](#input-json-schema-type-lightpatch)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type LightPatch

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` aim_at ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` azimuth_deg ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` colour ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` direction ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` distance_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` edge_u_mm ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edge_v_mm ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` elevation_deg ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` emitted_axis ` | ` array \| null ` | No | Spot-only world emission direction FROM the light. Conflicts with aim\_at. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` height_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` inner_half_angle_radians ` | ` number \| null ` | No | Spot half cones in radians; require 0 \<= inner \< outer \<= pi/2. | format: ` "double" ` |
| ` intensity_ev ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` kind ` | ` string \| null ` | No |  |  |
| ` minimum_distance_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` outer_half_angle_radians ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` position_mm ` | ` array \| null ` | No | World-space fields, lowered to the existing renderer parameters. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radiance ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` reference_distance_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` size_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` softness ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` temperature_k ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` width_mm ` | ` number \| null ` | No | Full side lengths, preserving each existing edge's orientation. | format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "LightPatch": {
      "additionalProperties": false,
      "properties": {
        "aim_at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "azimuth_deg": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "colour": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "direction": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "distance_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edge_u_mm": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "edge_v_mm": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "elevation_deg": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "emitted_axis": {
          "description": "Spot-only world emission direction FROM the light. Conflicts with aim_at.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "height_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "inner_half_angle_radians": {
          "description": "Spot half cones in radians; require 0 <= inner < outer <= pi/2.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "intensity_ev": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "kind": {
          "type": [
            "string",
            "null"
          ]
        },
        "minimum_distance_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "outer_half_angle_radians": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "position_mm": {
          "description": "World-space fields, lowered to the existing renderer parameters.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "radiance": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "reference_distance_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "size_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "softness": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "temperature_k": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "width_mm": {
          "description": "Full side lengths, preserving each existing edge's orientation.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "expected_revision": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "id": {
      "type": [
        "string",
        "null"
      ]
    },
    "name": {
      "type": "string"
    },
    "set": {
      "anyOf": [
        {
          "$ref": "#/$defs/LightPatch"
        },
        {
          "type": "null"
        }
      ]
    },
    "settings": {
      "additionalProperties": true,
      "description": "Complete unsaved setup, used as the edit's starting point without losing other controls.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "name"
  ],
  "title": "EditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string \| null ` | Yes |  |  |
| ` id_remap ` | ` array ` of ([` LightIdRemap `](#output-json-schema-type-lightidremap)) | Yes |  | maxItems: ` 20 ` |
| ` name ` | ` string ` | Yes |  |  |
| ` setup ` | ` any ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` id_remap `

- ` Array item ` — [` LightIdRemap `](#output-json-schema-type-lightidremap)

### Referenced types

#### Output JSON Schema type Light

` object ` \| ` object ` \| ` object ` \| ` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` colour ` | ` array ` of (` number `) | Yes | Linear RGB, independent of display exposure and tone mapping. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` id ` | ` string ` | Yes | Family and zero-based source slot: directional:N, point:N, spot:N or area:N. Point and spot share their punctual-list index. Stable across numerical edits, not across family changes, list reordering, removal or rig replacement. |  |
| ` implicit ` | ` boolean ` | Yes | Renderer-provided default/preset light, rather than an explicit saved source. |  |
| ` intensity ` | ` number ` | Yes | Relative linear intensity. For GPU radiance this is its largest RGB channel; colour \* intensity reconstructs radiance. This is not a watts or Kelvin value. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | English fallback for an unnamed light; clients translate name\_key with number. |  |
| ` name_key ` | ` string ` | Yes |  |  |
| ` number ` | ` integer ` | Yes | One-based position in this list, for the Light \{number\} fallback. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LightIdRemap

` object `

A surviving source's address before and after this exact structural edit. \`before\` verifies the mapping belongs to the caller's draft, not a different settings override. New or duplicated sources never inherit an old identity.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` after_id ` | ` string ` | Yes |  |  |
| ` before ` | [` Light `](#output-json-schema-type-light) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Light": {
      "oneOf": [
        {
          "properties": {
            "angular_radius_rad": {
              "description": "Present for a finite-disk Sun, in radians. CPU requires explicit Path transport.",
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "direction": {
              "description": "World direction towards the source, as stored; need not be unit length.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "directional",
              "type": "string"
            }
          },
          "required": [
            "kind",
            "direction"
          ],
          "type": "object"
        },
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "point",
              "type": "string"
            },
            "minimum_distance_mm": {
              "format": "double",
              "type": "number"
            },
            "position_mm": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "reference_distance_mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "position_mm",
            "reference_distance_mm",
            "minimum_distance_mm"
          ],
          "type": "object"
        },
        {
          "properties": {
            "emitted_axis": {
              "description": "World emission direction FROM the source.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "inner_half_angle_radians": {
              "format": "double",
              "type": "number"
            },
            "kind": {
              "const": "spot",
              "type": "string"
            },
            "minimum_distance_mm": {
              "format": "double",
              "type": "number"
            },
            "outer_half_angle_radians": {
              "format": "double",
              "type": "number"
            },
            "position_mm": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "reference_distance_mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "position_mm",
            "reference_distance_mm",
            "minimum_distance_mm",
            "emitted_axis",
            "inner_half_angle_radians",
            "outer_half_angle_radians"
          ],
          "type": "object"
        },
        {
          "properties": {
            "edge_u_mm": {
              "description": "Full world-space side vectors; U cross V is the emitting side.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "edge_v_mm": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "area",
              "type": "string"
            },
            "position_mm": {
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
            "kind",
            "position_mm",
            "edge_u_mm",
            "edge_v_mm"
          ],
          "type": "object"
        }
      ],
      "properties": {
        "colour": {
          "description": "Linear RGB, independent of display exposure and tone mapping.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Family and zero-based source slot: directional:N, point:N, spot:N or area:N.\nPoint and spot share their punctual-list index. Stable across numerical edits,\nnot across family changes, list reordering, removal or rig replacement.",
          "type": "string"
        },
        "implicit": {
          "description": "Renderer-provided default/preset light, rather than an explicit saved source.",
          "type": "boolean"
        },
        "intensity": {
          "description": "Relative linear intensity. For GPU radiance this is its largest RGB channel;\ncolour * intensity reconstructs radiance. This is not a watts or Kelvin value.",
          "format": "double",
          "type": "number"
        },
        "name": {
          "description": "English fallback for an unnamed light; clients translate name_key with number.",
          "type": "string"
        },
        "name_key": {
          "type": "string"
        },
        "number": {
          "description": "One-based position in this list, for the Light {number} fallback.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "id",
        "name",
        "name_key",
        "number",
        "implicit",
        "intensity",
        "colour"
      ],
      "type": "object"
    },
    "LightIdRemap": {
      "additionalProperties": false,
      "description": "A surviving source's address before and after this exact structural edit.\n`before` verifies the mapping belongs to the caller's draft, not a different\nsettings override. New or duplicated sources never inherit an old identity.",
      "properties": {
        "after_id": {
          "type": "string"
        },
        "before": {
          "$ref": "#/$defs/Light"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "before",
        "after_id"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "type": [
        "string",
        "null"
      ]
    },
    "id_remap": {
      "items": {
        "$ref": "#/$defs/LightIdRemap"
      },
      "maxItems": 20,
      "type": "array"
    },
    "name": {
      "type": "string"
    },
    "setup": true
  },
  "required": [
    "id",
    "id_remap",
    "name",
    "setup"
  ],
  "title": "EditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name; id except add; settings?: full unsaved RenderSetup; expected_revision?:u64; set for set/add: kind directional/point/spot/area, intensity_ev, temperature_k, softness, azimuth_deg, elevation_deg, distance_mm, size_mm, aim_at, width_mm, height_mm, position_mm, direction, edge_u_mm, edge_v_mm, radiance, colour, reference_distance_mm, minimum_distance_mm. Validated finite light edit in one undo. Existing family caps and backend support apply; refusal is atomic. Names remain defaults.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_scene",
  "id": "render.lights.duplicate",
  "label": "Duplicate Render Light",
  "panel": "",
  "params": "name; id except add; settings?: full unsaved RenderSetup; expected_revision?:u64; set for set/add: kind directional/point/spot/area, intensity_ev, temperature_k, softness, azimuth_deg, elevation_deg, distance_mm, size_mm, aim_at, width_mm, height_mm, position_mm, direction, edge_u_mm, edge_v_mm, radiance, colour, reference_distance_mm, minimum_distance_mm. Validated finite light edit in one undo. Existing family caps and backend support apply; refusal is atomic. Names remain defaults.",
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
| [0.61.0](../../0.61.0/commands/render.lights.duplicate.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.lights.duplicate.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.lights.duplicate.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.lights.duplicate.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.lights.duplicate.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.lights.duplicate.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.lights.duplicate.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.lights.duplicate.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.lights.duplicate.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.lights.duplicate.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.lights.duplicate.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
