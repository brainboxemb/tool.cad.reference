{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "align_point_cloud",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/align_point_cloud.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/align_point_cloud.json)

Point clouds \> Align a point cloud

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/align_point_cloud.json)

## Native command JSON Schema

Moves a point cloud onto a body (its faces, or some of them), a mesh body or another cloud: from where it is, from picked point pairs or from its shape, refined by the best fit (iterative closest points); answers the motion and the remaining deviation. The point\_cloud\_alignment query takes the same fields and moves nothing. Its reference: model\_reference \{"command": "align\_point\_cloud"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "align_point_cloud" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The point cloud by its name (PointCloud1; point\_clouds query) | minLength: ` 1 ` |
| ` best_fit ` | ` boolean ` | No | Refines the start by the best fit | default: ` true ` |
| ` body ` | ` string ` | No | The target body's uid (bodies query); or give target\_cloud |  |
| ` faces ` | ` array ` of (` string `) | No | Only these faces of the body are matched; all when left out |  |
| ` max_distance ` | ` number ` | No | Points farther than this from the target (mm) are left out; the mean distance and three standard deviations when left out |  |
| ` max_iterations ` | ` integer ` | No | The best fit's rounds at most | default: ` 200 `; minimum: ` 1 `; maximum: ` 1000 ` |
| ` max_samples ` | ` integer ` | No | The cloud's points matched at most (every n-th of a larger cloud) | default: ` 20000 `; minimum: ` 3 `; maximum: ` 1000000 ` |
| ` pairs ` | ` array ` of (` object `) | No | Picked point pairs, at least three: a point on the cloud and its place on the target, in the design's coordinates |  |
| ` region ` | ` object ` | No | Only the cloud's points in this box take part (inside is not read) |  |
| ` start ` | ` string ` | No | Where the best fit starts: where the cloud is (default), its middle and main axes matched to the target's, or the pairs | enum: ` ["placed", "shape", "pairs"] ` |
| ` target_cloud ` | ` string ` | No | Another point cloud as the target, by its name |  |


### Structure: ` faces `

- ` Array item ` — ` string `

### Structure: ` pairs `

- ` Array item ` — ` object `
    - ` cloud ` — ` array ` of (` number `) (required in this object): The point on the cloud, mm; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` target ` — ` array ` of (` number `) (required in this object): Its place on the target, mm; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `

### Structure: ` region `

- ` inside ` — ` boolean `: Keeps the points inside (false: those outside); default: ` true `
- ` max ` — ` array ` of (` number `) (required in this object): The highest corner, mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` min ` — ` array ` of (` number `) (required in this object): The lowest corner, mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "body": "F1.b0",
    "cmd": "align_point_cloud",
    "name": "PointCloud1",
    "start": "shape"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves a point cloud onto a body (its faces, or some of them), a mesh body or another cloud: from where it is, from picked point pairs or from its shape, refined by the best fit (iterative closest points); answers the motion and the remaining deviation. The point_cloud_alignment query takes the same fields and moves nothing. Its reference: model_reference {\"command\": \"align_point_cloud\"}.",
  "examples": [
    {
      "body": "F1.b0",
      "cmd": "align_point_cloud",
      "name": "PointCloud1",
      "start": "shape"
    }
  ],
  "properties": {
    "best_fit": {
      "default": true,
      "description": "Refines the start by the best fit",
      "type": "boolean"
    },
    "body": {
      "description": "The target body's uid (bodies query); or give target_cloud",
      "type": "string"
    },
    "cmd": {
      "const": "align_point_cloud"
    },
    "faces": {
      "description": "Only these faces of the body are matched; all when left out",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "max_distance": {
      "description": "Points farther than this from the target (mm) are left out; the mean distance and three standard deviations when left out",
      "type": "number"
    },
    "max_iterations": {
      "default": 200,
      "description": "The best fit's rounds at most",
      "maximum": 1000,
      "minimum": 1,
      "type": "integer"
    },
    "max_samples": {
      "default": 20000,
      "description": "The cloud's points matched at most (every n-th of a larger cloud)",
      "maximum": 1000000,
      "minimum": 3,
      "type": "integer"
    },
    "name": {
      "description": "The point cloud by its name (PointCloud1; point_clouds query)",
      "minLength": 1,
      "type": "string"
    },
    "pairs": {
      "description": "Picked point pairs, at least three: a point on the cloud and its place on the target, in the design's coordinates",
      "items": {
        "additionalProperties": false,
        "properties": {
          "cloud": {
            "description": "The point on the cloud, mm",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "target": {
            "description": "Its place on the target, mm",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "cloud",
          "target"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "region": {
      "additionalProperties": false,
      "description": "Only the cloud's points in this box take part (inside is not read)",
      "properties": {
        "inside": {
          "default": true,
          "description": "Keeps the points inside (false: those outside)",
          "type": "boolean"
        },
        "max": {
          "description": "The highest corner, mm",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
          "description": "The lowest corner, mm",
          "items": {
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
    "start": {
      "description": "Where the best fit starts: where the cloud is (default), its middle and main axes matched to the target's, or the pairs",
      "enum": [
        "placed",
        "shape",
        "pairs"
      ],
      "type": "string"
    },
    "target_cloud": {
      "description": "Another point cloud as the target, by its name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "align_point_cloud",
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

Point clouds > Align a point cloud

| Command | Fields | Result |
|---|---|---|
| `align_point_cloud` | `name`, `body` with `faces`, or `target_cloud`; `start`, `pairs`, `best_fit`, `region`, `max_distance`, `max_iterations`, `max_samples` | `motion` ({`linear` row by row, `translation`}: the cloud's motion in the design), `rms_mm`, `mean_mm`, `max_mm` (the distances of the points matched, after it), `matched` and `sampled` (points), `iterations`, `converged`, `best_fit`, `pairs_rms_mm` (with pairs: their root mean square distance after the motion). The motion goes into the cloud's placement (taken into its component's coordinates), as `move_point_cloud`'s does: undo step `Align PointCloud1`, none when it moves nothing |

### Point clouds > Align a point cloud

| Query | Fields | Result |
|---|---|---|
| `point_cloud_alignment` | as `align_point_cloud` | the same; the cloud stays where it is |
