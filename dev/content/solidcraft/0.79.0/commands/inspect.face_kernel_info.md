{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.face_kernel_info",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.face_kernel_info.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.face_kernel_info.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.face_kernel_info.json)

## Input JSON Schema

What the kernel holds for one face (\`inspect.face\_kernel\_info\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` face ` | ` integer ` | Yes | The face's zero-based index, in \`model.faces\` order. | minimum: ` 0 `; format: ` "uint" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What the kernel holds for one face (`inspect.face_kernel_info`).",
  "properties": {
    "body": {
      "description": "The body, by name.",
      "type": "string"
    },
    "face": {
      "description": "The face's zero-based index, in `model.faces` order.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "body",
    "face"
  ],
  "title": "FaceKernelInfoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.face\_kernel\_info\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area ` | ` number \| null ` | Yes | Its area (mm²); \`null\` when it could not be measured. | format: ` "double" ` |
| ` body ` | ` string ` | Yes |  |  |
| ` body_built_by ` | [` KernelFeatureTime `](#output-json-schema-type-kernelfeaturetime) \| ` null ` | Yes | The feature that last built the body. |  |
| ` domain ` | ` array \| null ` | Yes | The modelled rectangle in its (u, v): \`\[\[u0, u1\], \[v0, v1\]\]\`. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` edge_curves ` | ` array ` of ([` KernelEdgeCurves `](#output-json-schema-type-kerneledgecurves)) | Yes | How many of its edges lie on each kind of curve. |  |
| ` edges ` | ` integer ` | Yes | Distinct edges of its loops. | minimum: ` 0 `; format: ` "uint" ` |
| ` exact ` | ` boolean ` | Yes | Whether the name follows the face's exact history. |  |
| ` face ` | ` integer ` | Yes | The face's index. | minimum: ` 0 `; format: ` "uint" ` |
| ` forward ` | ` boolean \| null ` | Yes | Whether its normal in its shell runs with the surface's natural normal; \`null\` when no shell uses it or the kernel does not say. |  |
| ` kind ` | [` KernelFaceKind `](#output-json-schema-type-kernelfacekind) | Yes | The surface label the kernel stores it on. |  |
| ` loops ` | ` integer ` | Yes | Its loops: one outer, the rest inner. | minimum: ` 0 `; format: ` "uint" ` |
| ` made_by ` | [` KernelFeatureTime `](#output-json-schema-type-kernelfeaturetime) \| ` null ` | Yes | The feature that made the face, read from its name (\`F\<id\>:…\`); \`null\` when the name does not say. The kernel keeps no time per face: \`ms\` is the whole feature's. |  |
| ` name ` | ` string \| null ` | Yes | Its persistent name; \`null\` when it has none. |  |
| ` nurbs_form ` | ` boolean ` | Yes | Whether the face is parameterised on a NURBS form kept beside its label. |  |
| ` seam_edges ` | ` integer ` | Yes | Edges its loops run along twice (seams). | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerance ` | ` number \| null ` | Yes | The largest tolerance of its edges and vertices (mm). | format: ` "double" ` |
| ` vertices ` | ` integer ` | Yes | Distinct vertices of its loops. | minimum: ` 0 `; format: ` "uint" ` |
| ` blend ` | [` KernelBlendKind `](#output-json-schema-type-kernelblendkind) \| ` null ` | No | For a \`blend\` face: the definition it is held by. |  |
| ` cone ` | [` FaceCone `](#output-json-schema-type-facecone) \| ` null ` | No | For a conical face: its apex, axis and half-angle. |  |
| ` cylinder ` | [` FaceCylinder `](#output-json-schema-type-facecylinder) \| ` null ` | No | For a cylindrical face: its axis and radius. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` net ` | [` KernelSplineNet `](#output-json-schema-type-kernelsplinenet) \| ` null ` | No | The spline net its (u, v) are on, when that is a spline. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` profile ` | [` KernelCurveKind `](#output-json-schema-type-kernelcurvekind) \| ` null ` | No | For a \`revolution\` face: its profile's curve. |  |
| ` sphere ` | [` FaceSphere `](#output-json-schema-type-facesphere) \| ` null ` | No | For a spherical face: its centre and radius. |  |
| ` torus ` | [` FaceTorus `](#output-json-schema-type-facetorus) \| ` null ` | No | For a toroidal face: its centre, axis and radii. |  |


### Structure: ` blend `

- ` anyOf 1 ` — [` KernelBlendKind `](#output-json-schema-type-kernelblendkind)
- ` anyOf 2 ` — ` null `

### Structure: ` body_built_by `

- ` anyOf 1 ` — [` KernelFeatureTime `](#output-json-schema-type-kernelfeaturetime)
- ` anyOf 2 ` — ` null `

### Structure: ` cone `

- ` anyOf 1 ` — [` FaceCone `](#output-json-schema-type-facecone)
- ` anyOf 2 ` — ` null `

### Structure: ` cylinder `

- ` anyOf 1 ` — [` FaceCylinder `](#output-json-schema-type-facecylinder)
- ` anyOf 2 ` — ` null `

### Structure: ` domain `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` edge_curves `

- ` Array item ` — [` KernelEdgeCurves `](#output-json-schema-type-kerneledgecurves)

### Structure: ` made_by `

- ` anyOf 1 ` — [` KernelFeatureTime `](#output-json-schema-type-kernelfeaturetime)
- ` anyOf 2 ` — ` null `

### Structure: ` net `

- ` anyOf 1 ` — [` KernelSplineNet `](#output-json-schema-type-kernelsplinenet)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` profile `

- ` anyOf 1 ` — [` KernelCurveKind `](#output-json-schema-type-kernelcurvekind)
- ` anyOf 2 ` — ` null `

### Structure: ` sphere `

- ` anyOf 1 ` — [` FaceSphere `](#output-json-schema-type-facesphere)
- ` anyOf 2 ` — ` null `

### Structure: ` torus `

- ` anyOf 1 ` — [` FaceTorus `](#output-json-schema-type-facetorus)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type FaceCone

` object `

A conical face's apex, axis and half-angle, in the design's world coordinates.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` apex ` | ` array ` of (` number `) | Yes | The apex, where the cone narrows to a point (mm, world coordinates). It may lie off the face, as a frustum's does. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` axis ` | ` array ` of (` number `) | Yes | The axis direction, a unit vector from the apex into the cone (towards its wide end). Its sign is defined: two cones that open the same way have the same axis. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` half_angle_deg ` | ` number ` | Yes | The half-angle between the axis and the cone's side (degrees, more than 0 and less than 90). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FaceCylinder

` object `

A cylindrical face's axis and radius.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis direction, a unit vector. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes | A point on the axis. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number ` | Yes | The radius (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FaceSphere

` object `

A spherical face's centre and radius, in the design's world coordinates.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` array ` of (` number `) | Yes | The sphere's centre (mm, world coordinates). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number ` | Yes | The radius (mm, more than 0). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FaceTorus

` object `

A toroidal face's centre, axis and radii, in the design's world coordinates.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis the ring turns about, a unit vector. Its sign is not defined: compare two tori's axes up to sign (\`\|a · b\|\` near 1). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` center ` | ` array ` of (` number `) | Yes | The centre of the ring (mm, world coordinates). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` major ` | ` number ` | Yes | The major radius: from the axis to the centre of the tube (mm, more than 0). | format: ` "double" ` |
| ` minor ` | ` number ` | Yes | The minor radius: the tube's (mm, more than 0). Usually less than \`major\`; a face held as a tube that reaches the axis can have it larger. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type KernelBlendKind

` string `

The definition a \`blend\` face is held by. enum: ` ["procedural", "exact_round", "offset", "blend_offset"] `


#### Output JSON Schema type KernelCurveKind

` string ` \| ` "intersection" `

The curve label the kernel stores an edge (or a revolved profile) on.

- ` oneOf 1 ` — ` string `: enum: ` ["line", "circle", "ellipse", "polyline", "spline", "nurbs"] `
- ` oneOf 2 ` — ` "intersection" `: The intersection of two surfaces, traced.

#### Output JSON Schema type KernelEdgeCurves

` object `

How many of a face's edges lie on one kind of curve.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` curve ` | [` KernelCurveKind `](#output-json-schema-type-kernelcurvekind) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type KernelFaceKind

` string ` \| ` "plane" ` \| ` "plane_through" ` \| ` "ball_patch" ` \| ` "spline" ` \| ` "nurbs" ` \| ` "revolution" ` \| ` "blend" ` \| ` "sweep" ` \| ` "mesh" ` \| ` "other" `

The surface label the kernel stores a face on. A flat face held as a B-spline is a \`spline\`: the label is read, not the face's shape.

- ` oneOf 1 ` — ` string `: enum: ` ["cylinder", "cone", "sphere", "torus"] `
- ` oneOf 2 ` — ` "plane" `: A plane given by a frame.
- ` oneOf 3 ` — ` "plane_through" `: A plane given by three points, as its producer held it.
- ` oneOf 4 ` — ` "ball_patch" `: The rational patch on a sphere where three equal rounds meet.
- ` oneOf 5 ` — ` "spline" `: A non-rational B-spline surface.
- ` oneOf 6 ` — ` "nurbs" `: A rational B-spline (NURBS) surface.
- ` oneOf 7 ` — ` "revolution" `: A profile revolved about an axis and placed.
- ` oneOf 8 ` — ` "blend" `: A blend held by its definition (\`blend\` says which).
- ` oneOf 9 ` — ` "sweep" `: A screw-swept wall (a thread flank, a coil) held by its definition.
- ` oneOf 10 ` — ` "mesh" `: The one face of a mesh body.
- ` oneOf 11 ` — ` "other" `: Anything else the kernel holds.

#### Output JSON Schema type KernelFeatureTime

` object `

A feature of the timeline and how long its last build took.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long its last build took (ms); \`null\` when that is not known: the feature has no result, or the design was opened from a file that keeps no times (all but a model cache too large to hold every state) and the feature was not built since. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | Its name in the timeline. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type KernelSplineNet

` object `

The spline net a face's (u, v) are on.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` degree ` | ` array ` of (` integer `) | Yes | The degree along u and along v. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` knots ` | ` array ` of (` integer `) | Yes | Knots along u and along v, each counted as often as it is repeated. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` points ` | ` array ` of (` integer `) | Yes | Control points along u and along v. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` rational ` | ` boolean ` | Yes | Whether it is rational (NURBS). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FaceCone": {
      "description": "A conical face's apex, axis and half-angle, in the design's world coordinates.",
      "properties": {
        "apex": {
          "description": "The apex, where the cone narrows to a point (mm, world coordinates). It may lie off the\nface, as a frustum's does.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "axis": {
          "description": "The axis direction, a unit vector from the apex into the cone (towards its wide end).\nIts sign is defined: two cones that open the same way have the same axis.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "half_angle_deg": {
          "description": "The half-angle between the axis and the cone's side (degrees, more than 0 and less\nthan 90).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "apex",
        "axis",
        "half_angle_deg"
      ],
      "type": "object"
    },
    "FaceCylinder": {
      "description": "A cylindrical face's axis and radius.",
      "properties": {
        "axis": {
          "description": "The axis direction, a unit vector.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "origin": {
          "description": "A point on the axis.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "radius": {
          "description": "The radius (mm).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "origin",
        "axis",
        "radius"
      ],
      "type": "object"
    },
    "FaceSphere": {
      "description": "A spherical face's centre and radius, in the design's world coordinates.",
      "properties": {
        "center": {
          "description": "The sphere's centre (mm, world coordinates).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "radius": {
          "description": "The radius (mm, more than 0).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "center",
        "radius"
      ],
      "type": "object"
    },
    "FaceTorus": {
      "description": "A toroidal face's centre, axis and radii, in the design's world coordinates.",
      "properties": {
        "axis": {
          "description": "The axis the ring turns about, a unit vector. Its sign is not defined: compare two\ntori's axes up to sign (`|a · b|` near 1).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "center": {
          "description": "The centre of the ring (mm, world coordinates).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "major": {
          "description": "The major radius: from the axis to the centre of the tube (mm, more than 0).",
          "format": "double",
          "type": "number"
        },
        "minor": {
          "description": "The minor radius: the tube's (mm, more than 0). Usually less than `major`; a face held\nas a tube that reaches the axis can have it larger.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "center",
        "axis",
        "major",
        "minor"
      ],
      "type": "object"
    },
    "KernelBlendKind": {
      "description": "The definition a `blend` face is held by.",
      "enum": [
        "procedural",
        "exact_round",
        "offset",
        "blend_offset"
      ],
      "type": "string"
    },
    "KernelCurveKind": {
      "description": "The curve label the kernel stores an edge (or a revolved profile) on.",
      "oneOf": [
        {
          "enum": [
            "line",
            "circle",
            "ellipse",
            "polyline",
            "spline",
            "nurbs"
          ],
          "type": "string"
        },
        {
          "const": "intersection",
          "description": "The intersection of two surfaces, traced.",
          "type": "string"
        }
      ]
    },
    "KernelEdgeCurves": {
      "description": "How many of a face's edges lie on one kind of curve.",
      "properties": {
        "count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "curve": {
          "$ref": "#/$defs/KernelCurveKind"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "curve",
        "count"
      ],
      "type": "object"
    },
    "KernelFaceKind": {
      "description": "The surface label the kernel stores a face on. A flat face held as a B-spline is a `spline`:\nthe label is read, not the face's shape.",
      "oneOf": [
        {
          "enum": [
            "cylinder",
            "cone",
            "sphere",
            "torus"
          ],
          "type": "string"
        },
        {
          "const": "plane",
          "description": "A plane given by a frame.",
          "type": "string"
        },
        {
          "const": "plane_through",
          "description": "A plane given by three points, as its producer held it.",
          "type": "string"
        },
        {
          "const": "ball_patch",
          "description": "The rational patch on a sphere where three equal rounds meet.",
          "type": "string"
        },
        {
          "const": "spline",
          "description": "A non-rational B-spline surface.",
          "type": "string"
        },
        {
          "const": "nurbs",
          "description": "A rational B-spline (NURBS) surface.",
          "type": "string"
        },
        {
          "const": "revolution",
          "description": "A profile revolved about an axis and placed.",
          "type": "string"
        },
        {
          "const": "blend",
          "description": "A blend held by its definition (`blend` says which).",
          "type": "string"
        },
        {
          "const": "sweep",
          "description": "A screw-swept wall (a thread flank, a coil) held by its definition.",
          "type": "string"
        },
        {
          "const": "mesh",
          "description": "The one face of a mesh body.",
          "type": "string"
        },
        {
          "const": "other",
          "description": "Anything else the kernel holds.",
          "type": "string"
        }
      ]
    },
    "KernelFeatureTime": {
      "description": "A feature of the timeline and how long its last build took.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "ms": {
          "description": "How long its last build took (ms); `null` when that is not known: the feature has no result,\nor the design was opened from a file that keeps no times (all but a model cache too large\nto hold every state) and the feature was not built since.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "name": {
          "description": "Its name in the timeline.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "ms"
      ],
      "type": "object"
    },
    "KernelSplineNet": {
      "description": "The spline net a face's (u, v) are on.",
      "properties": {
        "degree": {
          "description": "The degree along u and along v.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "knots": {
          "description": "Knots along u and along v, each counted as often as it is repeated.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "points": {
          "description": "Control points along u and along v.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "rational": {
          "description": "Whether it is rational (NURBS).",
          "type": "boolean"
        }
      },
      "required": [
        "degree",
        "points",
        "knots",
        "rational"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.face_kernel_info` returns.",
  "properties": {
    "area": {
      "description": "Its area (mm²); `null` when it could not be measured.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "blend": {
      "anyOf": [
        {
          "$ref": "#/$defs/KernelBlendKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a `blend` face: the definition it is held by."
    },
    "body": {
      "type": "string"
    },
    "body_built_by": {
      "anyOf": [
        {
          "$ref": "#/$defs/KernelFeatureTime"
        },
        {
          "type": "null"
        }
      ],
      "description": "The feature that last built the body."
    },
    "cone": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceCone"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a conical face: its apex, axis and half-angle."
    },
    "cylinder": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceCylinder"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a cylindrical face: its axis and radius."
    },
    "domain": {
      "description": "The modelled rectangle in its (u, v): `[[u0, u1], [v0, v1]]`.",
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
      "type": [
        "array",
        "null"
      ]
    },
    "edge_curves": {
      "description": "How many of its edges lie on each kind of curve.",
      "items": {
        "$ref": "#/$defs/KernelEdgeCurves"
      },
      "type": "array"
    },
    "edges": {
      "description": "Distinct edges of its loops.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "exact": {
      "description": "Whether the name follows the face's exact history.",
      "type": "boolean"
    },
    "face": {
      "description": "The face's index.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "forward": {
      "description": "Whether its normal in its shell runs with the surface's natural normal; `null` when no\nshell uses it or the kernel does not say.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "kind": {
      "$ref": "#/$defs/KernelFaceKind",
      "description": "The surface label the kernel stores it on."
    },
    "loops": {
      "description": "Its loops: one outer, the rest inner.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "made_by": {
      "anyOf": [
        {
          "$ref": "#/$defs/KernelFeatureTime"
        },
        {
          "type": "null"
        }
      ],
      "description": "The feature that made the face, read from its name (`F<id>:…`); `null` when the name does\nnot say. The kernel keeps no time per face: `ms` is the whole feature's."
    },
    "name": {
      "description": "Its persistent name; `null` when it has none.",
      "type": [
        "string",
        "null"
      ]
    },
    "net": {
      "anyOf": [
        {
          "$ref": "#/$defs/KernelSplineNet"
        },
        {
          "type": "null"
        }
      ],
      "description": "The spline net its (u, v) are on, when that is a spline."
    },
    "nurbs_form": {
      "description": "Whether the face is parameterised on a NURBS form kept beside its label.",
      "type": "boolean"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "profile": {
      "anyOf": [
        {
          "$ref": "#/$defs/KernelCurveKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a `revolution` face: its profile's curve."
    },
    "seam_edges": {
      "description": "Edges its loops run along twice (seams).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sphere": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceSphere"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a spherical face: its centre and radius."
    },
    "tolerance": {
      "description": "The largest tolerance of its edges and vertices (mm).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "torus": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceTorus"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a toroidal face: its centre, axis and radii."
    },
    "vertices": {
      "description": "Distinct vertices of its loops.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "body",
    "face",
    "name",
    "exact",
    "kind",
    "nurbs_form",
    "forward",
    "loops",
    "edges",
    "seam_edges",
    "vertices",
    "edge_curves",
    "domain",
    "tolerance",
    "area",
    "made_by",
    "body_built_by"
  ],
  "title": "FaceKernelInfo",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: name; face: model.faces index → kind (plane|plane_through|cylinder|cone|sphere|ball_patch|torus|spline|nurbs|revolution|blend|sweep|mesh|other: the label the kernel stores), blend?, profile?, nurbs_form, net? ({degree, points, knots, rational}), forward, loops, edges, seam_edges, vertices, edge_curves [{curve, count}], domain, tolerance, area, cylinder?/cone?/sphere?/torus?, made_by and body_built_by ({id, name, ms}: the feature's build time; the kernel keeps none per face)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.face_kernel_info",
  "label": "Face Kernel Info",
  "panel": "",
  "params": "body: name; face: model.faces index → kind (plane|plane_through|cylinder|cone|sphere|ball_patch|torus|spline|nurbs|revolution|blend|sweep|mesh|other: the label the kernel stores), blend?, profile?, nurbs_form, net? ({degree, points, knots, rational}), forward, loops, edges, seam_edges, vertices, edge_curves [{curve, count}], domain, tolerance, area, cylinder?/cone?/sphere?/torus?, made_by and body_built_by ({id, name, ms}: the feature's build time; the kernel keeps none per face)",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
