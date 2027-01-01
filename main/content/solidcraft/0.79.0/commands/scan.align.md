{
  "referenceBackend": "solidcraft",
  "referenceCategory": "scan",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "scan.align",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/scan.align.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/scan.align.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/scan.align.json)

## Input JSON Schema

Align a point cloud or mesh occurrence(s) by defining a 3-2-1 source datum frame (primary plane, in-plane secondary direction, and projected origin) and mapping it rigidly (\`det = +1\`) onto the model origin frame or an explicit target frame. Pass \`preview: true\` to compute the fit residuals, source/target frames, and rigid transform without modifying the document.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | ` not specified ` | Yes | Secondary direction (projected into the primary plane): - \`\{"from": \[x,y,z\], "to": \[x,y,z\]\}\` (two distinct points), - \`\{"vector": \[x,y,z\]\}\` (explicit non-zero vector), - \`\{"edge": \[x,y,z\]\}\` (a point on a straight model edge; curved edges are rejected), or - an axis name (\`"X"\`, \`"Y"\`, \`"Z"\`, \`"-X"\`, \`"-Y"\`, \`"-Z"\`, or a construction axis name). |  |
| ` origin ` | ` not specified ` | Yes | Explicit source frame origin \`\[x, y, z\]\` (or \`"origin"\` for \`\[0, 0, 0\]\`), or \`\{"points": \[\[x,y,z\], ...\]\}\` for the average of several points (points spread evenly round a hole or a ring give its middle), projected orthogonally onto the primary plane. |  |
| ` plane ` | ` not specified ` | Yes | Primary plane on the scan: - \`\{"points": \[\[x,y,z\], ...\]\}\` (at least 3 noncollinear sample points for least-squares fit), - a plane name (\`"XY"\`, \`"XZ"\`, \`"YZ"\`, or a construction plane name), - \`\{"origin": \[x,y,z\], "normal": \[x,y,z\]\}\`, or - \`\{"face": \[x,y,z\]\}\` (a point on a planar face). |  |
| ` capture ` | ` boolean \| null ` | No | For occurrence targets: \`true\` (default) captures the new placement in one undo step; \`false\` stores it as a pending move (like \`occurrence.align\`). | default: ` null ` |
| ` cloud ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | Point cloud to align, by id or name. Give \`cloud\` or occurrence target keys, not both. |  |
| ` flip_direction ` | ` boolean \| null ` | No | Reverse the projected in-plane direction (\`X\`) while keeping a right-handed frame (\`det = +1\`). | default: ` null ` |
| ` flip_normal ` | ` boolean \| null ` | No | Reverse the primary plane normal (\`Z\`) while keeping a right-handed frame (\`det = +1\`). | default: ` null ` |
| ` move_grounded ` | ` boolean \| null ` | No | For occurrence targets: allow aligning grounded occurrences. Default: \`false\`. | default: ` null ` |
| ` occurrence ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | Single occurrence to align, by id or name. |  |
| ` occurrences ` | ` not specified ` | No | One or more occurrences to align, by id or name (1..64). | default: ` null ` |
| ` path ` | ` array \| null ` | No | Single occurrence path \`\[parent\_id, ..., occurrence\_id\]\` (1..64 ids). | default: ` null ` |
| ` paths ` | ` array \| null ` | No | One or more occurrence paths \`\[\[ids...\], ...\]\` (1..64 paths). | default: ` null ` |
| ` preview ` | ` boolean \| null ` | No | \`true\` computes fit statistics and placement without changing the document. Default: \`false\`. | default: ` null ` |
| ` target ` | ` not specified ` | No | Target frame to align onto. Default: world origin frame (\`XY\` plane, \`+X\` direction, \`\[0, 0, 0\]\` origin). Accepts \`"world"\`, \`"XY"\|"XZ"\|"YZ"\`, a construction plane name, or \`\{"origin": \[x,y,z\], "x\_axis": \[x,y,z\], "z\_axis": \[x,y,z\]\}\`. | default: ` null ` |
| ` tolerance ` | ` number \| null ` | No | Planarity and degeneracy tolerance in mm. Default: \`1e-6\`. | default: ` null `; format: ` "double" ` |


### Structure: ` cloud `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

### Structure: ` occurrence `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

### Structure: ` path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` paths `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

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
  "description": "Align a point cloud or mesh occurrence(s) by defining a 3-2-1 source datum frame (primary\nplane, in-plane secondary direction, and projected origin) and mapping it rigidly (`det = +1`)\nonto the model origin frame or an explicit target frame.\n\nPass `preview: true` to compute the fit residuals, source/target frames, and rigid transform\nwithout modifying the document.",
  "properties": {
    "capture": {
      "default": null,
      "description": "For occurrence targets: `true` (default) captures the new placement in one undo step;\n`false` stores it as a pending move (like `occurrence.align`).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "cloud": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "type": "null"
        }
      ],
      "description": "Point cloud to align, by id or name. Give `cloud` or occurrence target keys, not both."
    },
    "direction": {
      "description": "Secondary direction (projected into the primary plane):\n- `{\"from\": [x,y,z], \"to\": [x,y,z]}` (two distinct points),\n- `{\"vector\": [x,y,z]}` (explicit non-zero vector),\n- `{\"edge\": [x,y,z]}` (a point on a straight model edge; curved edges are rejected), or\n- an axis name (`\"X\"`, `\"Y\"`, `\"Z\"`, `\"-X\"`, `\"-Y\"`, `\"-Z\"`, or a construction axis name)."
    },
    "flip_direction": {
      "default": null,
      "description": "Reverse the projected in-plane direction (`X`) while keeping a right-handed frame (`det = +1`).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "flip_normal": {
      "default": null,
      "description": "Reverse the primary plane normal (`Z`) while keeping a right-handed frame (`det = +1`).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "move_grounded": {
      "default": null,
      "description": "For occurrence targets: allow aligning grounded occurrences. Default: `false`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "occurrence": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "type": "null"
        }
      ],
      "description": "Single occurrence to align, by id or name."
    },
    "occurrences": {
      "default": null,
      "description": "One or more occurrences to align, by id or name (1..64)."
    },
    "origin": {
      "description": "Explicit source frame origin `[x, y, z]` (or `\"origin\"` for `[0, 0, 0]`), or\n`{\"points\": [[x,y,z], ...]}` for the average of several points (points spread evenly\nround a hole or a ring give its middle), projected orthogonally onto the primary plane."
    },
    "path": {
      "default": null,
      "description": "Single occurrence path `[parent_id, ..., occurrence_id]` (1..64 ids).",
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
    "paths": {
      "default": null,
      "description": "One or more occurrence paths `[[ids...], ...]` (1..64 paths).",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "plane": {
      "description": "Primary plane on the scan:\n- `{\"points\": [[x,y,z], ...]}` (at least 3 noncollinear sample points for least-squares fit),\n- a plane name (`\"XY\"`, `\"XZ\"`, `\"YZ\"`, or a construction plane name),\n- `{\"origin\": [x,y,z], \"normal\": [x,y,z]}`, or\n- `{\"face\": [x,y,z]}` (a point on a planar face)."
    },
    "preview": {
      "default": null,
      "description": "`true` computes fit statistics and placement without changing the document. Default: `false`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "target": {
      "default": null,
      "description": "Target frame to align onto. Default: world origin frame (`XY` plane, `+X` direction,\n`[0, 0, 0]` origin). Accepts `\"world\"`, `\"XY\"|\"XZ\"|\"YZ\"`, a construction plane name, or\n`{\"origin\": [x,y,z], \"x_axis\": [x,y,z], \"z_axis\": [x,y,z]}`."
    },
    "tolerance": {
      "default": null,
      "description": "Planarity and degeneracy tolerance in mm. Default: `1e-6`.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "plane",
    "direction",
    "origin"
  ],
  "title": "ScanAlignParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`scan.align\` returns (for both \`preview: true\` and applied alignment).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` determinant ` | ` number ` | Yes | Determinant of the 3×3 rotation matrix (guaranteed \`+1.0\` within tolerance). | format: ` "double" ` |
| ` moved_names ` | ` array ` of (` string `) | Yes | Human-readable names of everything that moved (or will move in preview). |  |
| ` origin ` | [` ScanOriginInfo `](#output-json-schema-type-scanorigininfo) | Yes | Raw and projected source origin in mm. |  |
| ` orthogonality_error ` | ` number ` | Yes | Maximum absolute entry of \`RᵀR − I\`. | format: ` "double" ` |
| ` plane ` | [` ScanPlaneFitInfo `](#output-json-schema-type-scanplanefitinfo) | Yes | Primary plane fit and unsigned residuals in mm. |  |
| ` preview ` | ` boolean ` | Yes | Whether this call only previewed without modifying the document. |  |
| ` source_frame ` | [` ScanFrameInfo `](#output-json-schema-type-scanframeinfo) | Yes | Resolved right-handed source frame. |  |
| ` target_frame ` | [` ScanFrameInfo `](#output-json-schema-type-scanframeinfo) | Yes | Resolved right-handed target frame. |  |
| ` target_kind ` | ` string ` | Yes | Target kind: \`"cloud"\` or \`"occurrences"\`. |  |
| ` world_matrix ` | ` array ` of (` number `) | Yes | World-space proper rigid delta as 16 row-major numbers. |  |
| ` world_transform ` | ` array ` of (` array ` of (` number `)) | Yes | World-space proper rigid delta (column-major 4×4 \`m\[col\]\[row\]\`, matching \`solidcraft\_doc::Mat\`). | minItems: ` 4 `; maxItems: ` 4 ` |
| ` cloud ` | ` integer \| null ` | No | Aligned point cloud id, when \`target\_kind == "cloud"\`. | minimum: ` 0 `; format: ` "uint64" ` |
| ` composed_matrix ` | ` array \| null ` | No | For point clouds: the final composed placement matrix (16 row-major numbers). |  |
| ` composed_transform ` | ` array \| null ` | No | For point clouds: the final composed placement (column-major 4×4 \`m\[col\]\[row\]\`). | minItems: ` 4 `; maxItems: ` 4 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` occurrences ` | ` array ` of (` integer `) | No | Aligned occurrence ids, when \`target\_kind == "occurrences"\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` paths ` | ` array ` of (` array ` of (` integer `)) | No | Aligned occurrence paths, when \`target\_kind == "occurrences"\`. |  |
| ` pending ` | ` boolean \| null ` | No | For occurrence targets: whether the move was left pending (\`capture: false\`). |  |
| ` shared ` | ` array ` of (` array ` of (` integer `)) | No | Shared child occurrence paths that also move in other instances of their parent component. |  |


### Structure: ` composed_matrix `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` composed_transform `

- ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` moved_names `

- ` Array item ` — ` string `

### Structure: ` occurrences `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` paths `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` shared `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` world_matrix `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` world_transform `

- ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
    - ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type ScanFrameInfo

` object `

Right-handed orthonormal 3D frame (\`x × y = z\`, \`det = +1\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` array ` of (` number `) | Yes | Frame origin, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x_axis ` | ` array ` of (` number `) | Yes | Unit X axis. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y_axis ` | ` array ` of (` number `) | Yes | Unit Y axis (\`z\_axis × x\_axis\`). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` z_axis ` | ` array ` of (` number `) | Yes | Unit Z axis (plane normal). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ScanOriginInfo

` object `

Explicit source origin and its orthogonal projection onto the primary plane (in mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` off_plane_distance_mm ` | ` number ` | Yes | Unsigned distance from \`raw\_origin\` to the primary plane, in mm. | format: ` "double" ` |
| ` projected_origin ` | ` array ` of (` number `) | Yes | Orthogonal projection onto the primary plane, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` raw_origin ` | ` array ` of (` number `) | Yes | Original picked/supplied origin point, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ScanPlaneFitInfo

` object `

Primary plane fit and unsigned residual statistics (in mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` is_planar ` | ` boolean ` | Yes | Whether \`max\_abs\_residual\_mm \<= tolerance\`. |  |
| ` max_abs_residual_mm ` | ` number ` | Yes | Maximum absolute point-to-plane distance, in mm. | format: ` "double" ` |
| ` normal ` | ` array ` of (` number `) | Yes | Unit plane normal (before optional \`flip\_normal\`). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes | Point on the plane (centroid of samples for fitted planes), in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` rms_residual_mm ` | ` number ` | Yes | Root-mean-square of unsigned point-to-plane distances, in mm. | format: ` "double" ` |
| ` sample_count ` | ` integer ` | Yes | Number of sample points (\`0\` for an existing explicit plane). | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ScanFrameInfo": {
      "description": "Right-handed orthonormal 3D frame (`x × y = z`, `det = +1`).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "origin": {
          "description": "Frame origin, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "x_axis": {
          "description": "Unit X axis.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "y_axis": {
          "description": "Unit Y axis (`z_axis × x_axis`).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "z_axis": {
          "description": "Unit Z axis (plane normal).",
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
        "x_axis",
        "y_axis",
        "z_axis"
      ],
      "type": "object"
    },
    "ScanOriginInfo": {
      "description": "Explicit source origin and its orthogonal projection onto the primary plane (in mm).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "off_plane_distance_mm": {
          "description": "Unsigned distance from `raw_origin` to the primary plane, in mm.",
          "format": "double",
          "type": "number"
        },
        "projected_origin": {
          "description": "Orthogonal projection onto the primary plane, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "raw_origin": {
          "description": "Original picked/supplied origin point, in mm.",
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
        "raw_origin",
        "projected_origin",
        "off_plane_distance_mm"
      ],
      "type": "object"
    },
    "ScanPlaneFitInfo": {
      "description": "Primary plane fit and unsigned residual statistics (in mm).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "is_planar": {
          "description": "Whether `max_abs_residual_mm <= tolerance`.",
          "type": "boolean"
        },
        "max_abs_residual_mm": {
          "description": "Maximum absolute point-to-plane distance, in mm.",
          "format": "double",
          "type": "number"
        },
        "normal": {
          "description": "Unit plane normal (before optional `flip_normal`).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "origin": {
          "description": "Point on the plane (centroid of samples for fitted planes), in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "rms_residual_mm": {
          "description": "Root-mean-square of unsigned point-to-plane distances, in mm.",
          "format": "double",
          "type": "number"
        },
        "sample_count": {
          "description": "Number of sample points (`0` for an existing explicit plane).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "origin",
        "normal",
        "sample_count",
        "rms_residual_mm",
        "max_abs_residual_mm",
        "is_planar"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `scan.align` returns (for both `preview: true` and applied alignment).",
  "properties": {
    "cloud": {
      "description": "Aligned point cloud id, when `target_kind == \"cloud\"`.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "composed_matrix": {
      "description": "For point clouds: the final composed placement matrix (16 row-major numbers).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "composed_transform": {
      "description": "For point clouds: the final composed placement (column-major 4×4 `m[col][row]`).",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": [
        "array",
        "null"
      ]
    },
    "determinant": {
      "description": "Determinant of the 3×3 rotation matrix (guaranteed `+1.0` within tolerance).",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "moved_names": {
      "description": "Human-readable names of everything that moved (or will move in preview).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "occurrences": {
      "description": "Aligned occurrence ids, when `target_kind == \"occurrences\"`.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "origin": {
      "$ref": "#/$defs/ScanOriginInfo",
      "description": "Raw and projected source origin in mm."
    },
    "orthogonality_error": {
      "description": "Maximum absolute entry of `RᵀR − I`.",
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
    "paths": {
      "description": "Aligned occurrence paths, when `target_kind == \"occurrences\"`.",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": "array"
    },
    "pending": {
      "description": "For occurrence targets: whether the move was left pending (`capture: false`).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "plane": {
      "$ref": "#/$defs/ScanPlaneFitInfo",
      "description": "Primary plane fit and unsigned residuals in mm."
    },
    "preview": {
      "description": "Whether this call only previewed without modifying the document.",
      "type": "boolean"
    },
    "shared": {
      "description": "Shared child occurrence paths that also move in other instances of their parent component.",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": "array"
    },
    "source_frame": {
      "$ref": "#/$defs/ScanFrameInfo",
      "description": "Resolved right-handed source frame."
    },
    "target_frame": {
      "$ref": "#/$defs/ScanFrameInfo",
      "description": "Resolved right-handed target frame."
    },
    "target_kind": {
      "description": "Target kind: `\"cloud\"` or `\"occurrences\"`.",
      "type": "string"
    },
    "world_matrix": {
      "description": "World-space proper rigid delta as 16 row-major numbers.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": "array"
    },
    "world_transform": {
      "description": "World-space proper rigid delta (column-major 4×4 `m[col][row]`, matching `solidcraft_doc::Mat`).",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": "array"
    }
  },
  "required": [
    "preview",
    "target_kind",
    "moved_names",
    "plane",
    "origin",
    "source_frame",
    "target_frame",
    "world_transform",
    "world_matrix",
    "determinant",
    "orthogonality_error"
  ],
  "title": "ScanAlignResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
cloud?: point cloud id or name | occurrence?/occurrences?/path?/paths?: mesh occurrence(s) to align (give cloud or occurrences, not both); plane: {points: [[x,y,z], ...]} (>= 3 noncollinear samples) | XY|XZ|YZ | construction plane name | {origin, normal} | {face: [x,y,z]}; direction: {from: [x,y,z], to: [x,y,z]} | {vector: [x,y,z]} | X|Y|Z|-X|-Y|-Z | construction axis name or id (projected into primary plane); origin: [x,y,z] | "origin" | {points: [[x,y,z], ...]} (the average of the points; points spread evenly round a hole or ring give its middle) (projected onto primary plane); target?: "world" (default) | XY|XZ|YZ | construction plane name | {origin, x_axis, z_axis}; flip_normal?: bool; flip_direction?: bool; tolerance?: mm (default 1e-6); preview?: bool (compute fit residuals and transform without modifying the document); capture?: bool (occurrences, default true); move_grounded?: bool (occurrences, default false) → preview, target_kind, moved_names, plane (rms_residual_mm, max_abs_residual_mm, is_planar), origin (raw_origin, projected_origin, off_plane_distance_mm), source_frame, target_frame, world_transform, world_matrix, determinant, orthogonality_error
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "align",
  "id": "scan.align",
  "label": "Align Scan",
  "panel": "MODIFY",
  "params": "cloud?: point cloud id or name | occurrence?/occurrences?/path?/paths?: mesh occurrence(s) to align (give cloud or occurrences, not both); plane: {points: [[x,y,z], ...]} (>= 3 noncollinear samples) | XY|XZ|YZ | construction plane name | {origin, normal} | {face: [x,y,z]}; direction: {from: [x,y,z], to: [x,y,z]} | {vector: [x,y,z]} | X|Y|Z|-X|-Y|-Z | construction axis name or id (projected into primary plane); origin: [x,y,z] | \"origin\" | {points: [[x,y,z], ...]} (the average of the points; points spread evenly round a hole or ring give its middle) (projected onto primary plane); target?: \"world\" (default) | XY|XZ|YZ | construction plane name | {origin, x_axis, z_axis}; flip_normal?: bool; flip_direction?: bool; tolerance?: mm (default 1e-6); preview?: bool (compute fit residuals and transform without modifying the document); capture?: bool (occurrences, default true); move_grounded?: bool (occurrences, default false) → preview, target_kind, moved_names, plane (rms_residual_mm, max_abs_residual_mm, is_planar), origin (raw_origin, projected_origin, off_plane_distance_mm), source_frame, target_frame, world_transform, world_matrix, determinant, orthogonality_error",
  "ribbon": [
    {
      "group": "Arrange",
      "in_menu": true,
      "label": "Align Scan",
      "tab": "Model"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | metadata changed | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
