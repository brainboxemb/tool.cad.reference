{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "move_point_cloud",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/move_point_cloud.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/move_point_cloud.json)

Point clouds

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/move_point_cloud.json)

## Native command JSON Schema

Moves a point cloud in its component, after its placement: turned (rotate), then moved (translate). Its reference: model\_reference \{"command": "move\_point\_cloud"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "move_point_cloud" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The point cloud by its name (PointCloud1; point\_clouds query) | minLength: ` 1 ` |
| ` rotate ` | ` object ` | No | A turn about an axis, counter-clockwise looking against it |  |
| ` translate ` | ` array ` of (` number `) | No | The move along x, y and z, mm | minItems: ` 3 `; maxItems: ` 3 ` |


### Structure: ` rotate `

- ` angle ` — ` number ` (required in this object): Degrees
- ` axis ` — ` array ` of (` number `) (required in this object): The axis' direction; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` origin ` — ` array ` of (` number `): A point of the axis, mm; the component's origin when left out; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Structure: ` translate `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "move_point_cloud",
    "name": "PointCloud1",
    "rotate": {
      "angle": 90,
      "axis": [
        0,
        0,
        1
      ]
    },
    "translate": [
      0,
      0,
      5
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves a point cloud in its component, after its placement: turned (rotate), then moved (translate). Its reference: model_reference {\"command\": \"move_point_cloud\"}.",
  "examples": [
    {
      "cmd": "move_point_cloud",
      "name": "PointCloud1",
      "rotate": {
        "angle": 90,
        "axis": [
          0,
          0,
          1
        ]
      },
      "translate": [
        0,
        0,
        5
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "move_point_cloud"
    },
    "name": {
      "description": "The point cloud by its name (PointCloud1; point_clouds query)",
      "minLength": 1,
      "type": "string"
    },
    "rotate": {
      "additionalProperties": false,
      "description": "A turn about an axis, counter-clockwise looking against it",
      "properties": {
        "angle": {
          "description": "Degrees",
          "type": "number"
        },
        "axis": {
          "description": "The axis' direction",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "origin": {
          "description": "A point of the axis, mm; the component's origin when left out",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "axis",
        "angle"
      ],
      "type": "object"
    },
    "translate": {
      "description": "The move along x, y and z, mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "move_point_cloud",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Point clouds

| Command | Fields | Result |
|---|---|---|
| `move_point_cloud` | `name`, `rotate` ({`origin` (the component's origin), `axis`, `angle` (degrees)}), `translate` ([x, y, z] mm): turned, then moved, in its component, after its placement | `{}`. Undo step `Move PointCloud1`; a motion that moves nothing is none |

### Point clouds > Align a point cloud

| Command | Fields | Result |
|---|---|---|
| `align_point_cloud` | `name`, `body` with `faces`, or `target_cloud`; `start`, `pairs`, `best_fit`, `region`, `max_distance`, `max_iterations`, `max_samples` | `motion` ({`linear` row by row, `translation`}: the cloud's motion in the design), `rms_mm`, `mean_mm`, `max_mm` (the distances of the points matched, after it), `matched` and `sampled` (points), `iterations`, `converged`, `best_fit`, `pairs_rms_mm` (with pairs: their root mean square distance after the motion). The motion goes into the cloud's placement (taken into its component's coordinates), as `move_point_cloud`'s does: undo step `Align PointCloud1`, none when it moves nothing |
