{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.library.targets",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.library.targets.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.library.targets.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.library.targets.json)

## Input JSON Schema

List a page of the bodies a render would show, with their place in the render scene and their looks, to pick the targets for the library's surfaces. The model is brought up to date first, as for any command; no mesh is returned.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` limit ` | ` integer ` | No | The most bodies on the page: 1 to 128. Default: 128. | default: ` 128 `; minimum: ` 1 `; maximum: ` 128 `; format: ` "uint" ` |
| ` offset ` | ` integer ` | No | How many matching bodies to skip: at most 262 144. Default: 0. | default: ` 0 `; minimum: ` 0 `; maximum: ` 262144 `; format: ` "uint" ` |
| ` query ` | ` string ` | No | Text to look for in a body's name, ignoring case: at most 512 bytes (\`MAX\_BODY\_NAME\_BYTES\`, so a whole body name fits), without control characters. Default: every body. | default: ` "" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List a page of the bodies a render would show, with their place in the render scene and\ntheir looks, to pick the targets for the library's surfaces. The model is brought up to date\nfirst, as for any command; no mesh is returned.",
  "properties": {
    "limit": {
      "default": 128,
      "description": "The most bodies on the page: 1 to 128. Default: 128.",
      "format": "uint",
      "maximum": 128,
      "minimum": 1,
      "type": "integer"
    },
    "offset": {
      "default": 0,
      "description": "How many matching bodies to skip: at most 262 144. Default: 0.",
      "format": "uint",
      "maximum": 262144,
      "minimum": 0,
      "type": "integer"
    },
    "query": {
      "default": "",
      "description": "Text to look for in a body's name, ignoring case: at most 512 bytes (`MAX_BODY_NAME_BYTES`,\nso a whole body name fits), without control characters. Default: every body.",
      "type": "string"
    }
  },
  "title": "LibraryTargetsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.targets\` returns: a page of the bodies a render would show.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bounds ` | [` SceneBounds `](#output-json-schema-type-scenebounds) \| ` null ` | Yes | The box around every body shown (mm); \`null\` when none is. |  |
| ` items ` | ` array ` of ([` RenderTarget `](#output-json-schema-type-rendertarget)) | Yes |  |  |
| ` next_offset ` | ` integer \| null ` | Yes | The \`offset\` of the next page; \`null\` on the last page. | minimum: ` 0 `; format: ` "uint" ` |
| ` offset ` | ` integer ` | Yes | How many matching bodies come before this page. | minimum: ` 0 `; format: ` "uint" ` |
| ` revision ` | ` integer ` | Yes | The design's revision the bodies were read at. | minimum: ` 0 `; format: ` "uint64" ` |
| ` total ` | ` integer ` | Yes | How many bodies match, on all pages together. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bounds `

- ` anyOf 1 ` — [` SceneBounds `](#output-json-schema-type-scenebounds)
- ` anyOf 2 ` — ` null `

### Structure: ` items `

- ` Array item ` — [` RenderTarget `](#output-json-schema-type-rendertarget)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Pbr

` object `

A body's PBR look.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dielectric_ior ` | ` number ` | Yes |  | format: ` "double" ` |
| ` metallic ` | ` number ` | Yes |  | format: ` "double" ` |
| ` roughness ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RenderTarget

` object `

A body a render would show.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | ` array ` of (` integer `) | Yes | Its colour: red, green and blue, 0 to 255. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` name ` | ` string ` | Yes | Its name, with its component's path when it is in one. |  |
| ` opacity ` | ` number ` | Yes | How opaque it is: 1 is solid. | format: ` "double" ` |
| ` ordinal ` | ` integer ` | Yes | Its place in the render scene, from 0, among all bodies shown. | minimum: ` 0 `; format: ` "uint" ` |
| ` pbr ` | [` Pbr `](#output-json-schema-type-pbr) \| ` null ` | Yes | Its PBR look; \`null\` when it has none. |  |
| ` stable_target ` | [` StableRenderTarget `](#output-json-schema-type-stablerendertarget) \| ` null ` | Yes | Its saved definition, feature and occurrence identity; \`null\` when no stable target exists. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SceneBounds

` object `

A box, by its corners (mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StableRenderTarget

` object `

A stable body identity accepted by saved surface, optical and clear-coat bindings.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The owning component, or 0 for the root definition. | minimum: ` 0 `; format: ` "uint64" ` |
| ` definition ` | ` string ` | Yes | The saved body definition's name. |  |
| ` feature ` | ` integer ` | Yes | The feature that produced the body. | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence_path ` | ` array ` of (` integer `) | Yes | The ordered occurrence ids from the root; empty for a root definition. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Pbr": {
      "description": "A body's PBR look.",
      "properties": {
        "dielectric_ior": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "metallic": {
          "format": "double",
          "type": "number"
        },
        "roughness": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "metallic",
        "roughness",
        "dielectric_ior"
      ],
      "type": "object"
    },
    "RenderTarget": {
      "description": "A body a render would show.",
      "properties": {
        "color": {
          "description": "Its colour: red, green and blue, 0 to 255.",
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "Its name, with its component's path when it is in one.",
          "type": "string"
        },
        "opacity": {
          "description": "How opaque it is: 1 is solid.",
          "format": "double",
          "type": "number"
        },
        "ordinal": {
          "description": "Its place in the render scene, from 0, among all bodies shown.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "pbr": {
          "anyOf": [
            {
              "$ref": "#/$defs/Pbr"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its PBR look; `null` when it has none."
        },
        "stable_target": {
          "anyOf": [
            {
              "$ref": "#/$defs/StableRenderTarget"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its saved definition, feature and occurrence identity; `null` when no stable target exists."
        }
      },
      "required": [
        "ordinal",
        "name",
        "stable_target",
        "color",
        "opacity",
        "pbr"
      ],
      "type": "object"
    },
    "SceneBounds": {
      "description": "A box, by its corners (mm).",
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
    "StableRenderTarget": {
      "description": "A stable body identity accepted by saved surface, optical and clear-coat bindings.",
      "properties": {
        "component": {
          "description": "The owning component, or 0 for the root definition.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "definition": {
          "description": "The saved body definition's name.",
          "type": "string"
        },
        "feature": {
          "description": "The feature that produced the body.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence_path": {
          "description": "The ordered occurrence ids from the root; empty for a root definition.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "definition",
        "feature",
        "component",
        "occurrence_path"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.library.targets` returns: a page of the bodies a render would show.",
  "properties": {
    "bounds": {
      "anyOf": [
        {
          "$ref": "#/$defs/SceneBounds"
        },
        {
          "type": "null"
        }
      ],
      "description": "The box around every body shown (mm); `null` when none is."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "items": {
      "items": {
        "$ref": "#/$defs/RenderTarget"
      },
      "type": "array"
    },
    "next_offset": {
      "description": "The `offset` of the next page; `null` on the last page.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "offset": {
      "description": "How many matching bodies come before this page.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "revision": {
      "description": "The design's revision the bodies were read at.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "total": {
      "description": "How many bodies match, on all pages together.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "items",
    "total",
    "offset",
    "next_offset",
    "revision",
    "bounds"
  ],
  "title": "LibraryTargets",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
query?: exact-name substring; offset?:0; limit?:128 (1..128). Returns a bounded page of captured body ordinals/names, revision and scene bounds. Settles the model through ordinary command handling; never returns a large mesh payload.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "render.library.targets",
  "label": "Find Render Library Targets",
  "panel": "",
  "params": "query?: exact-name substring; offset?:0; limit?:128 (1..128). Returns a bounded page of captured body ordinals/names, revision and scene bounds. Settles the model through ordinary command handling; never returns a large mesh payload.",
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
| [0.57.0](../../0.57.0/commands/render.library.targets.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.library.targets.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.library.targets.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.library.targets.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.library.targets.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.library.targets.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.library.targets.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.library.targets.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.library.targets.md) | unchanged | input: modified |
| [0.43.0](../../0.43.0/commands/render.library.targets.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.library.targets.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
