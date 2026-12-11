{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.lights.list",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.lights.list.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.lights.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.lights.list.json)

List Render Lights

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` settings ` | ` object \| null ` | No | Complete RenderSetup snapshot, including an optional typed job. Never saved or applied. |  |
| ` setup ` | ` string \| null ` | No | Saved setup name. Mutually exclusive with settings. Neither selects the default setup. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "settings": {
      "additionalProperties": true,
      "description": "Complete RenderSetup snapshot, including an optional typed job. Never saved or applied.",
      "type": [
        "object",
        "null"
      ]
    },
    "setup": {
      "description": "Saved setup name. Mutually exclusive with settings. Neither selects the default setup.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "ListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lights ` | ` array ` of ([` Light `](#output-json-schema-type-light)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` lights `

- ` Array item ` — [` Light `](#output-json-schema-type-light)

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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "lights": {
      "items": {
        "$ref": "#/$defs/Light"
      },
      "type": "array"
    }
  },
  "required": [
    "lights"
  ],
  "title": "ListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
setup?: saved setup name OR settings?: complete RenderSetup snapshot; neither uses defaults. Returns {lights:[{id,kind,name,name_key,number,implicit,intensity,colour,...spatial fields}]}. IDs are kind:zero-based-source-slot, stable across numerical edits but not family changes/reordering/removal/rig replacement; point and spot share punctual slots. Includes implicit default/preset lights. GPU RGB radiance is factored as colour * intensity; area edges are full world-mm vectors. Read-only, no host, camera change, save, render, model evaluation or undo. See docs/render-settings.md.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "render.lights.list",
  "label": "List Render Lights",
  "panel": "",
  "params": "setup?: saved setup name OR settings?: complete RenderSetup snapshot; neither uses defaults. Returns {lights:[{id,kind,name,name_key,number,implicit,intensity,colour,...spatial fields}]}. IDs are kind:zero-based-source-slot, stable across numerical edits but not family changes/reordering/removal/rig replacement; point and spot share punctual slots. Includes implicit default/preset lights. GPU RGB radiance is factored as colour * intensity; area edges are full world-mm vectors. Read-only, no host, camera change, save, render, model evaluation or undo. See docs/render-settings.md.",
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
| [0.57.0](../../0.57.0/commands/render.lights.list.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.lights.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.lights.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.lights.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.lights.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.lights.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.lights.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.lights.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.lights.list.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.lights.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.lights.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
