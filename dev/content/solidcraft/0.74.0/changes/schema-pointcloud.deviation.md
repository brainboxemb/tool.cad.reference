{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "pointcloud.deviation — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-pointcloud.deviation.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/pointcloud.deviation.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /anyOf ` | **Not present** | ` [{"required": ["cloud"]}, {"required": ["mesh"]}] ` |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /not ` | **Not present** | ` {"required": ["cloud", "mesh"]} ` |
| ` /properties/cloud/description ` | ` "The point cloud, by id or name." ` | `` "The point cloud, by id or name. Give exactly one of `cloud` and `mesh`." `` |
| ` /properties/max_samples/description ` | ` "The most points measured: 1 to 2000000 (default 100000). A cloud with more points is\nsampled at every n-th point, with n the smallest whole number that keeps the count within\nthis limit, starting at the first point." ` | ` "The most points measured: 1 to 2000000 (default 100000). A larger scan is\nsampled at every n-th point, with n the smallest whole number that keeps the count within\nthis limit, starting at the first point." ` |
| ` /properties/mesh ` | **Not present** | ` {"description": "The placed mesh body, by name. Measure its shared vertices in mesh index order.", "type": "string"} ` |
| ` /properties/per_point/description ` | `` "`true` adds `distances`: one entry per measured point, in the order the points were\nmeasured. Default: false." `` | `` "`true` adds `distances`: one entry per sampled point in order, null for a failure. Default: false." `` |
| ` /required ` | ` ["cloud", "body"] ` | ` ["body"] ` |

#### Value pair 2: ` /description `

**0.73.0**

```json
"Measure how far each point of a point cloud lies from a body, on the body's exact faces as\nthey are trimmed (their edges and vertices included), never on a mesh. The cloud and the body\nare measured where they are placed now; nothing in the design changes. Distances are sampled\nat the points only: they say nothing about parts of the body that no point lies near."
```

**0.74.0**

```json
"Measure a point cloud or the vertices of a mesh body against the exact trimmed faces of\na CAD body, including their edges and vertices. Both inputs keep their current placements.\nDistances say nothing about parts of the body that no sample lies near."
```

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/DeviationFailure/properties/index/description ` | ` "The point's index in the cloud." ` | ` "The point index in the cloud or vertex index in the placed mesh body." ` |
| ` /$defs/DeviationPoint/properties/index/description ` | ` "The point's index in the cloud." ` | ` "The point index in the cloud or vertex index in the placed mesh body." ` |
| ` /anyOf ` | See value pair 3 | See value pair 3 |
| ` /properties/cloud ` | ` {"description": "The cloud, by id.", "format": "uint64", "minimum": 0, "type": "integer"} ` | **Not present** |
| ` /properties/cloud_points ` | ` {"description": "How many points the cloud has.", "format": "uint", "minimum": 0, "type": "integer"} ` | **Not present** |
| ` /properties/max_abs_mm/description ` | ` "The largest distance without its sign among the measured points (mm). It is a sampled\nmaximum: a point not in the cloud, or not sampled, may lie farther." ` | ` "The largest distance without its sign among the measured points (mm). It is a sampled\nmaximum: a point missing from the scan or skipped by sampling may lie farther." ` |
| ` /properties/point_precision_mm ` | ` {"description": "How exactly the cloud stores its points (mm): its coordinates are 32-bit floats, so a\npoint may lie this far from the value in its file.", "format": "double", "type": "number"} ` | **Not present** |
| ` /required ` | See value pair 8 | See value pair 8 |

#### Value pair 3: ` /anyOf `

**0.73.0**

Not present.

**0.74.0**

```json
[
  {
    "properties": {
      "cloud": {
        "description": "The cloud, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "cloud_points": {
        "description": "How many points the cloud has.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "point_precision_mm": {
        "description": "How far a point may lie from its file value due to 32-bit storage (mm).",
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "cloud",
      "cloud_points",
      "point_precision_mm"
    ],
    "type": "object"
  },
  {
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "mesh": {
        "description": "The placed mesh body, by name.",
        "type": "string"
      },
      "mesh_vertices": {
        "description": "How many shared vertices the mesh has before sampling.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "mesh",
      "mesh_vertices"
    ],
    "type": "object"
  }
]
```

#### Value pair 8: ` /required `

**0.73.0**

```json
[
  "cloud",
  "body",
  "faces",
  "signed",
  "sign_convention",
  "tolerance_mm",
  "cloud_points",
  "sample_step",
  "sampled",
  "measured",
  "failed",
  "mean_abs_mm",
  "mean_signed_mm",
  "rms_mm",
  "max_abs_mm",
  "within_tolerance",
  "within_tolerance_fraction",
  "outside",
  "inside",
  "on_boundary",
  "worst",
  "failures",
  "body_tolerance_mm",
  "point_precision_mm",
  "warnings"
]
```

**0.74.0**

```json
[
  "body",
  "faces",
  "signed",
  "sign_convention",
  "tolerance_mm",
  "sample_step",
  "sampled",
  "measured",
  "failed",
  "mean_abs_mm",
  "mean_signed_mm",
  "rms_mm",
  "max_abs_mm",
  "within_tolerance",
  "within_tolerance_fraction",
  "outside",
  "inside",
  "on_boundary",
  "worst",
  "failures",
  "body_tolerance_mm",
  "warnings"
]
```

Native metadata comparison only; runtime compatibility is not verified.
