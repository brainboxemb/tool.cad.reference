{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.scene",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.scene.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.scene.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.scene.json)

## Input JSON Schema

No parameters: an empty object, as the handlers take it.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "No parameters: an empty object, as the handlers take it.",
  "title": "NoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.scene\` returns: the product scene, without modelling overlays or mesh data.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` SceneBody `](#output-json-schema-type-scenebody)) | Yes |  |  |
| ` bounds ` | [` Bounds `](#output-json-schema-type-bounds) \| ` null ` | Yes | The bounds of every body, or \`null\` when there is none. |  |
| ` overlays ` | ` boolean ` | Yes | Always false: modelling overlays (sketches, planes, handles) are never in the scene. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — [` SceneBody `](#output-json-schema-type-scenebody)

### Structure: ` bounds `

- ` anyOf 1 ` — [` Bounds `](#output-json-schema-type-bounds)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Bounds

` object `

An axis-aligned box, in world millimetres.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SceneBody

` object `

One body the renderer would draw.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bounds ` | [` Bounds `](#output-json-schema-type-bounds) | Yes |  |  |
| ` color ` | ` array ` of (` integer `) | Yes | Its colour, \[r, g, b\] from 0 to 255. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` face_appearances ` | ` integer ` | Yes | How many of its faces have an appearance of their own. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | Its name: \`body\_name\` in those commands. |  |
| ` opacity ` | ` number ` | Yes | How opaque it is: 1 is solid. | format: ` "double" ` |
| ` ordinal ` | ` integer ` | Yes | Its place in the capture order: \`body\_index\` in the surface and optics commands. | minimum: ` 0 `; format: ` "uint" ` |
| ` stable_target ` | ` not specified ` | Yes | The stable definition, feature, component or occurrence target the saved bindings use for it, or \`null\` when it has none. |  |
| ` triangles ` | ` integer ` | Yes | How many triangles its render mesh has. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Bounds": {
      "description": "An axis-aligned box, in world millimetres.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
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
        "min",
        "max"
      ],
      "type": "object"
    },
    "SceneBody": {
      "description": "One body the renderer would draw.",
      "properties": {
        "bounds": {
          "$ref": "#/$defs/Bounds"
        },
        "color": {
          "description": "Its colour, [r, g, b] from 0 to 255.",
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "face_appearances": {
          "description": "How many of its faces have an appearance of their own.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "Its name: `body_name` in those commands.",
          "type": "string"
        },
        "opacity": {
          "description": "How opaque it is: 1 is solid.",
          "format": "double",
          "type": "number"
        },
        "ordinal": {
          "description": "Its place in the capture order: `body_index` in the surface and optics commands.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "stable_target": {
          "description": "The stable definition, feature, component or occurrence target the saved bindings use for\nit, or `null` when it has none."
        },
        "triangles": {
          "description": "How many triangles its render mesh has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "ordinal",
        "name",
        "stable_target",
        "triangles",
        "color",
        "opacity",
        "face_appearances",
        "bounds"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.scene` returns: the product scene, without modelling overlays or mesh data.",
  "properties": {
    "bodies": {
      "items": {
        "$ref": "#/$defs/SceneBody"
      },
      "type": "array"
    },
    "bounds": {
      "anyOf": [
        {
          "$ref": "#/$defs/Bounds"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bounds of every body, or `null` when there is none."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "overlays": {
      "description": "Always false: modelling overlays (sketches, planes, handles) are never in the scene.",
      "type": "boolean"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "bodies",
    "bounds",
    "overlays"
  ],
  "title": "RenderSceneInfo",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
No parameters. Authoritative product-scene metadata, without modelling overlays or mesh payloads. Explicitly settles stale geometry; does not render an image. See docs/render-workspace.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_scene",
  "id": "render.scene",
  "label": "Inspect Render Scene",
  "panel": "SCENE",
  "params": "No parameters. Authoritative product-scene metadata, without modelling overlays or mesh payloads. Explicitly settles stale geometry; does not render an image. See docs/render-workspace.md",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "RENDER"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/render.scene.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.scene.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.scene.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.scene.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.scene.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.scene.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.scene.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.scene.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.scene.md) | unchanged | input: introduced, output: introduced |
| [0.43.0](../../0.43.0/commands/render.scene.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.scene.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
