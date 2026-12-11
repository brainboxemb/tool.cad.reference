{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "form.prototype.tool.preview",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/form.prototype.tool.preview.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/form.prototype.tool.preview.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/form.prototype.tool.preview.json)

Update Form Tool Preview

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` make_symmetric ` | [` MakeSymmetric `](#input-json-schema-type-makesymmetric) \| ` null ` | No |  |  |
| ` matching ` | [` Match `](#input-json-schema-type-match) \| ` null ` | No |  |  |
| ` pipe ` | [` Pipe `](#input-json-schema-type-pipe) \| ` null ` | No |  |  |
| ` project ` | [` Project `](#input-json-schema-type-project) \| ` null ` | No |  |  |
| ` surface ` | [` Surface `](#input-json-schema-type-surface) \| ` null ` | No |  |  |
| ` topology ` | [` Topology `](#input-json-schema-type-topology) \| ` null ` | No |  |  |
| ` unweld ` | [` Unweld `](#input-json-schema-type-unweld) \| ` null ` | No |  |  |
| ` weld ` | [` Weld `](#input-json-schema-type-weld) \| ` null ` | No |  |  |


### Structure: ` make_symmetric `

- ` anyOf 1 ` — [` MakeSymmetric `](#input-json-schema-type-makesymmetric)
- ` anyOf 2 ` — ` null `

### Structure: ` matching `

- ` anyOf 1 ` — [` Match `](#input-json-schema-type-match)
- ` anyOf 2 ` — ` null `

### Structure: ` pipe `

- ` anyOf 1 ` — [` Pipe `](#input-json-schema-type-pipe)
- ` anyOf 2 ` — ` null `

### Structure: ` project `

- ` anyOf 1 ` — [` Project `](#input-json-schema-type-project)
- ` anyOf 2 ` — ` null `

### Structure: ` surface `

- ` anyOf 1 ` — [` Surface `](#input-json-schema-type-surface)
- ` anyOf 2 ` — ` null `

### Structure: ` topology `

- ` anyOf 1 ` — [` Topology `](#input-json-schema-type-topology)
- ` anyOf 2 ` — ` null `

### Structure: ` unweld `

- ` anyOf 1 ` — [` Unweld `](#input-json-schema-type-unweld)
- ` anyOf 2 ` — ` null `

### Structure: ` weld `

- ` anyOf 1 ` — [` Weld `](#input-json-schema-type-weld)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type FillMode

` string `

enum: ` ["automatic", "single", "minimal", "reduced_star", "new_cap"] `


#### Input JSON Schema type FormContinuity

` string ` \| ` integer `

A continuity: \`g0\`, \`g1\` or \`g2\`, or its number (0, 1 or 2).

- ` anyOf 1 ` — ` string `: pattern: ` "^\\s*[gG][0-4]\\s*$" `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type FormObject

` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` kind ` — ` "draft" ` (required in this object)
    - ` part ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
- ` oneOf 2 ` — ` object `
    - ` feature ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` kind ` — ` "feature" ` (required in this object)

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type MakeSymmetric

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` integer \| null ` | No | One of the Form's own mirror planes: 0 (YZ), 1 (XZ), 2 (XY). Give this or \`plane\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` keep ` | [` MirrorKeep `](#input-json-schema-type-mirrorkeep) | No |  |  |
| ` plane ` | [` PlaneOrFace `](#input-json-schema-type-planeorface) \| ` null ` | No | Any other plane: an origin plane, a construction plane, \{origin?, normal\} or a picked planar face \{face, body?, index?\}. |  |
| ` tolerance ` | ` number \| null ` | No | In mm (0.01): the report counts differences larger than this. It changes nothing else. | format: ` "double" ` |


#### Input JSON Schema type Match

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` edge ` | ` array ` of (` integer `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` adjacent_faces ` | ` boolean ` | No |  | default: ` false ` |
| ` curvature_relative ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` edges ` | ` array \| null ` | No |  |  |
| ` face ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` order ` | [` FormContinuity `](#input-json-schema-type-formcontinuity) | No |  |  |
| ` position_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` tangent_deg ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` tolerance ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` wire_from_face ` | ` boolean ` | No |  | default: ` false ` |


#### Input JSON Schema type MirrorKeep

` "positive" ` \| ` "negative" ` \| ` "average" `

Which side of the mirror plane keeps its shape.

- ` oneOf 1 ` — ` "positive" `: The side the plane normal points to.
- ` oneOf 2 ` — ` "negative" `: The side opposite the plane normal.
- ` oneOf 3 ` — ` "average" `: Both sides meet halfway.

#### Input JSON Schema type Pipe

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No |  |  |
| ` curves ` | ` array \| null ` | No |  |  |
| ` diameter ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` edges ` | ` array \| null ` | No |  |  |
| ` overrides ` | ` array \| null ` | No |  |  |
| ` path_samples ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` regenerate ` | ` boolean ` | No |  | default: ` false ` |
| ` section_density ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |


#### Input JSON Schema type PipeOverride

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` segment ` | ` string ` | Yes |  |  |
| ` diameter ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` samples ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |


#### Input JSON Schema type Plane

` string ` \| ` integer ` \| ` not specified ` \| ` not specified `

A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane \{"origin"?, "x\_dir", "y\_dir"\} or \{"origin"?, "normal"\}: directions \[x, y, z\] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` not specified ` \| ` not specified `
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
    - ` anyOf 1 ` — ` not specified `
        - ` x_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
        - ` y_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` anyOf 2 ` — ` not specified `
        - ` normal ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)

#### Input JSON Schema type PlaneOrFace

` not specified ` \| ` not specified ` \| [` Plane `](#input-json-schema-type-plane)

A plane, or a planar face of a body \{"face": \[x, y, z\] in world coordinates, "body"?, "index"?, "path"?, "fixed"?\}, which the plane follows as the model changes ("fixed": true keeps it where the face is now). "body" (the picked body's world name) and "index" (the face's index in it) pick the face exactly and go together; "path" is the occurrence path of the body's placement, at most 64 ids.

- ` anyOf 1 ` — ` not specified ` \| ` not specified `
    - ` body ` — ` string `: minLength: ` 1 `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` fixed ` — ` boolean `
    - ` index ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
    - ` path ` — ` array ` of (` integer `): maxItems: ` 64 `
        - ` Array item ` — ` integer `: minimum: ` 1 `; maximum: ` 18446744073709551615 `
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `
- ` anyOf 2 ` — [` Plane `](#input-json-schema-type-plane)
    - ` anyOf 1 ` — [` Plane `](#input-json-schema-type-plane)

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PointExpr3

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point: \[x, y, z\] or \{"x", "y", "z"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` z ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

#### Input JSON Schema type Project

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` tool ` | [` ProjectionTool `](#input-json-schema-type-projectiontool) | Yes |  |  |
| ` vertices ` | ` array ` of (` integer `) | Yes |  |  |
| ` direction ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` points ` | [` ProjectionPoints `](#input-json-schema-type-projectionpoints) | No |  |  |


#### Input JSON Schema type ProjectionPoints

` string `

enum: ` ["control", "surface"] `


#### Input JSON Schema type ProjectionTool

` string `

enum: ` ["flatten", "straighten"] `


#### Input JSON Schema type Surface

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` face ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` continuity ` | [` FormContinuity `](#input-json-schema-type-formcontinuity) | No |  |  |
| ` partition ` | ` boolean \| null ` | No |  |  |
| ` reattach ` | [` SurfaceMapping `](#input-json-schema-type-surfacemapping) \| ` null ` | No | Required only for retained-source repair; preserves the existing guide counts and sculpt offsets. |  |
| ` segments ` | ` array ` of (` integer `) | No |  | default: ` [2, 2] `; minItems: ` 2 `; maxItems: ` 2 ` |


#### Input JSON Schema type SurfaceMapping

` object `

An explicit logical chart correspondence, never inferred during repair.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` reverse_u ` | ` boolean ` | Yes |  |  |
| ` reverse_v ` | ` boolean ` | Yes |  |  |
| ` swap ` | ` boolean ` | Yes |  |  |


#### Input JSON Schema type Topology

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` tool ` | ` string ` | Yes |  |  |
| ` displacement ` | ` array ` of (` number `) | No |  | default: ` [0.0, 0.0, 0.0] `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` distance ` | ` number ` | No |  | default: ` 0.0 `; format: ` "double" ` |
| ` edges ` | ` array ` of (` array ` of (` integer `)) | No |  | default: ` [] ` |
| ` faces ` | ` array ` of (` integer `) | No |  | default: ` [] ` |
| ` fill_mode ` | [` FillMode `](#input-json-schema-type-fillmode) | No |  |  |
| ` sharp ` | ` boolean ` | No |  | default: ` true ` |
| ` tolerance ` | ` number \| null ` | No | CAD fit tolerance in millimetres for refined Fill, Erase and Fill or cap removal. | format: ` "double" ` |
| ` vertices ` | ` array ` of (` integer `) | No |  | default: ` [] ` |


#### Input JSON Schema type Unweld

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edges ` | ` array ` of (` array ` of (` integer `)) | Yes |  |  |
| ` name ` | ` string \| null ` | No |  |  |
| ` separate ` | ` boolean ` | No |  | default: ` true ` |


#### Input JSON Schema type Weld

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` first_edge ` | ` array ` of (` integer `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` other ` | [` FormObject `](#input-json-schema-type-formobject) | Yes |  |  |
| ` second_edge ` | ` array ` of (` integer `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Direction3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    },
    "FillMode": {
      "enum": [
        "automatic",
        "single",
        "minimal",
        "reduced_star",
        "new_cap"
      ],
      "type": "string"
    },
    "FormContinuity": {
      "anyOf": [
        {
          "pattern": "^\\s*[gG][0-4]\\s*$",
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A continuity: `g0`, `g1` or `g2`, or its number (0, 1 or 2)."
    },
    "FormObject": {
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "draft",
              "type": "string"
            },
            "part": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "kind",
            "part"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "feature": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "kind": {
              "const": "feature",
              "type": "string"
            }
          },
          "required": [
            "kind",
            "feature"
          ],
          "type": "object"
        }
      ]
    },
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "MakeSymmetric": {
      "additionalProperties": false,
      "properties": {
        "axis": {
          "description": "One of the Form's own mirror planes: 0 (YZ), 1 (XZ), 2 (XY). Give this or `plane`.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "keep": {
          "$ref": "#/$defs/MirrorKeep"
        },
        "plane": {
          "anyOf": [
            {
              "$ref": "#/$defs/PlaneOrFace"
            },
            {
              "type": "null"
            }
          ],
          "description": "Any other plane: an origin plane, a construction plane, {origin?, normal} or a picked\nplanar face {face, body?, index?}."
        },
        "tolerance": {
          "description": "In mm (0.01): the report counts differences larger than this. It changes nothing else.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "Match": {
      "additionalProperties": false,
      "properties": {
        "adjacent_faces": {
          "default": false,
          "type": "boolean"
        },
        "body": {
          "type": "string"
        },
        "curvature_relative": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edge": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "edges": {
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
        "face": {
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "order": {
          "$ref": "#/$defs/FormContinuity"
        },
        "position_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "tangent_deg": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "tolerance": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "wire_from_face": {
          "default": false,
          "type": "boolean"
        }
      },
      "required": [
        "body",
        "edge"
      ],
      "type": "object"
    },
    "MirrorKeep": {
      "description": "Which side of the mirror plane keeps its shape.",
      "oneOf": [
        {
          "const": "positive",
          "description": "The side the plane normal points to.",
          "type": "string"
        },
        {
          "const": "negative",
          "description": "The side opposite the plane normal.",
          "type": "string"
        },
        {
          "const": "average",
          "description": "Both sides meet halfway.",
          "type": "string"
        }
      ]
    },
    "Pipe": {
      "additionalProperties": false,
      "properties": {
        "body": {
          "type": [
            "string",
            "null"
          ]
        },
        "curves": {
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "diameter": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edges": {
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
        "overrides": {
          "items": {
            "$ref": "#/$defs/PipeOverride"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "path_samples": {
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "regenerate": {
          "default": false,
          "type": "boolean"
        },
        "section_density": {
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "PipeOverride": {
      "additionalProperties": false,
      "properties": {
        "diameter": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "segment": {
          "type": "string"
        }
      },
      "required": [
        "segment"
      ],
      "type": "object"
    },
    "Plane": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "anyOf": [
            {
              "properties": {
                "x_dir": {
                  "$ref": "#/$defs/Direction3"
                },
                "y_dir": {
                  "$ref": "#/$defs/Direction3"
                }
              },
              "required": [
                "x_dir",
                "y_dir"
              ]
            },
            {
              "properties": {
                "normal": {
                  "$ref": "#/$defs/Direction3"
                }
              },
              "required": [
                "normal"
              ]
            }
          ],
          "properties": {
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "type": "object"
        }
      ],
      "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"} or {\"origin\"?, \"normal\"}: directions [x, y, z] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin)."
    },
    "PlaneOrFace": {
      "anyOf": [
        {
          "anyOf": [
            {
              "required": [
                "body",
                "index"
              ]
            },
            {
              "not": {
                "anyOf": [
                  {
                    "required": [
                      "body"
                    ]
                  },
                  {
                    "required": [
                      "index"
                    ]
                  }
                ]
              }
            }
          ],
          "properties": {
            "body": {
              "minLength": 1,
              "type": "string"
            },
            "face": {
              "$ref": "#/$defs/Point3"
            },
            "fixed": {
              "type": "boolean"
            },
            "index": {
              "maximum": 18446744073709551615,
              "minimum": 0,
              "type": "integer"
            },
            "path": {
              "items": {
                "maximum": 18446744073709551615,
                "minimum": 1,
                "type": "integer"
              },
              "maxItems": 64,
              "type": "array"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "anyOf": [
            {
              "$ref": "#/$defs/Plane"
            }
          ],
          "not": {
            "required": [
              "face"
            ],
            "type": "object"
          }
        }
      ],
      "description": "A plane, or a planar face of a body {\"face\": [x, y, z] in world coordinates, \"body\"?, \"index\"?, \"path\"?, \"fixed\"?}, which the plane follows as the model changes (\"fixed\": true keeps it where the face is now). \"body\" (the picked body's world name) and \"index\" (the face's index in it) pick the face exactly and go together; \"path\" is the occurrence path of the body's placement, at most 64 ids."
    },
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "PointExpr3": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "$ref": "#/$defs/LengthExpr"
            },
            "y": {
              "$ref": "#/$defs/LengthExpr"
            },
            "z": {
              "$ref": "#/$defs/LengthExpr"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
    },
    "Project": {
      "additionalProperties": false,
      "properties": {
        "direction": {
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
        "origin": {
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
        "points": {
          "$ref": "#/$defs/ProjectionPoints"
        },
        "tool": {
          "$ref": "#/$defs/ProjectionTool"
        },
        "vertices": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "tool",
        "vertices"
      ],
      "type": "object"
    },
    "ProjectionPoints": {
      "enum": [
        "control",
        "surface"
      ],
      "type": "string"
    },
    "ProjectionTool": {
      "enum": [
        "flatten",
        "straighten"
      ],
      "type": "string"
    },
    "Surface": {
      "additionalProperties": false,
      "properties": {
        "body": {
          "type": "string"
        },
        "continuity": {
          "$ref": "#/$defs/FormContinuity"
        },
        "face": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "partition": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "reattach": {
          "anyOf": [
            {
              "$ref": "#/$defs/SurfaceMapping"
            },
            {
              "type": "null"
            }
          ],
          "description": "Required only for retained-source repair; preserves the existing guide counts and sculpt offsets."
        },
        "segments": {
          "default": [
            2,
            2
          ],
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "body",
        "face"
      ],
      "type": "object"
    },
    "SurfaceMapping": {
      "additionalProperties": false,
      "description": "An explicit logical chart correspondence, never inferred during repair.",
      "properties": {
        "reverse_u": {
          "type": "boolean"
        },
        "reverse_v": {
          "type": "boolean"
        },
        "swap": {
          "type": "boolean"
        }
      },
      "required": [
        "swap",
        "reverse_u",
        "reverse_v"
      ],
      "type": "object"
    },
    "Topology": {
      "additionalProperties": false,
      "properties": {
        "displacement": {
          "default": [
            0.0,
            0.0,
            0.0
          ],
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "distance": {
          "default": 0.0,
          "format": "double",
          "type": "number"
        },
        "edges": {
          "default": [],
          "items": {
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "type": "array"
        },
        "faces": {
          "default": [],
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "fill_mode": {
          "$ref": "#/$defs/FillMode"
        },
        "sharp": {
          "default": true,
          "type": "boolean"
        },
        "tolerance": {
          "description": "CAD fit tolerance in millimetres for refined Fill, Erase and Fill or cap removal.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "tool": {
          "type": "string"
        },
        "vertices": {
          "default": [],
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "tool"
      ],
      "type": "object"
    },
    "Unweld": {
      "additionalProperties": false,
      "properties": {
        "edges": {
          "items": {
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "type": "array"
        },
        "name": {
          "type": [
            "string",
            "null"
          ]
        },
        "separate": {
          "default": true,
          "type": "boolean"
        }
      },
      "required": [
        "edges"
      ],
      "type": "object"
    },
    "Weld": {
      "additionalProperties": false,
      "properties": {
        "first_edge": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "other": {
          "$ref": "#/$defs/FormObject"
        },
        "second_edge": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "other",
        "first_edge",
        "second_edge"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "make_symmetric": {
      "anyOf": [
        {
          "$ref": "#/$defs/MakeSymmetric"
        },
        {
          "type": "null"
        }
      ]
    },
    "matching": {
      "anyOf": [
        {
          "$ref": "#/$defs/Match"
        },
        {
          "type": "null"
        }
      ]
    },
    "pipe": {
      "anyOf": [
        {
          "$ref": "#/$defs/Pipe"
        },
        {
          "type": "null"
        }
      ]
    },
    "project": {
      "anyOf": [
        {
          "$ref": "#/$defs/Project"
        },
        {
          "type": "null"
        }
      ]
    },
    "surface": {
      "anyOf": [
        {
          "$ref": "#/$defs/Surface"
        },
        {
          "type": "null"
        }
      ]
    },
    "topology": {
      "anyOf": [
        {
          "$ref": "#/$defs/Topology"
        },
        {
          "type": "null"
        }
      ]
    },
    "unweld": {
      "anyOf": [
        {
          "$ref": "#/$defs/Unweld"
        },
        {
          "type": "null"
        }
      ]
    },
    "weld": {
      "anyOf": [
        {
          "$ref": "#/$defs/Weld"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "title": "ToolPreview",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` boolean ` | Yes |  |  |
| ` consumed_features ` | ` array \| null ` | No |  |  |
| ` edge_creases ` | ` any ` | No |  |  |
| ` editing_feature ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` faces ` | ` array \| null ` | No |  |  |
| ` finish_options ` | [` FinishOptions `](#output-json-schema-type-finishoptions) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` hierarchy ` | ` any ` | No |  |  |
| ` imported ` | ` any ` | No |  |  |
| ` levels ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` loop_seams ` | ` array \| null ` | No | Logical seam edges created by base cage Insert Loop. |  |
| ` make_symmetric ` | ` not specified ` | No | What Make Symmetric did: groups (mirrored pairs), fixed (points on the plane), moved, largest\_move, mismatched, deviation. |  |
| ` match_report ` | ` any ` | No |  |  |
| ` matching ` | ` any ` | No |  |  |
| ` parameters ` | ` any ` | No |  |  |
| ` parts ` | ` array \| null ` | No |  |  |
| ` pipe ` | ` any ` | No |  |  |
| ` pipe_segments ` | ` array \| null ` | No |  |  |
| ` placement ` | ` any ` | No |  |  |
| ` points ` | ` array \| null ` | No |  |  |
| ` profile ` | ` any ` | No |  |  |
| ` redo ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` repair ` | ` string \| null ` | No | Retained authoring data whose external support needs explicit reattachment (null when there is none). |  |
| ` revision ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` symmetry ` | ` integer \| null ` | No | The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off, but also with a mirror about another plane, an offset one included. | minimum: ` 0 `; format: ` "uint" ` |
| ` symmetry_plane ` | ` not specified ` | No | The mirror plane whenever the Form is mirrored: \{origin, normal\} in mm in the editor's frame. |  |
| ` tool_preview ` | ` boolean \| null ` | No |  |  |
| ` triangles ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` undo ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` vertex_creases ` | ` any ` | No |  |  |


### Structure: ` consumed_features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` faces `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` finish_options `

- ` anyOf 1 ` — [` FinishOptions `](#output-json-schema-type-finishoptions)
- ` anyOf 2 ` — ` null `

### Structure: ` loop_seams `

- ` Array item ` — ` array ` of (` integer `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` parts `

- ` Array item ` — ` any `

### Structure: ` pipe_segments `

- ` Array item ` — ` any `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type FinishOptions

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` operation ` | ` string \| null ` | No |  |  |
| ` tolerance ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FinishOptions": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "operation": {
          "type": [
            "string",
            "null"
          ]
        },
        "tolerance": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "active": {
      "type": "boolean"
    },
    "consumed_features": {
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
    "edge_creases": true,
    "editing_feature": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "faces": {
      "items": {
        "items": {
          "format": "uint",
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
    "finish_options": {
      "anyOf": [
        {
          "$ref": "#/$defs/FinishOptions"
        },
        {
          "type": "null"
        }
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hierarchy": true,
    "imported": true,
    "levels": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "loop_seams": {
      "description": "Logical seam edges created by base cage Insert Loop.",
      "items": {
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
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
    "make_symmetric": {
      "description": "What Make Symmetric did: groups (mirrored pairs), fixed (points on the plane), moved,\nlargest_move, mismatched, deviation."
    },
    "match_report": true,
    "matching": true,
    "parameters": true,
    "parts": {
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "pipe": true,
    "pipe_segments": {
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "placement": true,
    "points": {
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "profile": true,
    "redo": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "repair": {
      "description": "Retained authoring data whose external support needs explicit reattachment (null when\nthere is none).",
      "type": [
        "string",
        "null"
      ]
    },
    "revision": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "symmetry": {
      "description": "The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off,\nbut also with a mirror about another plane, an offset one included.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "symmetry_plane": {
      "description": "The mirror plane whenever the Form is mirrored: {origin, normal} in mm in the editor's\nframe."
    },
    "tool_preview": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "triangles": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "undo": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "vertex_creases": true
  },
  "required": [
    "active"
  ],
  "title": "Reply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Exactly one of topology or project: typed parameters of that Form command. Every update starts from the original tool source.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.prototype.tool.preview",
  "label": "Update Form Tool Preview",
  "panel": "",
  "params": "Exactly one of topology or project: typed parameters of that Form command. Every update starts from the original tool source.",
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
| 0.61.0 (current) | unchanged | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/form.prototype.tool.preview.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/form.prototype.tool.preview.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/form.prototype.tool.preview.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/form.prototype.tool.preview.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/form.prototype.tool.preview.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
