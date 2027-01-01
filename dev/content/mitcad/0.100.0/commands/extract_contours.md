{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "extract_contours",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/extract_contours.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/extract_contours.json)

Point clouds \> Survey point clouds

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/extract_contours.json)

## Native command JSON Schema

Makes the contour lines of a point cloud's ground (design Z up) as sketches, one on a horizontal plane at each elevation of the interval between the ground's lowest and highest heights, from every point the cloud keeps collected into a height grid of the given cell. Its reference: model\_reference \{"command": "extract\_contours"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cell ` | ` number ` | Yes | The height grid's cell, mm: the analysis' resolution | exclusiveMinimum: ` 0 ` |
| ` cmd ` | ` "extract_contours" ` | Yes |  |  |
| ` interval ` | ` number ` | Yes | Between neighboring elevations, mm | exclusiveMinimum: ` 0 ` |
| ` name ` | ` string ` | Yes | The point cloud by its name (PointCloud1; point\_clouds query) | minLength: ` 1 ` |
| ` base ` | ` number ` | No | An elevation the contours pass through, mm; 0 when left out |  |
| ` boundary ` | ` array ` of (` array ` of (` number `)) | No | A polygon of the design's XY plane, mm, inside which the ground is taken; the whole cloud when left out |  |
| ` profiles ` | ` array ` of (` object `) | No | Closed sketch profiles seen from above as the boundary instead of a polygon (a profile's holes are outside it), each \{"sketch": "F\<n\>", "region": "r\{...\}"\} as the profiles query gives them |  |
| ` tolerance ` | ` number ` | No | How far a thinned line may stray from the contour, mm; a quarter of the cell when left out | minimum: ` 0 ` |


### Structure: ` boundary `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` profiles `

- ` Array item ` — ` object `
    - ` region ` — ` string ` (required in this object)
    - ` sketch ` — ` string ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "cell": 250,
    "cmd": "extract_contours",
    "interval": 500,
    "name": "PointCloud1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes the contour lines of a point cloud's ground (design Z up) as sketches, one on a horizontal plane at each elevation of the interval between the ground's lowest and highest heights, from every point the cloud keeps collected into a height grid of the given cell. Its reference: model_reference {\"command\": \"extract_contours\"}.",
  "examples": [
    {
      "cell": 250,
      "cmd": "extract_contours",
      "interval": 500,
      "name": "PointCloud1"
    }
  ],
  "properties": {
    "base": {
      "description": "An elevation the contours pass through, mm; 0 when left out",
      "type": "number"
    },
    "boundary": {
      "description": "A polygon of the design's XY plane, mm, inside which the ground is taken; the whole cloud when left out",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "cell": {
      "description": "The height grid's cell, mm: the analysis' resolution",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "cmd": {
      "const": "extract_contours"
    },
    "interval": {
      "description": "Between neighboring elevations, mm",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "name": {
      "description": "The point cloud by its name (PointCloud1; point_clouds query)",
      "minLength": 1,
      "type": "string"
    },
    "profiles": {
      "description": "Closed sketch profiles seen from above as the boundary instead of a polygon (a profile's holes are outside it), each {\"sketch\": \"F<n>\", \"region\": \"r{...}\"} as the profiles query gives them",
      "items": {
        "additionalProperties": false,
        "properties": {
          "region": {
            "type": "string"
          },
          "sketch": {
            "type": "string"
          }
        },
        "required": [
          "sketch",
          "region"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "tolerance": {
      "description": "How far a thinned line may stray from the contour, mm; a quarter of the cell when left out",
      "minimum": 0,
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "name",
    "interval",
    "cell"
  ],
  "title": "extract_contours",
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

Point clouds > Survey point clouds

| Command | Fields | Result |
|---|---|---|
| `extract_contours` | `name` (the cloud), `interval` (mm, more than zero), `cell` (mm, more than zero), `base` (mm, 0), `tolerance` (mm; a quarter of the cell), `boundary` (a polygon of `[x, y]` in the design's XY plane, mm) or `profiles` (`[{"sketch", "region"}]`, [sketch profiles](#boundaries-of-sketch-profiles)); the whole cloud without either | `sketches` (`sketch`, `elevation_mm`), `lines`, `segments`, `low_mm`, `high_mm`, `points` (read in the grid), `cells`, `filled`. One undo step `Extract Contours` for all |

### Point clouds > Survey point clouds

| Query | Fields | Result |
|---|---|---|
| `terrain_volume` | `name` (the cloud), `cell` (mm), `datum` (mm, 0), `boundary` or `profiles` (as `extract_contours`'s) | `above_mm3` (cut: heights above the datum times the cell's area), `below_mm3` (fill), `net_mm3`, `area_mm2`, `cells`, `empty_cells` (inside the boundary without a height, left out), `filled_cells`, `low_mm`, `high_mm`, `points`, `name` |

#### Point clouds > Survey point clouds > Boundaries of sketch profiles

`extract_contours` and `terrain_volume` take `"profiles": [{"sketch",
"region"}]` (as Extrude's) instead of a `boundary` polygon ("give the
boundary as points or as sketch profiles, not both"):

```json
{"query":"terrain_volume","name":"Survey","cell":500,
 "profiles":[{"sketch":"F4","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}
```
