{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.pick",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.pick.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.pick.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.pick.json)

## Input JSON Schema

The rays to answer, and the app's pixel parameters, which only the running app can answer.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all ` | ` boolean \| null ` | No | Every body each ray meets, nearest first, not only the nearest. |  |
| ` bodies ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | Only these bodies, by name, of the bodies shown, as \`inspect.clearance\` names them; a name that is no body is refused. Default (or \`null\`): every shown body. An empty list names none, so the rays (or pixels) meet no body. Headless and in the running app alike. |  |
| ` cloud_radius ` | ` number \| null ` | No | Perpendicular radius (mm) around a world ray for picking point-cloud points (default 1 mm; 0 disables point-cloud picks for rays). Giving it turns \`clouds\` on. | format: ` "double" ` |
| ` clouds ` | ` boolean \| null ` | No | Pick visible point-cloud points too (default: only when \`cloud\_radius\` or \`point\_px\` is given, so a call that names neither keeps its earlier answer). |  |
| ` edge_px ` | ` number \| null ` | No | How near a pixel an edge counts: the running app's. | format: ` "double" ` |
| ` edges ` | ` boolean \| null ` | No | Edges and vertices near a pixel: the running app's. |  |
| ` frame ` | ` string \| null ` | No | The pixels' frame (\`window\` or \`model\`): the running app's. |  |
| ` height ` | ` number \| null ` | No | A model render's height for its pixels: the running app's. | format: ` "double" ` |
| ` include_ghosted ` | ` boolean \| null ` | No | Ghosted bodies: the running app's. |  |
| ` pixels ` | ` array \| null ` | No | Screenshot pixels: answered only by the running app. |  |
| ` point_px ` | ` number \| null ` | No | Screen-space radius (points) around a pixel for picking point-cloud points: the running app's. Giving it turns \`clouds\` on. | format: ` "double" ` |
| ` rays ` | ` array \| null ` | No | World rays, answered in order. |  |
| ` sketch ` | ` integer \| null ` | No | A sketch, by id (#14352): each point-cloud hit also gets \`sketch\_point\` \[x, y\], where the picked point projects straight onto that sketch's plane (sketch coordinates, mm), and \`off\_plane\`, its signed distance from the plane along the normal (mm). Headless and in the running app alike. | minimum: ` 0 `; format: ` "uint64" ` |
| ` width ` | ` number \| null ` | No | A model render's width for its pixels: the running app's. | format: ` "double" ` |


### Structure: ` bodies `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` pixels `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` rays `

- ` Array item ` — [` PickRay `](#input-json-schema-type-pickray)

### Referenced types

#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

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
    "NameList": {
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
      "description": "A name, or a list of names (at most 10000)."
    },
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
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Only these bodies, by name, of the bodies shown, as `inspect.clearance` names them; a\nname that is no body is refused. Default (or `null`): every shown body. An empty list\nnames none, so the rays (or pixels) meet no body. Headless and in the running app alike."
    },
    "cloud_radius": {
      "description": "Perpendicular radius (mm) around a world ray for picking point-cloud points (default 1 mm;\n0 disables point-cloud picks for rays). Giving it turns `clouds` on.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "clouds": {
      "description": "Pick visible point-cloud points too (default: only when `cloud_radius` or `point_px` is\ngiven, so a call that names neither keeps its earlier answer).",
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
    "point_px": {
      "description": "Screen-space radius (points) around a pixel for picking point-cloud points: the running\napp's. Giving it turns `clouds` on.",
      "format": "double",
      "type": [
        "number",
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
    "sketch": {
      "description": "A sketch, by id (#14352): each point-cloud hit also gets `sketch_point` [x, y], where the\npicked point projects straight onto that sketch's plane (sketch coordinates, mm), and\n`off_plane`, its signed distance from the plane along the normal (mm). Headless and in\nthe running app alike.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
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
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` warnings ` | ` array ` of (` string `) | No | Bodies skipped because ray casting failed on them (at most one entry per body). |  |


### Structure: ` hits `

- ` Array item ` — ` any `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "One entry per ray, in order: `null` where the ray meets nothing, a hit\n(`body`, `face`, `point`, `normal`, `depth`, with `edge` or `vertex` where the ray passes\nthrough one, and `occurrence`, `occurrence_name`, `component` for a placed part's body), or\nwith `all` a list of hits nearest first.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frame": {
      "description": "`rays`: the answers are of world rays, not of a view.",
      "type": "string"
    },
    "hits": {
      "description": "One entry per ray.",
      "items": true,
      "type": "array"
    },
    "warnings": {
      "description": "Bodies skipped because ray casting failed on them (at most one entry per body).",
      "items": {
        "type": "string"
      },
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
rays: [{origin: [x,y,z], dir: [x,y,z]}] (at most 1024); all?: bool (every body and point cloud each ray meets, nearest first); bodies?: [names] (only these of the shown bodies; default every shown body; a name that is no body is refused; [] meets no body; the running app takes it too); clouds?: bool (pick visible point-cloud points too; default: only when cloud_radius or point_px is given), cloud_radius?: mm (default 1.0, 0 disables point-cloud picks on rays), sketch?: id (each point-cloud hit also gets sketch_point [x, y], where it projects straight onto that sketch's plane, and off_plane mm) → frame: "rays", hits: one per ray, null where it meets nothing, else for a body {pixel (the ray, echoed as the app echoes it), body, face, point, normal, depth} with edge or vertex (record index) where the ray passes through one and occurrence, occurrence_name, component for a placed part's body, or for a section's cut face {pixel, body, face: null, section_cap: true, section_plane: the plane's id, point, normal: the plane's, depth} (under a Section Analysis a ray passes over what the section cuts away, as the viewport draws it), or for a point cloud {pixel, body: null, face: null, cloud, cloud_name, point_index, point, depth, distance_mm}; warnings?: [string] (bodies skipped when ray casting fails on them; without all, a body behind a ray's nearest hit is not tried, so its failure does not warn); decided on exact geometry, the same answer headless as with the app. pixels, frame, width, height, edges, edge_px, point_px, include_ghosted: answered only by the running app
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "view.pick",
  "label": "Pick by Ray",
  "panel": "",
  "params": "rays: [{origin: [x,y,z], dir: [x,y,z]}] (at most 1024); all?: bool (every body and point cloud each ray meets, nearest first); bodies?: [names] (only these of the shown bodies; default every shown body; a name that is no body is refused; [] meets no body; the running app takes it too); clouds?: bool (pick visible point-cloud points too; default: only when cloud_radius or point_px is given), cloud_radius?: mm (default 1.0, 0 disables point-cloud picks on rays), sketch?: id (each point-cloud hit also gets sketch_point [x, y], where it projects straight onto that sketch's plane, and off_plane mm) → frame: \"rays\", hits: one per ray, null where it meets nothing, else for a body {pixel (the ray, echoed as the app echoes it), body, face, point, normal, depth} with edge or vertex (record index) where the ray passes through one and occurrence, occurrence_name, component for a placed part's body, or for a section's cut face {pixel, body, face: null, section_cap: true, section_plane: the plane's id, point, normal: the plane's, depth} (under a Section Analysis a ray passes over what the section cuts away, as the viewport draws it), or for a point cloud {pixel, body: null, face: null, cloud, cloud_name, point_index, point, depth, distance_mm}; warnings?: [string] (bodies skipped when ray casting fails on them; without all, a body behind a ray's nearest hit is not tried, so its failure does not warn); decided on exact geometry, the same answer headless as with the app. pixels, frame, width, height, edges, edge_px, point_px, include_ghosted: answered only by the running app",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
