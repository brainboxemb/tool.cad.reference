{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.rebuild",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.rebuild.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.rebuild.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.rebuild.json)

## Input JSON Schema

Rebuild the B-spline faces of one body: each face's surface refitted to \`degree\` and \`spans\` along u and v, its edges and trim kept, and refused unless the new face stays within \`tolerance\` of the old one by the kernel's certified bound. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` degree ` | ` object ` | Yes | The degree along u and along v: 1 (straight) to 16. |  |
| ` faces ` | [` RebuildFaces `](#input-json-schema-type-rebuildfaces) | Yes |  |  |
| ` spans ` | ` object ` | Yes | The spans along u and along v, each of one length over the face's parameter box: at least 1, and spans plus degree at most 4096 each way. |  |
| ` tolerance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | How far a rebuilt face may move from the old one at any point: a length, a bare number in the design's unit, greater than 0 and at most 100 mm (inspect.control\_net\_check's presets: print 0.2 mm, machine 0.05 mm). |  |
| ` body ` | ` string \| null ` | No | The body the faces are on; else the body the picks find (all on one body). | default: ` null `; minLength: ` 1 ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` continuity ` | ` enum ` | No | What the faces beside a rebuilt face keep with it: \`keep\` (default) or \`g0\`. | default: ` null `; enum: ` ["keep", "g0", null] ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` degree `

- ` u ` — ` integer ` (required in this object): minimum: ` 1 `; maximum: ` 16 `
- ` v ` — ` integer ` (required in this object): minimum: ` 1 `; maximum: ` 16 `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` spans `

- ` u ` — ` integer ` (required in this object): minimum: ` 1 `; maximum: ` 4096 `
- ` v ` — ` integer ` (required in this object): minimum: ` 1 `; maximum: ` 4096 `

### Referenced types

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type RebuildFaces

` array ` of ([` Point3 `](#input-json-schema-type-point3) \| ` object `)

The faces to rebuild: points on them, or \{"name": face name\} (model.faces). minItems: ` 1 `; maxItems: ` 4096 `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3) \| ` object `
    - ` oneOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
    - ` oneOf 2 ` — ` object `
        - ` name ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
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
    "RebuildFaces": {
      "description": "The faces to rebuild: points on them, or {\"name\": face name} (model.faces).",
      "items": {
        "oneOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "additionalProperties": false,
            "properties": {
              "name": {
                "maxLength": 512,
                "minLength": 1,
                "type": "string"
              }
            },
            "required": [
              "name"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 4096,
      "minItems": 1,
      "type": "array"
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rebuild the B-spline faces of one body: each face's surface refitted to `degree` and `spans`\nalong u and v, its edges and trim kept, and refused unless the new face stays within\n`tolerance` of the old one by the kernel's certified bound. One undo step.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body the faces are on; else the body the picks find (all on one body).",
      "minLength": 1,
      "type": [
        "string",
        "null"
      ]
    },
    "body_name": {
      "default": null,
      "description": "The new body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Names for the new bodies, in order."
    },
    "continuity": {
      "default": null,
      "description": "What the faces beside a rebuilt face keep with it: `keep` (default) or `g0`.",
      "enum": [
        "keep",
        "g0",
        null
      ]
    },
    "degree": {
      "additionalProperties": false,
      "description": "The degree along u and along v: 1 (straight) to 16.",
      "properties": {
        "u": {
          "maximum": 16,
          "minimum": 1,
          "type": "integer"
        },
        "v": {
          "maximum": 16,
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    },
    "faces": {
      "$ref": "#/$defs/RebuildFaces"
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "participants": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
    },
    "spans": {
      "additionalProperties": false,
      "description": "The spans along u and along v, each of one length over the face's parameter box: at least 1, and spans plus degree at most 4096 each way.",
      "properties": {
        "u": {
          "maximum": 4096,
          "minimum": 1,
          "type": "integer"
        },
        "v": {
          "maximum": 4096,
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    },
    "tolerance": {
      "$ref": "#/$defs/LengthExpr",
      "description": "How far a rebuilt face may move from the old one at any point: a length, a bare number in\nthe design's unit, greater than 0 and at most 100 mm (inspect.control_net_check's presets:\nprint 0.2 mm, machine 0.05 mm)."
    }
  },
  "required": [
    "faces",
    "degree",
    "spans",
    "tolerance"
  ],
  "title": "RebuildParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`surface.rebuild\` returns: \[\`FeatureResult\`\]'s fields, plus each rebuilt face and each of their edges.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` body ` | ` string ` | Yes | The body rebuilt. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` edges ` | ` array ` of ([` RebuiltEdge `](#output-json-schema-type-rebuiltedge)) | Yes |  |  |
| ` faces ` | ` array ` of ([` RebuiltFace `](#output-json-schema-type-rebuiltface)) | Yes |  |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` tolerance_mm ` | ` number ` | Yes | The tolerance the rebuild was held to, in mm. | format: ` "double" ` |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` broken ` | ` array \| null ` | No | A fillet or chamfer made with \`after\` and \`allow\_errors: true\`: the later features it broke; empty when it broke none. Left out otherwise. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |
| ` sides ` | ` array ` of ([` BoundarySide `](#output-json-schema-type-boundaryside)) | No | A boundary surface's sides with g1 or g2, \`u\` before \`v\`: how the surface meets the faces beside each. Left out by every other feature, and where no side has either. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` edges `

- ` Array item ` — [` RebuiltEdge `](#output-json-schema-type-rebuiltedge)

### Structure: ` faces `

- ` Array item ` — [` RebuiltFace `](#output-json-schema-type-rebuiltface)

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` picks `

- ` Array item ` — [` PickedEdge `](#output-json-schema-type-pickededge)

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Structure: ` sides `

- ` Array item ` — [` BoundarySide `](#output-json-schema-type-boundaryside)

### Referenced types

#### Output JSON Schema type BoundarySide

` object `

How one side of a boundary surface meets the faces beside it, measured on the surface as built.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body its edges are on. |  |
| ` continuity ` | ` string ` | Yes | The continuity asked for: g1 or g2. |  |
| ` curve ` | ` string ` | Yes | The curve: \`U1\` is the first of \`u\`, \`V2\` the second of \`v\`. |  |
| ` edges ` | ` array ` of ([` EdgeReport `](#output-json-schema-type-edgereport)) | Yes | Each of the curve's edges, as \`inspect.continuity\` reports a seam at its default stations and tolerances: the largest gap, angle and curvature difference, each with its place in the world. Of an edge that runs on past the surface's corners, the part between them. \`edge\` is the edge's index in \`body\`, or with \`operation: join\` in the joined body, where one edge can be several seams. |  |
| ` skipped ` | ` integer ` | Yes | Edges left out of the measurement. | minimum: ` 0 `; format: ` "uint" ` |
| ` unmeasured ` | ` integer ` | Yes | Edges that could not be measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BrokenFeature

` object `

A feature a move broke, which worked before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails now. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EdgeReport

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curvature_change_jump_per_mm2 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_change_rate_jump_per_mm3 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_jump_per_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` edge ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` gap_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` length_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` normal_angle_deg ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` order ` | ` string \| null ` | Yes | The highest continuity order met along the whole edge (\`g0\`…\`g4\`), null where the faces do not meet. |  |
| ` samples ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` verdict ` | [` Verdict `](#output-json-schema-type-verdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Metric

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edge_fraction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PickedEdge

` object `

Where one edge pick of a fillet or chamfer landed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body the edge is on. |  |
| ` distance ` | ` number \| null ` | Yes | The distance from the pick to the edge, in mm; \`null\` where none is measured (a seam). | format: ` "double" ` |
| ` edge ` | ` string ` | Yes | The edge's name (as \`model.faces\` names its faces); empty when it has none. |  |
| ` index ` | ` integer ` | Yes | The edge's index in its body's edge order (as \`body\_topology\` lists them). | minimum: ` 0 `; format: ` "uint" ` |
| ` pick ` | ` array ` of (` number `) | Yes | The point picked. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RebuiltEdge

` object `

One edge of a rebuilt face.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_after_deg ` | ` number \| null ` | Yes | The largest angle between the normals of its two uses after the rebuild, in degrees, at the stations measured along it, with either continuity: the two faces of an edge between two faces, or the two sides of a closed face's seam. Null for a free edge (one use), or one no station measured. | format: ` "double" ` |
| ` edge ` | ` integer ` | Yes | The edge's index in the body's record. | minimum: ` 0 `; format: ` "uint" ` |
| ` kind ` | ` string ` | Yes | How it went into the result: \`free\` (an open edge of a sheet), \`seam\` (a closed face's own seam), \`inner\` (between two rebuilt faces), \`followed\` (the face beside it took the new boundary) or \`held\` (the new net holds it where it was). |  |
| ` moved_at_most_mm ` | ` number ` | Yes | The farthest the faces' boundary along the edge can have moved, in mm (0 where it was held); the edge's stored curve moved at most that plus its tolerance before the rebuild. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RebuiltFace

` object `

One rebuilt face.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` after ` | [` RebuiltNet `](#output-json-schema-type-rebuiltnet) | Yes |  |  |
| ` area_mm2_after ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` area_mm2_before ` | ` number \| null ` | Yes | The face's exact area before and after, in mm²; null where the kernel gives none. | format: ` "double" ` |
| ` before ` | [` RebuiltNet `](#output-json-schema-type-rebuiltnet) | Yes |  |  |
| ` bound_mm ` | ` number ` | Yes | The kernel's certified bound of how far the face moved at any point, in mm. | format: ` "double" ` |
| ` face ` | ` integer ` | Yes | The face's index in the body (the same before and after). | minimum: ` 0 `; format: ` "uint" ` |
| ` face_name ` | ` string \| null ` | Yes | The face's persistent name (\`model.faces\`), when it has one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RebuiltNet

` object `

A net's degree and number of control points along u and v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | [` Uv `](#output-json-schema-type-uv) | Yes |  |  |
| ` degree ` | [` Uv `](#output-json-schema-type-uv) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Uv

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` v ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Verdict

` string `

enum: ` ["smooth", "curvature_jump", "sharp", "gap"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoundarySide": {
      "description": "How one side of a boundary surface meets the faces beside it, measured on the surface as built.",
      "properties": {
        "body": {
          "description": "The body its edges are on.",
          "type": "string"
        },
        "continuity": {
          "description": "The continuity asked for: g1 or g2.",
          "type": "string"
        },
        "curve": {
          "description": "The curve: `U1` is the first of `u`, `V2` the second of `v`.",
          "type": "string"
        },
        "edges": {
          "description": "Each of the curve's edges, as `inspect.continuity` reports a seam at its default stations\nand tolerances: the largest gap, angle and curvature difference, each with its place in the\nworld. Of an edge that runs on past the surface's corners, the part between them. `edge` is\nthe edge's index in `body`, or with `operation: join` in the joined body, where one edge can\nbe several seams.",
          "items": {
            "$ref": "#/$defs/EdgeReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "description": "Edges left out of the measurement.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured": {
          "description": "Edges that could not be measured.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "curve",
        "body",
        "continuity",
        "edges",
        "skipped",
        "unmeasured"
      ],
      "type": "object"
    },
    "BrokenFeature": {
      "description": "A feature a move broke, which worked before.",
      "properties": {
        "error": {
          "description": "Why it fails now.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    },
    "EdgeReport": {
      "properties": {
        "curvature_change_jump_per_mm2": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_change_rate_jump_per_mm3": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_jump_per_mm": {
          "$ref": "#/$defs/Metric"
        },
        "edge": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "$ref": "#/$defs/Metric"
        },
        "length_mm": {
          "format": "double",
          "type": "number"
        },
        "normal_angle_deg": {
          "$ref": "#/$defs/Metric"
        },
        "order": {
          "description": "The highest continuity order met along the whole edge (`g0`…`g4`), null where the faces do\nnot meet.",
          "type": [
            "string",
            "null"
          ]
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "verdict": {
          "$ref": "#/$defs/Verdict"
        }
      },
      "required": [
        "edge",
        "length_mm",
        "samples",
        "gap_mm",
        "normal_angle_deg",
        "curvature_jump_per_mm",
        "curvature_change_jump_per_mm2",
        "curvature_change_rate_jump_per_mm3",
        "order",
        "verdict"
      ],
      "type": "object"
    },
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "description": "The text to show.",
          "type": "string"
        }
      },
      "required": [
        "message",
        "contact",
        "action"
      ],
      "type": "object"
    },
    "Metric": {
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "edge_fraction": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "at",
        "edge_fraction"
      ],
      "type": "object"
    },
    "NoticeAction": {
      "description": "A command a notice offers to run.",
      "properties": {
        "command": {
          "description": "The command's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "The action's label.",
          "type": "string"
        },
        "params": {
          "description": "Its parameters."
        }
      },
      "required": [
        "label",
        "command",
        "params"
      ],
      "type": "object"
    },
    "PickedEdge": {
      "description": "Where one edge pick of a fillet or chamfer landed.",
      "properties": {
        "body": {
          "description": "The body the edge is on.",
          "type": "string"
        },
        "distance": {
          "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edge": {
          "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "pick": {
          "description": "The point picked.",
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
        "pick",
        "body",
        "edge",
        "index",
        "distance"
      ],
      "type": "object"
    },
    "RebuiltEdge": {
      "description": "One edge of a rebuilt face.",
      "properties": {
        "angle_after_deg": {
          "description": "The largest angle between the normals of its two uses after the rebuild, in degrees, at the\nstations measured along it, with either continuity: the two faces of an edge between two\nfaces, or the two sides of a closed face's seam. Null for a free edge (one use), or one no\nstation measured.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edge": {
          "description": "The edge's index in the body's record.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "How it went into the result: `free` (an open edge of a sheet), `seam` (a closed face's own\nseam), `inner` (between two rebuilt faces), `followed` (the face beside it took the new\nboundary) or `held` (the new net holds it where it was).",
          "type": "string"
        },
        "moved_at_most_mm": {
          "description": "The farthest the faces' boundary along the edge can have moved, in mm (0 where it was\nheld); the edge's stored curve moved at most that plus its tolerance before the rebuild.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "edge",
        "kind",
        "moved_at_most_mm",
        "angle_after_deg"
      ],
      "type": "object"
    },
    "RebuiltFace": {
      "description": "One rebuilt face.",
      "properties": {
        "after": {
          "$ref": "#/$defs/RebuiltNet"
        },
        "area_mm2_after": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "area_mm2_before": {
          "description": "The face's exact area before and after, in mm²; null where the kernel gives none.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "before": {
          "$ref": "#/$defs/RebuiltNet"
        },
        "bound_mm": {
          "description": "The kernel's certified bound of how far the face moved at any point, in mm.",
          "format": "double",
          "type": "number"
        },
        "face": {
          "description": "The face's index in the body (the same before and after).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "face_name": {
          "description": "The face's persistent name (`model.faces`), when it has one.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "face",
        "face_name",
        "before",
        "after",
        "bound_mm",
        "area_mm2_before",
        "area_mm2_after"
      ],
      "type": "object"
    },
    "RebuiltNet": {
      "description": "A net's degree and number of control points along u and v.",
      "properties": {
        "count": {
          "$ref": "#/$defs/Uv"
        },
        "degree": {
          "$ref": "#/$defs/Uv"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "degree",
        "count"
      ],
      "type": "object"
    },
    "Uv": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "v": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    },
    "Verdict": {
      "enum": [
        "smooth",
        "curvature_jump",
        "sharp",
        "gap"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `surface.rebuild` returns: [`FeatureResult`]'s fields, plus each rebuilt face and each of\ntheir edges.",
  "properties": {
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "body": {
      "description": "The body rebuilt.",
      "type": "string"
    },
    "broken": {
      "description": "A fillet or chamfer made with `after` and `allow_errors: true`: the later features it\nbroke; empty when it broke none. Left out otherwise.",
      "items": {
        "$ref": "#/$defs/BrokenFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "changed_bodies": {
      "description": "Bodies that were there before and now have other geometry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The component a feature made with `operation: new_component`. Left out otherwise.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "edges": {
      "items": {
        "$ref": "#/$defs/RebuiltEdge"
      },
      "type": "array"
    },
    "error": {
      "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "faces": {
      "items": {
        "$ref": "#/$defs/RebuiltFace"
      },
      "type": "array"
    },
    "feature": {
      "description": "The new feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ms": {
      "description": "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The new feature's name.",
      "type": "string"
    },
    "note": {
      "description": "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302).",
      "type": [
        "string",
        "null"
      ]
    },
    "notice": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureNotice"
        },
        {
          "type": "null"
        }
      ],
      "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "picks": {
      "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
      "items": {
        "$ref": "#/$defs/PickedEdge"
      },
      "type": "array"
    },
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sides": {
      "description": "A boundary surface's sides with g1 or g2, `u` before `v`: how the surface meets the faces\nbeside each. Left out by every other feature, and where no side has either.",
      "items": {
        "$ref": "#/$defs/BoundarySide"
      },
      "type": "array"
    },
    "tolerance_mm": {
      "description": "The tolerance the rebuild was held to, in mm.",
      "format": "double",
      "type": "number"
    },
    "warning": {
      "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "bodies",
    "created_bodies",
    "changed_bodies",
    "removed_bodies",
    "warning",
    "ms",
    "body",
    "tolerance_mm",
    "faces",
    "edges"
  ],
  "title": "RebuildResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
faces: [[x,y,z] a point on a face | {"name": face name from model.faces}] (1…4096, all on one body); body?: name (narrows the picks to its faces); degree: {u, v} (1…16 each); spans: {u, v} (at least 1 each, spans plus degree at most 4096 each way); tolerance: a length, a bare number in the design's unit (0 < t <= 100 mm; inspect.control_net_check's presets: print 0.2 mm, machine 0.05 mm); continuity?: keep (default: an edge that was tangent or curvature continuous stays so) | g0 (position only); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab). Refits each picked untrimmed B-spline face to the degree and spans asked for, keeping the body's faces and edges, and refuses where the kernel cannot certify the refit within the tolerance (code past_tolerance), a neighbour that is not rebuilt cannot keep the edge (held_edge), the face is trimmed or no spline (trimmed, not_spline). A face on a rational surface (a revolve, an imported NURBS) is refitted to a non-rational net. → the feature's result, plus body, tolerance_mm, faces [{face, face_name, before {degree {u,v}, count {u,v}}, after {…}, bound_mm, area_mm2_before, area_mm2_after}] and edges [{edge, kind: free|seam|inner|followed|held, moved_at_most_mm, angle_after_deg (largest normal angle after across its two uses, a closed face's seam included; null for a free edge)}]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fair",
  "id": "surface.rebuild",
  "label": "Rebuild Surface",
  "panel": "",
  "params": "faces: [[x,y,z] a point on a face | {\"name\": face name from model.faces}] (1…4096, all on one body); body?: name (narrows the picks to its faces); degree: {u, v} (1…16 each); spans: {u, v} (at least 1 each, spans plus degree at most 4096 each way); tolerance: a length, a bare number in the design's unit (0 < t <= 100 mm; inspect.control_net_check's presets: print 0.2 mm, machine 0.05 mm); continuity?: keep (default: an edge that was tangent or curvature continuous stays so) | g0 (position only); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab). Refits each picked untrimmed B-spline face to the degree and spans asked for, keeping the body's faces and edges, and refuses where the kernel cannot certify the refit within the tolerance (code past_tolerance), a neighbour that is not rebuilt cannot keep the edge (held_edge), the face is trimmed or no spline (trimmed, not_spline). A face on a rational surface (a revolve, an imported NURBS) is refitted to a non-rational net. → the feature's result, plus body, tolerance_mm, faces [{face, face_name, before {degree {u,v}, count {u,v}}, after {…}, bound_mm, area_mm2_before, area_mm2_after}] and edges [{edge, kind: free|seam|inner|followed|held, moved_at_most_mm, angle_after_deg (largest normal angle after across its two uses, a closed face's seam included; null for a free edge)}]",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
