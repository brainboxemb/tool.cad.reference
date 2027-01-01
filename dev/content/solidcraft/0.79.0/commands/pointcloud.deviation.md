{
  "referenceBackend": "solidcraft",
  "referenceCategory": "pointcloud",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "pointcloud.deviation",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/pointcloud.deviation.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/pointcloud.deviation.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/pointcloud.deviation.json)

## Input JSON Schema

Measure a point cloud or the vertices of a mesh body against the exact trimmed faces of a CAD body, including their edges and vertices. Both inputs keep their current placements. Distances say nothing about parts of the body that no sample lies near.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body to measure against, by name. A mesh body is refused: its triangles are not exact faces. |  |
| ` cloud ` | [` IdOrName `](#input-json-schema-type-idorname) | No | The point cloud, by id or name. Give exactly one of \`cloud\` and \`mesh\`. |  |
| ` faces ` | ` array \| null ` | No | Measure against only these faces of the body, by index as \`model.faces\` lists them. Default: every face. Distances to a face set are always unsigned. | default: ` null `; maxItems: ` 100000 ` |
| ` max_samples ` | ` number \| null ` | No | The most points measured: 1 to 2000000 (default 100000). A larger scan is sampled at every n-th point, with n the smallest whole number that keeps the count within this limit, starting at the first point. | default: ` null `; minimum: ` 1.0 `; maximum: ` 2000000.0 ` |
| ` mesh ` | ` string ` | No | The placed mesh body, by name. Measure its shared vertices in mesh index order. |  |
| ` per_point ` | ` boolean \| null ` | No | \`true\` adds \`distances\`: one entry per sampled point in order, null for a failure. Default: false. | default: ` null ` |
| ` shown_only ` | ` boolean \| null ` | No | For a point cloud, apply visibility and up to four point filters before sampling. Default false. | default: ` null ` |
| ` signed ` | ` boolean \| null ` | No | \`true\` gives each distance a sign: positive outside the body's material, negative inside it, zero on its boundary. Only a body that encloses a volume, measured on all its faces, has an inside; \`true\` is refused for any other. Default: \`true\` when the body encloses a volume and \`faces\` is not given, else \`false\`. | default: ` null ` |
| ` tolerance ` | ` number \| null ` | No | A point within this distance of the body counts as within tolerance, in mm: 0.0001 to 1000 (default 0.1). | default: ` null `; minimum: ` 0.0001 `; maximum: ` 1000.0 ` |
| ` worst ` | ` number \| null ` | No | How many of the farthest points to list in \`worst\`: 0 to 1000 (default 10). | default: ` null `; minimum: ` 0.0 `; maximum: ` 1000.0 ` |


### Structure: ` faces `

- ` Array item ` — ` integer `: minimum: ` 0 `

### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "cloud"
      ]
    },
    {
      "properties": {
        "shown_only": {
          "enum": [
            false,
            null
          ]
        }
      },
      "required": [
        "mesh"
      ]
    }
  ],
  "description": "Measure a point cloud or the vertices of a mesh body against the exact trimmed faces of\na CAD body, including their edges and vertices. Both inputs keep their current placements.\nDistances say nothing about parts of the body that no sample lies near.",
  "not": {
    "required": [
      "cloud",
      "mesh"
    ]
  },
  "properties": {
    "body": {
      "description": "The body to measure against, by name. A mesh body is refused: its triangles are not\nexact faces.",
      "type": "string"
    },
    "cloud": {
      "$ref": "#/$defs/IdOrName",
      "description": "The point cloud, by id or name. Give exactly one of `cloud` and `mesh`."
    },
    "faces": {
      "default": null,
      "description": "Measure against only these faces of the body, by index as `model.faces` lists them.\nDefault: every face. Distances to a face set are always unsigned.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 100000,
      "type": [
        "array",
        "null"
      ]
    },
    "max_samples": {
      "default": null,
      "description": "The most points measured: 1 to 2000000 (default 100000). A larger scan is\nsampled at every n-th point, with n the smallest whole number that keeps the count within\nthis limit, starting at the first point.",
      "maximum": 2000000.0,
      "minimum": 1.0,
      "type": [
        "number",
        "null"
      ]
    },
    "mesh": {
      "description": "The placed mesh body, by name. Measure its shared vertices in mesh index order.",
      "type": "string"
    },
    "per_point": {
      "default": null,
      "description": "`true` adds `distances`: one entry per sampled point in order, null for a failure. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "shown_only": {
      "default": null,
      "description": "For a point cloud, apply visibility and up to four point filters before sampling. Default false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "signed": {
      "default": null,
      "description": "`true` gives each distance a sign: positive outside the body's material, negative inside\nit, zero on its boundary. Only a body that encloses a volume, measured on all its faces,\nhas an inside; `true` is refused for any other. Default: `true` when the body encloses a\nvolume and `faces` is not given, else `false`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "tolerance": {
      "default": null,
      "description": "A point within this distance of the body counts as within tolerance, in mm: 0.0001 to\n1000 (default 0.1).",
      "maximum": 1000.0,
      "minimum": 0.0001,
      "type": [
        "number",
        "null"
      ]
    },
    "worst": {
      "default": null,
      "description": "How many of the farthest points to list in `worst`: 0 to 1000 (default 10).",
      "maximum": 1000.0,
      "minimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "body"
  ],
  "title": "PointCloudDeviationParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`pointcloud.deviation\` returns. The statistics cover the measured points only, each point counted once (not weighted by area). Each is \`null\` when no point was measured, never 0.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` body_tolerance_mm ` | ` number ` | Yes | The body's own tolerance (mm): the kernel solves each distance on the exact geometry, and a point within this distance of a face counts as on it. | format: ` "double" ` |
| ` faces ` | ` array \| null ` | Yes | The faces measured against, or \`null\` for every face. |  |
| ` failed ` | ` integer ` | Yes | How many of them could not be measured: \`sampled\` = \`measured\` + \`failed\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` failures ` | ` array ` of ([` DeviationFailure `](#output-json-schema-type-deviationfailure)) | Yes | The first points that could not be measured (at most 100), with the reason. |  |
| ` inside ` | ` integer \| null ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` max_abs_mm ` | ` number \| null ` | Yes | The largest distance without its sign among the measured points (mm). It is a sampled maximum: a point missing from the scan or skipped by sampling may lie farther. | format: ` "double" ` |
| ` mean_abs_mm ` | ` number \| null ` | Yes | The mean of the distances without their sign (mm). | format: ` "double" ` |
| ` mean_signed_mm ` | ` number \| null ` | Yes | The mean of the signed distances (mm), or \`null\` when unsigned. | format: ` "double" ` |
| ` measured ` | ` integer ` | Yes | How many of them were measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` on_boundary ` | ` integer \| null ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` outside ` | ` integer \| null ` | Yes | With a signed result: how many measured points lie outside the material, inside it and on its boundary. \`null\` when unsigned. | minimum: ` 0 `; format: ` "uint" ` |
| ` rms_mm ` | ` number \| null ` | Yes | The root mean square of the distances (mm). | format: ` "double" ` |
| ` sample_step ` | ` integer ` | Yes | Every n-th point was taken: 1 when every point was. | minimum: ` 0 `; format: ` "uint" ` |
| ` sampled ` | ` integer ` | Yes | How many points were taken to measure. | minimum: ` 0 `; format: ` "uint" ` |
| ` sign_convention ` | ` string \| null ` | Yes | What the sign means, or \`null\` for unsigned distances. |  |
| ` signed ` | ` boolean ` | Yes | Whether the distances carry a sign. |  |
| ` tolerance_mm ` | ` number ` | Yes | The tolerance used (mm). | format: ` "double" ` |
| ` warnings ` | ` array ` of (` string `) | Yes | What makes the result less certain or less complete. |  |
| ` within_tolerance ` | ` integer ` | Yes | How many measured points lie within \`tolerance\_mm\` of the body. | minimum: ` 0 `; format: ` "uint" ` |
| ` within_tolerance_fraction ` | ` number \| null ` | Yes | \`within\_tolerance\` / \`measured\`. | format: ` "double" ` |
| ` worst ` | ` array ` of ([` DeviationPoint `](#output-json-schema-type-deviationpoint)) | Yes | The farthest measured points, farthest first. |  |
| ` distances ` | ` array \| null ` | No | With \`per\_point\`: one distance per sampled point, in order (mm, signed as \`signed\` says), \`null\` for a point that could not be measured. Otherwise absent. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` left_out ` | ` integer \| null ` | No | With shown\_only, points excluded before sampling, regardless of max\_samples. | minimum: ` 0 `; format: ` "uint" ` |
| ` left_out_by ` | ` array \| null ` | No | With shown\_only, active point filter names or visibility if the cloud or its folder is hidden. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` sample_indices ` | ` array \| null ` | No | Source point indices in distances order with shown\_only and per\_point. |  |


### Structure: ` distances `

- ` Array item ` — ` number \| null `: format: ` "double" `

### Structure: ` faces `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` failures `

- ` Array item ` — [` DeviationFailure `](#output-json-schema-type-deviationfailure)

### Structure: ` left_out_by `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sample_indices `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Structure: ` worst `

- ` Array item ` — [` DeviationPoint `](#output-json-schema-type-deviationpoint)

### Referenced types

#### Output JSON Schema type DeviationFailure

` object `

A point that could not be measured.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes | The point index in the cloud or vertex index in the placed mesh body. | minimum: ` 0 `; format: ` "uint" ` |
| ` reason ` | ` string ` | Yes | Why the point has no distance. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DeviationPoint

` object `

One measured point.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closest ` | ` array ` of (` number `) | Yes | The closest point on the body's faces (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` distance_mm ` | ` number ` | Yes | The distance from \`point\` to \`closest\` (mm), with the sign of \`sign\_convention\` when the result is signed. | format: ` "double" ` |
| ` index ` | ` integer ` | Yes | The point index in the cloud or vertex index in the placed mesh body. | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | ` array ` of (` number `) | Yes | The point in the design (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DeviationFailure": {
      "description": "A point that could not be measured.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "The point index in the cloud or vertex index in the placed mesh body.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "reason": {
          "description": "Why the point has no distance.",
          "type": "string"
        }
      },
      "required": [
        "index",
        "reason"
      ],
      "type": "object"
    },
    "DeviationPoint": {
      "description": "One measured point.",
      "properties": {
        "closest": {
          "description": "The closest point on the body's faces (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "distance_mm": {
          "description": "The distance from `point` to `closest` (mm), with the sign of `sign_convention` when the\nresult is signed.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "The point index in the cloud or vertex index in the placed mesh body.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "point": {
          "description": "The point in the design (mm).",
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
        "index",
        "point",
        "closest",
        "distance_mm"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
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
  ],
  "description": "What `pointcloud.deviation` returns. The statistics cover the measured points only, each\npoint counted once (not weighted by area). Each is `null` when no point was measured, never 0.",
  "properties": {
    "body": {
      "description": "The body, by name.",
      "type": "string"
    },
    "body_tolerance_mm": {
      "description": "The body's own tolerance (mm): the kernel solves each distance on the exact geometry,\nand a point within this distance of a face counts as on it.",
      "format": "double",
      "type": "number"
    },
    "distances": {
      "description": "With `per_point`: one distance per sampled point, in order (mm, signed as `signed` says),\n`null` for a point that could not be measured. Otherwise absent.",
      "items": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "type": [
        "array",
        "null"
      ]
    },
    "faces": {
      "description": "The faces measured against, or `null` for every face.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "failed": {
      "description": "How many of them could not be measured: `sampled` = `measured` + `failed`.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "failures": {
      "description": "The first points that could not be measured (at most 100), with the reason.",
      "items": {
        "$ref": "#/$defs/DeviationFailure"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "inside": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "left_out": {
      "description": "With shown_only, points excluded before sampling, regardless of max_samples.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "left_out_by": {
      "description": "With shown_only, active point filter names or visibility if the cloud or its folder is hidden.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "max_abs_mm": {
      "description": "The largest distance without its sign among the measured points (mm). It is a sampled\nmaximum: a point missing from the scan or skipped by sampling may lie farther.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "mean_abs_mm": {
      "description": "The mean of the distances without their sign (mm).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "mean_signed_mm": {
      "description": "The mean of the signed distances (mm), or `null` when unsigned.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "measured": {
      "description": "How many of them were measured.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "on_boundary": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "outside": {
      "description": "With a signed result: how many measured points lie outside the material, inside it and on\nits boundary. `null` when unsigned.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "rms_mm": {
      "description": "The root mean square of the distances (mm).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "sample_indices": {
      "description": "Source point indices in distances order with shown_only and per_point.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "sample_step": {
      "description": "Every n-th point was taken: 1 when every point was.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sampled": {
      "description": "How many points were taken to measure.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sign_convention": {
      "description": "What the sign means, or `null` for unsigned distances.",
      "type": [
        "string",
        "null"
      ]
    },
    "signed": {
      "description": "Whether the distances carry a sign.",
      "type": "boolean"
    },
    "tolerance_mm": {
      "description": "The tolerance used (mm).",
      "format": "double",
      "type": "number"
    },
    "warnings": {
      "description": "What makes the result less certain or less complete.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "within_tolerance": {
      "description": "How many measured points lie within `tolerance_mm` of the body.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "within_tolerance_fraction": {
      "description": "`within_tolerance` / `measured`.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "worst": {
      "description": "The farthest measured points, farthest first.",
      "items": {
        "$ref": "#/$defs/DeviationPoint"
      },
      "type": "array"
    }
  },
  "required": [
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
  ],
  "title": "PointCloudDeviationResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
cloud: id or name OR mesh: placed mesh body name (give exactly one); body: CAD body name; shown_only?: bool (cloud only, default false); faces?: [face index] (default every face; a face set is always unsigned); tolerance?: mm (0.0001 to 1000, default 0.1); max_samples? (1 to 2000000, default 100000: a larger scan is sampled at every n-th point); signed?: bool (positive outside the material, negative inside, zero on the boundary; default true for a body that encloses a volume measured on all its faces, refused for any other); worst? (0 to 1000, default 10); per_point?: bool → cloud and cloud_points or mesh and mesh_vertices, body, faces, signed, sign_convention, tolerance_mm, sample_step, sampled, measured, failed, left_out?, left_out_by?, sample_indices?, mean_abs_mm, mean_signed_mm, rms_mm, max_abs_mm, within_tolerance, within_tolerance_fraction, outside, inside, on_boundary, worst: [{index, point, closest, distance_mm}], failures: [{index, reason}], distances (with per_point), body_tolerance_mm, point_precision_mm (cloud only), warnings. Each sample measures one cloud point or shared mesh vertex in index order against the exact faces, edges and vertices of the body. Both inputs keep their current placements. Statistics count each measured point once and are null when no point was measured. The sampled maximum says nothing about unscanned areas
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "compare",
  "id": "pointcloud.deviation",
  "label": "Point Cloud Deviation",
  "panel": "",
  "params": "cloud: id or name OR mesh: placed mesh body name (give exactly one); body: CAD body name; shown_only?: bool (cloud only, default false); faces?: [face index] (default every face; a face set is always unsigned); tolerance?: mm (0.0001 to 1000, default 0.1); max_samples? (1 to 2000000, default 100000: a larger scan is sampled at every n-th point); signed?: bool (positive outside the material, negative inside, zero on the boundary; default true for a body that encloses a volume measured on all its faces, refused for any other); worst? (0 to 1000, default 10); per_point?: bool → cloud and cloud_points or mesh and mesh_vertices, body, faces, signed, sign_convention, tolerance_mm, sample_step, sampled, measured, failed, left_out?, left_out_by?, sample_indices?, mean_abs_mm, mean_signed_mm, rms_mm, max_abs_mm, within_tolerance, within_tolerance_fraction, outside, inside, on_boundary, worst: [{index, point, closest, distance_mm}], failures: [{index, reason}], distances (with per_point), body_tolerance_mm, point_precision_mm (cloud only), warnings. Each sample measures one cloud point or shared mesh vertex in index order against the exact faces, edges and vertices of the body. Both inputs keep their current placements. Statistics count each measured point once and are null when no point was measured. The sampled maximum says nothing about unscanned areas",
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
| 0.76.0 | metadata changed | input: modified, output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified, output: modified |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
