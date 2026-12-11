{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "view.pick",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/view.pick.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/view.pick.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/view.pick.json)

## Input JSON Schema

The rays to answer, and the app's pixel parameters, which only the running app can answer.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all ` | ` boolean \| null ` | No | Every body each ray meets, nearest first, not only the nearest. |  |
| ` edge_px ` | ` number \| null ` | No | How near a pixel an edge counts: the running app's. | format: ` "double" ` |
| ` edges ` | ` boolean \| null ` | No | Edges and vertices near a pixel: the running app's. |  |
| ` frame ` | ` string \| null ` | No | The pixels' frame (\`window\` or \`model\`): the running app's. |  |
| ` height ` | ` number \| null ` | No | A model render's height for its pixels: the running app's. | format: ` "double" ` |
| ` include_ghosted ` | ` boolean \| null ` | No | Ghosted bodies: the running app's. |  |
| ` pixels ` | ` array \| null ` | No | Screenshot pixels: answered only by the running app. |  |
| ` rays ` | ` array \| null ` | No | World rays, answered in order. |  |
| ` width ` | ` number \| null ` | No | A model render's width for its pixels: the running app's. | format: ` "double" ` |


### Structure: ` pixels `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` rays `

- ` Array item ` — [` PickRay `](#input-json-schema-type-pickray)

### Referenced types

#### Input JSON Schema type PickRay

` object `

One world-space ray.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dir ` | ` array ` of (` number `) | Yes | Its direction (any length but zero). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes | Where the ray starts, in world millimetres. | minItems: ` 3 `; maxItems: ` 3 ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "PickRay": {
      "additionalProperties": false,
      "description": "One world-space ray.",
      "properties": {
        "dir": {
          "description": "Its direction (any length but zero).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "origin": {
          "description": "Where the ray starts, in world millimetres.",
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
        "dir"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The rays to answer, and the app's pixel parameters, which only the running app can answer.",
  "properties": {
    "all": {
      "description": "Every body each ray meets, nearest first, not only the nearest.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "edge_px": {
      "description": "How near a pixel an edge counts: the running app's.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "edges": {
      "description": "Edges and vertices near a pixel: the running app's.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "frame": {
      "description": "The pixels' frame (`window` or `model`): the running app's.",
      "type": [
        "string",
        "null"
      ]
    },
    "height": {
      "description": "A model render's height for its pixels: the running app's.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "include_ghosted": {
      "description": "Ghosted bodies: the running app's.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "pixels": {
      "description": "Screenshot pixels: answered only by the running app.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "rays": {
      "description": "World rays, answered in order.",
      "items": {
        "$ref": "#/$defs/PickRay"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "width": {
      "description": "A model render's width for its pixels: the running app's.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "ViewPickParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

One entry per ray, in order: \`null\` where the ray meets nothing, a hit (\`body\`, \`face\`, \`point\`, \`normal\`, \`depth\`, with \`edge\` or \`vertex\` where the ray passes through one, and \`occurrence\`, \`occurrence\_name\`, \`component\` for a placed part's body), or with \`all\` a list of hits nearest first.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | ` string ` | Yes | \`rays\`: the answers are of world rays, not of a view. |  |
| ` hits ` | ` array<any> ` | Yes | One entry per ray. |  |


### Structure: ` hits `

- ` Array item ` — ` any `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "One entry per ray, in order: `null` where the ray meets nothing, a hit\n(`body`, `face`, `point`, `normal`, `depth`, with `edge` or `vertex` where the ray passes\nthrough one, and `occurrence`, `occurrence_name`, `component` for a placed part's body), or\nwith `all` a list of hits nearest first.",
  "properties": {
    "frame": {
      "description": "`rays`: the answers are of world rays, not of a view.",
      "type": "string"
    },
    "hits": {
      "description": "One entry per ray.",
      "items": true,
      "type": "array"
    }
  },
  "required": [
    "frame",
    "hits"
  ],
  "title": "ViewPickResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
rays: [{origin: [x,y,z], dir: [x,y,z]}] (at most 1024); all?: bool (every body each ray meets, nearest first) → frame: "rays", hits: one per ray, null where it meets nothing, else {pixel (the ray, echoed as the app echoes it), body, face, point, normal, depth} with edge or vertex (record index) where the ray passes through one and occurrence, occurrence_name, component for a placed part's body; decided on the exact faces, the same answer headless as with the app. pixels, frame, width, height, edges, edge_px, include_ghosted: answered only by the running app
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "view.pick",
  "label": "Pick by Ray",
  "panel": "",
  "params": "rays: [{origin: [x,y,z], dir: [x,y,z]}] (at most 1024); all?: bool (every body each ray meets, nearest first) → frame: \"rays\", hits: one per ray, null where it meets nothing, else {pixel (the ray, echoed as the app echoes it), body, face, point, normal, depth} with edge or vertex (record index) where the ray passes through one and occurrence, occurrence_name, component for a placed part's body; decided on the exact faces, the same answer headless as with the app. pixels, frame, width, height, edges, edge_px, include_ghosted: answered only by the running app",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/view.pick.md) | metadata changed | input: modified |
| [0.57.0](../../0.57.0/commands/view.pick.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.pick.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.pick.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.pick.md) | metadata changed | input: modified |
| [0.52.0](../../0.52.0/commands/view.pick.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.pick.md) | metadata changed | output: modified |
| [0.49.0](../../0.49.0/commands/view.pick.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.pick.md) | metadata changed | input: modified, output: modified |
| 0.45.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
