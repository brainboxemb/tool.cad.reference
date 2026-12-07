{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "filter_point_cloud",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/filter_point_cloud.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/filter_point_cloud.json)

Point cloud tools \> Filter

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/filter_point_cloud.json)

## Native command JSON Schema

Makes a new point cloud of a cloud's points without its outliers and noise and cropped by a box or a lasso; the cloud it came from is kept, hidden. Its reference: model\_reference \{"command": "filter\_point\_cloud"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "filter_point_cloud" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The point cloud by its name (PointCloud1; point\_clouds query) | minLength: ` 1 ` |
| ` crop_box ` | ` object ` | No | A crop by a box in the design's coordinates |  |
| ` keep_shown ` | ` boolean ` | No | The cloud it came from stays shown | default: ` false ` |
| ` lasso ` | ` object ` | No | A crop by a lasso: a polygon on a plane facing the viewer, the points seen inside it along normal |  |
| ` new_name ` | ` string ` | No | The new cloud's name; '\<name\> Filtered' when left out |  |
| ` radius ` | ` object ` | No | Outliers by radius: points with fewer than neighbors others within radius mm |  |
| ` smooth ` | ` object ` | No | Noise: each point moved onto the plane of its nearest points |  |
| ` statistical ` | ` object ` | No | Statistical outliers: points whose neighbors are farther than the cloud's mean by more than ratio standard deviations |  |


### Structure: ` crop_box `

- ` inside ` — ` boolean `: Keeps the points inside (false: those outside); default: ` true `
- ` max ` — ` array ` of (` number `) (required in this object): The highest corner, mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` min ` — ` array ` of (` number `) (required in this object): The lowest corner, mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Structure: ` lasso `

- ` inside ` — ` boolean `: Keeps the points inside (false: those outside); default: ` true `
- ` normal ` — ` array ` of (` number `) (required in this object): Toward the viewer; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` points ` — ` array ` of (` array ` of (` number `)) (required in this object): minItems: ` 3 `
    - ` Array item ` — ` array ` of (` number `): A corner, mm; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `

### Structure: ` radius `

- ` neighbors ` — ` integer `: default: ` 4 `; minimum: ` 1 `; maximum: ` 200 `
- ` radius ` — ` number ` (required in this object): mm

### Structure: ` smooth `

- ` neighbors ` — ` integer `: default: ` 16 `; minimum: ` 3 `; maximum: ` 200 `
- ` passes ` — ` integer `: default: ` 1 `; minimum: ` 1 `; maximum: ` 20 `

### Structure: ` statistical `

- ` neighbors ` — ` integer `: default: ` 16 `; minimum: ` 1 `; maximum: ` 200 `
- ` ratio ` — ` number `: default: ` 2.0 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "filter_point_cloud",
    "name": "PointCloud1",
    "statistical": {
      "neighbors": 16,
      "ratio": 2.0
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a new point cloud of a cloud's points without its outliers and noise and cropped by a box or a lasso; the cloud it came from is kept, hidden. Its reference: model_reference {\"command\": \"filter_point_cloud\"}.",
  "examples": [
    {
      "cmd": "filter_point_cloud",
      "name": "PointCloud1",
      "statistical": {
        "neighbors": 16,
        "ratio": 2.0
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "filter_point_cloud"
    },
    "crop_box": {
      "additionalProperties": false,
      "description": "A crop by a box in the design's coordinates",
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
    "keep_shown": {
      "default": false,
      "description": "The cloud it came from stays shown",
      "type": "boolean"
    },
    "lasso": {
      "additionalProperties": false,
      "description": "A crop by a lasso: a polygon on a plane facing the viewer, the points seen inside it along normal",
      "properties": {
        "inside": {
          "default": true,
          "description": "Keeps the points inside (false: those outside)",
          "type": "boolean"
        },
        "normal": {
          "description": "Toward the viewer",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "points": {
          "items": {
            "description": "A corner, mm",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "normal",
        "points"
      ],
      "type": "object"
    },
    "name": {
      "description": "The point cloud by its name (PointCloud1; point_clouds query)",
      "minLength": 1,
      "type": "string"
    },
    "new_name": {
      "description": "The new cloud's name; '<name> Filtered' when left out",
      "type": "string"
    },
    "radius": {
      "additionalProperties": false,
      "description": "Outliers by radius: points with fewer than neighbors others within radius mm",
      "properties": {
        "neighbors": {
          "default": 4,
          "maximum": 200,
          "minimum": 1,
          "type": "integer"
        },
        "radius": {
          "description": "mm",
          "type": "number"
        }
      },
      "required": [
        "radius"
      ],
      "type": "object"
    },
    "smooth": {
      "additionalProperties": false,
      "description": "Noise: each point moved onto the plane of its nearest points",
      "properties": {
        "neighbors": {
          "default": 16,
          "maximum": 200,
          "minimum": 3,
          "type": "integer"
        },
        "passes": {
          "default": 1,
          "maximum": 20,
          "minimum": 1,
          "type": "integer"
        }
      },
      "type": "object"
    },
    "statistical": {
      "additionalProperties": false,
      "description": "Statistical outliers: points whose neighbors are farther than the cloud's mean by more than ratio standard deviations",
      "properties": {
        "neighbors": {
          "default": 16,
          "maximum": 200,
          "minimum": 1,
          "type": "integer"
        },
        "ratio": {
          "default": 2.0,
          "type": "number"
        }
      },
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "filter_point_cloud",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Point cloud tools > Filter

| Command | Fields | Result |
|---|---|---|
| `filter_point_cloud` | `name`, `new_name`, `keep_shown`, and the parts above | `name` (the new cloud's), `count`, `from` (the cloud's points), `cropped`, `statistical`, `radius` (points each took out), `smoothed` (points moved), `largest_move_mm`. Undo step `Filter PointCloud1` |

## Survey point clouds

**Queries.** `point_clouds` gives a full import's `count` (every point),
`"stored": true` and `"missing": true` while its file is not found.
`point_cloud_points` gives a full import's display sample; `max_points`
thins any cloud's points further (`step`); `count` is the points given,
`cloud_count` the cloud's. Align Point Cloud, Point Cloud Deviation and
Reconstruct Mesh work on a full import's display sample within their own
limits. `filter_point_cloud` with only `crop_box` and/or `lasso` reads
every point a chunk at a time (with a kept-inside box only the chunks
whose box meets it) and makes a new full cloud; with outliers or
smoothing it works on an even sample of at most 20000000 points and makes
a cloud in the design (`sampled` gives the sample's size, 0 otherwise).
