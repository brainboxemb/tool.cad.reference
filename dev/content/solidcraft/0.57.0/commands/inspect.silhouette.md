{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "inspect.silhouette",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/inspect.silhouette.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/inspect.silhouette.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/inspect.silhouette.json)

## Input JSON Schema

A tightly framed, view-aligned union of the projected body meshes, as a run-length mask. Changes nothing in the design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` BodyNames `](#input-json-schema-type-bodynames) | No | The world bodies to outline, by name; a named hidden body is included. Default: the visible bodies. |  |
| ` camera ` | [` SilhouetteCamera `](#input-json-schema-type-silhouettecamera) | No | A camera to look from, in mm and radians; \`fov\` 0 means parallel. Not with \`view\`. |  |
| ` rows ` | ` integer ` | No | The mask's height in pixels, clamped to 16..1024. Default: 240. | default: ` 240 ` |
| ` view ` | ` string ` | No | A standard view to look from. Not with \`camera\`. Default: front. |  |


### Referenced types

#### Input JSON Schema type BodyNames

` string ` \| ` array ` of (` string `)

One body name, or a list of up to 10000.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type SilhouetteCamera

` object `

An orbit camera, in mm and radians. Other keys are ignored.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes | From the target to the eye, in mm. | exclusiveMinimum: ` 0 ` |
| ` pitch ` | ` number ` | Yes | Elevation above the ground plane. |  |
| ` target ` | ` array ` of (` number `) | Yes | The point the camera looks at, in mm: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes | Turn about the vertical axis; 0 looks along +Y, from the front. |  |
| ` fov ` | ` number ` | No | Vertical field of view; 0 is parallel. Default: 0. | default: ` 0.0 `; minimum: ` 0 ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "BodyNames": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "One body name, or a list of up to 10000."
    },
    "SilhouetteCamera": {
      "description": "An orbit camera, in mm and radians. Other keys are ignored.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm.",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "fov": {
          "default": 0.0,
          "description": "Vertical field of view; 0 is parallel. Default: 0.",
          "minimum": 0,
          "type": "number"
        },
        "pitch": {
          "description": "Elevation above the ground plane.",
          "type": "number"
        },
        "target": {
          "description": "The point the camera looks at, in mm: [x, y, z].",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "yaw": {
          "description": "Turn about the vertical axis; 0 looks along +Y, from the front.",
          "type": "number"
        }
      },
      "required": [
        "target",
        "yaw",
        "pitch",
        "distance"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A tightly framed, view-aligned union of the projected body meshes, as a run-length mask. Changes nothing in the design.",
  "not": {
    "required": [
      "view",
      "camera"
    ]
  },
  "properties": {
    "bodies": {
      "$ref": "#/$defs/BodyNames",
      "description": "The world bodies to outline, by name; a named hidden body is included. Default: the\nvisible bodies."
    },
    "camera": {
      "$ref": "#/$defs/SilhouetteCamera",
      "description": "A camera to look from, in mm and radians; `fov` 0 means parallel. Not with `view`."
    },
    "rows": {
      "default": 240,
      "description": "The mask's height in pixels, clamped to 16..1024. Default: 240.",
      "type": "integer"
    },
    "view": {
      "description": "A standard view to look from. Not with `camera`. Default: front.",
      "type": "string"
    }
  },
  "title": "SilhouetteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.silhouette\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many bodies are in the outline. | minimum: ` 0 `; format: ` "uint" ` |
| ` box_mm ` | ` array ` of (` array ` of (` number `)) | Yes | The view-plane box the mask frames, in mm: \`\[\[u\_min, v\_min\], \[u\_max, v\_max\]\]\`, u along \`right\` and v along \`up\`. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` height ` | ` integer ` | Yes | The mask's height in pixels. | minimum: ` 0 `; format: ` "uint" ` |
| ` mask ` | ` array ` of (` array ` of (` array ` of (` integer `))) | Yes | One entry per pixel row, top first: the filled runs of that row as \`\[start, end)\` pixel columns. |  |
| ` mm_per_px ` | ` number ` | Yes | The size of a pixel in the view plane, in mm. | format: ` "double" ` |
| ` projection ` | [` SilhouetteProjection `](#output-json-schema-type-silhouetteprojection) | Yes |  |  |
| ` right ` | ` array ` of (` number `) | Yes | The world direction of the mask's x axis. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` triangles ` | ` integer ` | Yes | How many triangles they have. | minimum: ` 0 `; format: ` "uint" ` |
| ` up ` | ` array ` of (` number `) | Yes | The world direction of the mask's rows going up. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` width ` | ` integer ` | Yes | The mask's width in pixels. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` box_mm `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` mask `

- ` Array item ` — ` array ` of (` array ` of (` integer `))
    - ` Array item ` — ` array ` of (` integer `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` right `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` up `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type SilhouetteProjection

` string `

How the silhouette is projected. enum: ` ["perspective", "parallel"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SilhouetteProjection": {
      "description": "How the silhouette is projected.",
      "enum": [
        "perspective",
        "parallel"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.silhouette` returns.",
  "properties": {
    "bodies": {
      "description": "How many bodies are in the outline.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "box_mm": {
      "description": "The view-plane box the mask frames, in mm: `[[u_min, v_min], [u_max, v_max]]`, u along\n`right` and v along `up`.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "height": {
      "description": "The mask's height in pixels.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "mask": {
      "description": "One entry per pixel row, top first: the filled runs of that row as `[start, end)` pixel\ncolumns.",
      "items": {
        "items": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "type": "array"
    },
    "mm_per_px": {
      "description": "The size of a pixel in the view plane, in mm.",
      "format": "double",
      "type": "number"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "projection": {
      "$ref": "#/$defs/SilhouetteProjection"
    },
    "right": {
      "description": "The world direction of the mask's x axis.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "triangles": {
      "description": "How many triangles they have.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "up": {
      "description": "The world direction of the mask's rows going up.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "width": {
      "description": "The mask's width in pixels.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "width",
    "height",
    "mm_per_px",
    "box_mm",
    "right",
    "up",
    "projection",
    "bodies",
    "triangles",
    "mask"
  ],
  "title": "SilhouetteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view?: front|back|left|right|top|bottom|iso (default front); or camera?: {target: [x,y,z], yaw, pitch, distance, fov?} (mm, radians; fov 0 means parallel); bodies?: [world body names] (default visible bodies, named hidden bodies included); rows?: mask height in pixels (default 240, clamped to 16..1024) → tightly framed run-length mask, box_mm, mm_per_px, right/up, projection, body and triangle counts
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "silhouette",
  "id": "inspect.silhouette",
  "label": "Silhouette",
  "panel": "",
  "params": "view?: front|back|left|right|top|bottom|iso (default front); or camera?: {target: [x,y,z], yaw, pitch, distance, fov?} (mm, radians; fov 0 means parallel); bodies?: [world body names] (default visible bodies, named hidden bodies included); rows?: mask height in pixels (default 240, clamped to 16..1024) → tightly framed run-length mask, box_mm, mm_per_px, right/up, projection, body and triangle counts",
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
| [0.61.0](../../0.61.0/commands/inspect.silhouette.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.silhouette.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.silhouette.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.silhouette.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/inspect.silhouette.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.silhouette.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/inspect.silhouette.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/inspect.silhouette.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/inspect.silhouette.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/inspect.silhouette.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.silhouette.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
