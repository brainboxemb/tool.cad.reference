{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.inspect.json)

## Input JSON Schema

Read a sketch: its curves, points, constraints, profiles, links and 3D curves, with what is determined and what is not. Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch. Default (also \`null\`): the one being edited. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

A sketch's feature id (a number, never a name) or its name.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchTarget": {
      "anyOf": [
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "A sketch's feature id (a number, never a name) or its name."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read a sketch: its curves, points, constraints, profiles, links and 3D curves, with what is\ndetermined and what is not. Read-only.",
  "properties": {
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch. Default (also `null`): the one being edited."
    }
  },
  "title": "SketchInspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.inspect\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of ([` SketchConstraint `](#output-json-schema-type-sketchconstraint)) | Yes |  |  |
| ` curves ` | ` array ` of ([` SketchCurve `](#output-json-schema-type-sketchcurve)) | Yes |  |  |
| ` dof ` | ` integer ` | Yes | Its remaining degrees of freedom (0: fully constrained). | minimum: ` 0 `; format: ` "uint" ` |
| ` failing ` | ` array ` of (` string `) | Yes | The constraints still violated after a failed solve. |  |
| ` fully_constrained ` | ` boolean ` | Yes |  |  |
| ` id ` | ` integer ` | Yes | The sketch's feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` links ` | ` array ` of (` object `) | Yes | Links to geometry outside the sketch (projections, intersections, includes), as saved. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` planar_dof ` | ` integer ` | Yes | The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608) and its infinite lines' points sliding along them counted (#28843). | minimum: ` 0 `; format: ` "uint" ` |
| ` plane ` | [` SketchPlaneReply `](#output-json-schema-type-sketchplanereply) | Yes | The evaluated plane in its component's coordinates, including resolved face attachments. |  |
| ` points ` | ` array ` of ([` SketchPoint `](#output-json-schema-type-sketchpoint)) | Yes |  |  |
| ` profiles ` | ` array ` of ([` SketchProfile `](#output-json-schema-type-sketchprofile)) | Yes |  |  |
| ` profiles_3d ` | ` array ` of (` object `) | Yes | Planar closed loops the 3D sketch curves take part in, in planes of their own (#741): each has \`index\`, \`area\_mm2\`, \`plane\` (origin and unit normal), \`centroid\`, \`curves\`, \`holes\`; then the closed loops that lie in no plane (#34059), each \`index\`, \`planar: false\`, \`curves\`. |  |
| ` status ` | [` SketchStatus `](#output-json-schema-type-sketchstatus) | Yes |  |  |
| ` visible ` | ` boolean ` | Yes | Whether it is shown. |  |
| ` wire_constraints ` | ` array ` of (` object `) | Yes | The 3D constraints and dimensions, as saved. |  |
| ` wires ` | ` array ` of ([` SketchWire `](#output-json-schema-type-sketchwire)) | Yes | Its 3D curves. |  |
| ` wires_solve ` | ` object \| null ` | Yes | The 3D constraints' solve (#10608): \`\{ok, dof, failing, ...\}\`, or null for a sketch with no drawn 3D curves. Its freedoms are counted in \`dof\`. |  |
| ` world_plane ` | [` SketchPlaneReply `](#output-json-schema-type-sketchplanereply) | Yes | The frame used by \`points\[\].world\`, including pending moves and the active authoring path. Without an explicit authoring path for the sketch's component, uses its first placement. If the placed model has no copy of the sketch, uses the component-local \`plane\`, as the points do. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

- ` Array item ` — [` SketchConstraint `](#output-json-schema-type-sketchconstraint)

### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` curves `

- ` Array item ` — [` SketchCurve `](#output-json-schema-type-sketchcurve)

### Structure: ` failing `

- ` Array item ` — ` string `

### Structure: ` links `

- ` Array item ` — ` object `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` points `

- ` Array item ` — [` SketchPoint `](#output-json-schema-type-sketchpoint)

### Structure: ` profiles `

- ` Array item ` — [` SketchProfile `](#output-json-schema-type-sketchprofile)

### Structure: ` profiles_3d `

- ` Array item ` — ` object `

### Structure: ` wire_constraints `

- ` Array item ` — ` object `

### Structure: ` wires `

- ` Array item ` — [` SketchWire `](#output-json-schema-type-sketchwire)

### Referenced types

#### Output JSON Schema type PointFixedBy

` object `

The expressions that place a point, over the design's parameters.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` x ` | ` string \| null ` | No | The x coordinate's expression; absent when x is a plain number. |  |
| ` y ` | ` string \| null ` | No | The y coordinate's expression; absent when y is a plain number. |  |


#### Output JSON Schema type ProfilePiece

` object `

One trimmed boundary piece of a profile loop, in the loop's direction of travel.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | The sketch curve this piece lies on. |  |
| ` end ` | ` array ` of (` number `) | Yes | End point \`\[x, y\]\` in the sketch's plane (mm). | minItems: ` 2 `; maxItems: ` 2 ` |
| ` params ` | ` array ` of (` number `) | Yes | Normalized parameter range \`\[t\_start, t\_end\]\` on the curve: lines, arcs and conics run in \`\[0.0, 1.0\]\` along the curve's stored direction; circles start at angle \`0\` (\`center + \[radius, 0\]\`) and run counter-clockwise to \`1.0\`; ellipses and multi-span splines use \`(segment + u) / segment\_count\`; free-form curves without exact spans use arc-length fraction in \`\[0.0, 1.0\]\`. A piece crossing the seam of a closed curve continues past \`1.0\`; \`t\_start \> t\_end\` means the loop traverses the curve backwards. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` start ` | ` array ` of (` number `) | Yes | Start point \`\[x, y\]\` in the sketch's plane (mm). | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SketchConstraint

` object `

A constraint or dimension: its id, its kind's name and the kind's own fields (\`type\`, then the points and curves it ties, a value…), as saved.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The kind in short, such as \`Horizontal\`. |  |
| ` expression ` | ` string \| null ` | No | With \`param\`: the parameter's expression; \`null\` when the design has no such parameter. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param ` | ` string \| null ` | No | For a dimension: the parameter that drives it. |  |


#### Output JSON Schema type SketchCurve

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

A curve of a sketch: its id, what it is and how it is held.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` construction ` | ` boolean ` | Yes |  |  |
| ` fixed ` | ` boolean ` | Yes | Whether it is locked (fixed, or linked). |  |
| ` fully_constrained ` | ` boolean ` | Yes | Whether everything that defines it is determined by constraints. |  |
| ` id ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` link ` | ` string \| null ` | No | For a linked curve: the link that owns it. |  |


#### Output JSON Schema type SketchPlaneReply

` object `

A sketch plane: its origin and orthonormal axes. Its normal is \`x\_dir\` crossed with \`y\_dir\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` array ` of (` number `) | Yes | The sketch origin, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x_dir ` | ` array ` of (` number `) | Yes | Sketch X, a unit direction. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y_dir ` | ` array ` of (` number `) | Yes | Sketch Y, a unit direction perpendicular to X. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SketchPoint

` object `

A point of a sketch.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Its position \`\[x, y\]\` in the sketch's plane (mm). | minItems: ` 2 `; maxItems: ` 2 ` |
| ` fixed ` | ` boolean ` | Yes | Whether it is locked (fixed, or linked). |  |
| ` fully_constrained ` | ` boolean ` | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |
| ` link ` | ` string \| null ` | Yes | For a linked point: the link that owns it; \`null\` otherwise. |  |
| ` world ` | ` array ` of (` number `) | Yes | Where that is in the design (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed_by ` | [` PointFixedBy `](#output-json-schema-type-pointfixedby) \| ` null ` | No | For a point placed by parameters: the expressions that place it (a coordinate without one is the number in \`at\`). Such a point is \`fixed\` and follows them; release it with \`sketch.constraint.fix\` and \`fixed: false\`. Absent otherwise. |  |


#### Output JSON Schema type SketchProfile

` object `

A region the sketch closes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` centroid_sketch ` | ` array ` of (` number `) | Yes | Its centroid \`\[x, y\]\` in the sketch's plane. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` curves ` | ` array ` of (` string `) | Yes | The curves of its outer loop, each once, in loop order. |  |
| ` hole_pieces ` | ` array ` of (` array ` of ([` ProfilePiece `](#output-json-schema-type-profilepiece))) | Yes | The trimmed boundary pieces of each hole's loop, in clockwise loop order (aligned with \`holes\`). |  |
| ` holes ` | ` array ` of (` array ` of (` string `)) | Yes | The curves of each hole's loop. |  |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` outer_pieces ` | ` array ` of ([` ProfilePiece `](#output-json-schema-type-profilepiece)) | Yes | The trimmed boundary pieces of its outer loop, in counter-clockwise loop order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SketchStatus

` string `

Whether a sketch's constraints solved. enum: ` ["solved", "failed"] `


#### Output JSON Schema type SketchWire

` object `

A 3D curve a sketch carries.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` arc ` | [` WireArcInfo `](#output-json-schema-type-wirearcinfo) \| ` null ` | Yes | For an exact circular arc: its geometry; \`null\` otherwise. |  |
| ` end ` | ` array \| null ` | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` id ` | ` string ` | Yes |  |  |
| ` link ` | ` string \| null ` | Yes | For a linked curve: the link that owns it; \`null\` otherwise. |  |
| ` points ` | ` integer ` | Yes | How many points its polyline has. | minimum: ` 0 `; format: ` "uint" ` |
| ` start ` | ` array \| null ` | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` control ` | [` WireControlInfo `](#output-json-schema-type-wirecontrolinfo) \| ` null ` | No | For a control point spline: its degree and control points; left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` ink_color ` | ` array \| null ` | No | Custom brush stroke sRGB color, when set. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` ink_diameter ` | ` number \| null ` | No | Brush stroke diameter in millimetres, when set. | format: ` "double" ` |


#### Output JSON Schema type SplineTangentHandle

` object `

A fit spline's tangent handle (#6502).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` curve ` | ` string \| null ` | Yes | The construction line from its fit point to the handle's end. |  |
| ` point ` | ` string ` | Yes | The handle's end point. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type WireArcInfo

` object `

An exact circular arc of a 3D curve.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` end ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number ` | Yes |  | format: ` "double" ` |
| ` start ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` sweep_deg ` | ` number ` | Yes | Its sweep (degrees). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type WireControlInfo

` object `

A control point spline of a 3D sketch: the B-spline over its control points.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` degree ` | ` integer ` | Yes | The degree of the curve (3: cubic). With fewer control points than the degree plus one, the curve has one less than their count. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` points ` | ` array ` of (` array ` of (` number `)) | Yes | The control points, in order. The curve passes through the first and the last only. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PointFixedBy": {
      "description": "The expressions that place a point, over the design's parameters.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "x": {
          "description": "The x coordinate's expression; absent when x is a plain number.",
          "type": [
            "string",
            "null"
          ]
        },
        "y": {
          "description": "The y coordinate's expression; absent when y is a plain number.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "ProfilePiece": {
      "description": "One trimmed boundary piece of a profile loop, in the loop's direction of travel.",
      "properties": {
        "curve": {
          "description": "The sketch curve this piece lies on.",
          "type": "string"
        },
        "end": {
          "description": "End point `[x, y]` in the sketch's plane (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "params": {
          "description": "Normalized parameter range `[t_start, t_end]` on the curve:\nlines, arcs and conics run in `[0.0, 1.0]` along the curve's stored direction; circles start\nat angle `0` (`center + [radius, 0]`) and run counter-clockwise to `1.0`; ellipses and\nmulti-span splines use `(segment + u) / segment_count`; free-form curves without exact spans\nuse arc-length fraction in `[0.0, 1.0]`. A piece crossing the seam of a closed curve continues\npast `1.0`; `t_start > t_end` means the loop traverses the curve backwards.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "start": {
          "description": "Start point `[x, y]` in the sketch's plane (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "curve",
        "start",
        "end",
        "params"
      ],
      "type": "object"
    },
    "SketchConstraint": {
      "additionalProperties": true,
      "description": "A constraint or dimension: its id, its kind's name and the kind's own fields (`type`, then\nthe points and curves it ties, a value…), as saved.",
      "properties": {
        "expression": {
          "description": "With `param`: the parameter's expression; `null` when the design has no such parameter.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "name": {
          "description": "The kind in short, such as `Horizontal`.",
          "type": "string"
        },
        "param": {
          "description": "For a dimension: the parameter that drives it.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "SketchCurve": {
      "description": "A curve of a sketch: its id, what it is and how it is held.",
      "oneOf": [
        {
          "properties": {
            "end": {
              "type": "string"
            },
            "end_at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": [
                "array",
                "null"
              ]
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "start": {
              "type": "string"
            },
            "start_at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": [
                "array",
                "null"
              ]
            },
            "type": {
              "const": "line",
              "type": "string"
            }
          },
          "required": [
            "type",
            "start",
            "end",
            "start_at",
            "end_at"
          ],
          "type": "object"
        },
        {
          "properties": {
            "center": {
              "type": "string"
            },
            "center_at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": [
                "array",
                "null"
              ]
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "radius": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "circle",
              "type": "string"
            }
          },
          "required": [
            "type",
            "center",
            "center_at",
            "radius"
          ],
          "type": "object"
        },
        {
          "properties": {
            "center": {
              "type": "string"
            },
            "center_at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": [
                "array",
                "null"
              ]
            },
            "end": {
              "type": "string"
            },
            "end_at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": [
                "array",
                "null"
              ]
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "radius": {
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "start": {
              "type": "string"
            },
            "start_at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": [
                "array",
                "null"
              ]
            },
            "type": {
              "const": "arc",
              "type": "string"
            }
          },
          "required": [
            "type",
            "center",
            "start",
            "end",
            "center_at",
            "start_at",
            "end_at",
            "radius"
          ],
          "type": "object"
        },
        {
          "properties": {
            "center": {
              "type": "string"
            },
            "center_at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": [
                "array",
                "null"
              ]
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "major": {
              "description": "The end of the major axis.",
              "type": "string"
            },
            "major_at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": [
                "array",
                "null"
              ]
            },
            "minor_radius": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "ellipse",
              "type": "string"
            }
          },
          "required": [
            "type",
            "center",
            "major",
            "center_at",
            "major_at",
            "minor_radius"
          ],
          "type": "object"
        },
        {
          "properties": {
            "control": {
              "description": "Whether `points` are control points of a B-spline, not fit points.",
              "type": "boolean"
            },
            "degree": {
              "format": "uint8",
              "maximum": 255,
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "knots": {
              "description": "A control spline with its own knots (a projected free-form edge).",
              "items": {
                "format": "double",
                "type": "number"
              },
              "type": [
                "array",
                "null"
              ]
            },
            "periodic": {
              "type": "boolean"
            },
            "points": {
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "points_at": {
              "items": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": [
                  "array",
                  "null"
                ]
              },
              "type": "array"
            },
            "tangent_handles": {
              "description": "A fit spline's tangent handles: the end of each handle and the construction line to it.",
              "items": {
                "$ref": "#/$defs/SplineTangentHandle"
              },
              "type": "array"
            },
            "type": {
              "const": "spline",
              "type": "string"
            },
            "weights": {
              "description": "Its weights, when it has any.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "type": [
                "array",
                "null"
              ]
            }
          },
          "required": [
            "type",
            "points",
            "points_at",
            "control",
            "degree",
            "periodic",
            "tangent_handles"
          ],
          "type": "object"
        },
        {
          "properties": {
            "apex": {
              "type": "string"
            },
            "apex_at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": [
                "array",
                "null"
              ]
            },
            "end": {
              "type": "string"
            },
            "end_at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": [
                "array",
                "null"
              ]
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "rho": {
              "format": "double",
              "type": "number"
            },
            "start": {
              "type": "string"
            },
            "start_at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": [
                "array",
                "null"
              ]
            },
            "type": {
              "const": "conic",
              "type": "string"
            }
          },
          "required": [
            "type",
            "start",
            "end",
            "apex",
            "start_at",
            "end_at",
            "apex_at",
            "rho"
          ],
          "type": "object"
        }
      ],
      "properties": {
        "construction": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "description": "Whether it is locked (fixed, or linked).",
          "type": "boolean"
        },
        "fully_constrained": {
          "description": "Whether everything that defines it is determined by constraints.",
          "type": "boolean"
        },
        "id": {
          "type": "string"
        },
        "link": {
          "description": "For a linked curve: the link that owns it.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "construction",
        "fixed",
        "fully_constrained"
      ],
      "type": "object"
    },
    "SketchPlaneReply": {
      "description": "A sketch plane: its origin and orthonormal axes. Its normal is `x_dir` crossed with `y_dir`.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "origin": {
          "description": "The sketch origin, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "x_dir": {
          "description": "Sketch X, a unit direction.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "y_dir": {
          "description": "Sketch Y, a unit direction perpendicular to X.",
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
        "x_dir",
        "y_dir"
      ],
      "type": "object"
    },
    "SketchPoint": {
      "description": "A point of a sketch.",
      "properties": {
        "at": {
          "description": "Its position `[x, y]` in the sketch's plane (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "description": "Whether it is locked (fixed, or linked).",
          "type": "boolean"
        },
        "fixed_by": {
          "anyOf": [
            {
              "$ref": "#/$defs/PointFixedBy"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a point placed by parameters: the expressions that place it (a coordinate without one\nis the number in `at`). Such a point is `fixed` and follows them; release it with\n`sketch.constraint.fix` and `fixed: false`. Absent otherwise."
        },
        "fully_constrained": {
          "type": "boolean"
        },
        "id": {
          "type": "string"
        },
        "link": {
          "description": "For a linked point: the link that owns it; `null` otherwise.",
          "type": [
            "string",
            "null"
          ]
        },
        "world": {
          "description": "Where that is in the design (mm).",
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
        "id",
        "at",
        "world",
        "fixed",
        "link",
        "fully_constrained"
      ],
      "type": "object"
    },
    "SketchProfile": {
      "description": "A region the sketch closes.",
      "properties": {
        "area_mm2": {
          "format": "double",
          "type": "number"
        },
        "centroid_sketch": {
          "description": "Its centroid `[x, y]` in the sketch's plane.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "curves": {
          "description": "The curves of its outer loop, each once, in loop order.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hole_pieces": {
          "description": "The trimmed boundary pieces of each hole's loop, in clockwise loop order (aligned with `holes`).",
          "items": {
            "items": {
              "$ref": "#/$defs/ProfilePiece"
            },
            "type": "array"
          },
          "type": "array"
        },
        "holes": {
          "description": "The curves of each hole's loop.",
          "items": {
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "type": "array"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "outer_pieces": {
          "description": "The trimmed boundary pieces of its outer loop, in counter-clockwise loop order.",
          "items": {
            "$ref": "#/$defs/ProfilePiece"
          },
          "type": "array"
        }
      },
      "required": [
        "index",
        "area_mm2",
        "centroid_sketch",
        "curves",
        "holes",
        "outer_pieces",
        "hole_pieces"
      ],
      "type": "object"
    },
    "SketchStatus": {
      "description": "Whether a sketch's constraints solved.",
      "enum": [
        "solved",
        "failed"
      ],
      "type": "string"
    },
    "SketchWire": {
      "description": "A 3D curve a sketch carries.",
      "properties": {
        "arc": {
          "anyOf": [
            {
              "$ref": "#/$defs/WireArcInfo"
            },
            {
              "type": "null"
            }
          ],
          "description": "For an exact circular arc: its geometry; `null` otherwise."
        },
        "control": {
          "anyOf": [
            {
              "$ref": "#/$defs/WireControlInfo"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a control point spline: its degree and control points; left out otherwise."
        },
        "end": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "ink_color": {
          "description": "Custom brush stroke sRGB color, when set.",
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "ink_diameter": {
          "description": "Brush stroke diameter in millimetres, when set.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "link": {
          "description": "For a linked curve: the link that owns it; `null` otherwise.",
          "type": [
            "string",
            "null"
          ]
        },
        "points": {
          "description": "How many points its polyline has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "start": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "points",
        "start",
        "end",
        "link",
        "arc"
      ],
      "type": "object"
    },
    "SplineTangentHandle": {
      "description": "A fit spline's tangent handle (#6502).",
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "curve": {
          "description": "The construction line from its fit point to the handle's end.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "The handle's end point.",
          "type": "string"
        }
      },
      "required": [
        "point",
        "at",
        "curve"
      ],
      "type": "object"
    },
    "WireArcInfo": {
      "description": "An exact circular arc of a 3D curve.",
      "properties": {
        "center": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "end": {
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
          "format": "double",
          "type": "number"
        },
        "start": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "sweep_deg": {
          "description": "Its sweep (degrees).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "center",
        "radius",
        "start",
        "end",
        "sweep_deg"
      ],
      "type": "object"
    },
    "WireControlInfo": {
      "description": "A control point spline of a 3D sketch: the B-spline over its control points.",
      "properties": {
        "degree": {
          "description": "The degree of the curve (3: cubic). With fewer control points than the degree plus one,\nthe curve has one less than their count.",
          "format": "uint8",
          "maximum": 255,
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "The control points, in order. The curve passes through the first and the last only.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "type": "array"
        }
      },
      "required": [
        "degree",
        "points"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.inspect` returns.",
  "properties": {
    "constraints": {
      "items": {
        "$ref": "#/$defs/SketchConstraint"
      },
      "type": "array"
    },
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "curves": {
      "items": {
        "$ref": "#/$defs/SketchCurve"
      },
      "type": "array"
    },
    "dof": {
      "description": "Its remaining degrees of freedom (0: fully constrained).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "failing": {
      "description": "The constraints still violated after a failed solve.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fully_constrained": {
      "type": "boolean"
    },
    "id": {
      "description": "The sketch's feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "links": {
      "description": "Links to geometry outside the sketch (projections, intersections, includes), as saved.",
      "items": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "array"
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "planar_dof": {
      "description": "The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608) and\nits infinite lines' points sliding along them counted (#28843).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "plane": {
      "$ref": "#/$defs/SketchPlaneReply",
      "description": "The evaluated plane in its component's coordinates, including resolved face attachments."
    },
    "points": {
      "items": {
        "$ref": "#/$defs/SketchPoint"
      },
      "type": "array"
    },
    "profiles": {
      "items": {
        "$ref": "#/$defs/SketchProfile"
      },
      "type": "array"
    },
    "profiles_3d": {
      "description": "Planar closed loops the 3D sketch curves take part in, in planes of their own (#741):\neach has `index`, `area_mm2`, `plane` (origin and unit normal), `centroid`, `curves`, `holes`;\nthen the closed loops that lie in no plane (#34059), each `index`, `planar: false`, `curves`.",
      "items": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "array"
    },
    "status": {
      "$ref": "#/$defs/SketchStatus"
    },
    "visible": {
      "description": "Whether it is shown.",
      "type": "boolean"
    },
    "wire_constraints": {
      "description": "The 3D constraints and dimensions, as saved.",
      "items": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "array"
    },
    "wires": {
      "description": "Its 3D curves.",
      "items": {
        "$ref": "#/$defs/SketchWire"
      },
      "type": "array"
    },
    "wires_solve": {
      "additionalProperties": true,
      "description": "The 3D constraints' solve (#10608): `{ok, dof, failing, ...}`, or null for a sketch with\nno drawn 3D curves. Its freedoms are counted in `dof`.",
      "type": [
        "object",
        "null"
      ]
    },
    "world_plane": {
      "$ref": "#/$defs/SketchPlaneReply",
      "description": "The frame used by `points[].world`, including pending moves and the active authoring path.\nWithout an explicit authoring path for the sketch's component, uses its first placement.\nIf the placed model has no copy of the sketch, uses the component-local `plane`, as the points do."
    }
  },
  "required": [
    "id",
    "name",
    "plane",
    "world_plane",
    "status",
    "dof",
    "fully_constrained",
    "planar_dof",
    "failing",
    "wires_solve",
    "wire_constraints",
    "curves",
    "points",
    "constraints",
    "profiles",
    "profiles_3d",
    "links",
    "wires",
    "visible"
  ],
  "title": "SketchInspected",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch?: id|name (default active)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "sketch.inspect",
  "label": "Inspect Sketch",
  "panel": "INSPECT",
  "params": "sketch?: id|name (default active)",
  "ribbon": [
    {
      "group": "Inspect",
      "in_menu": false,
      "label": "Sketch Report",
      "tab": "Sketch"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
