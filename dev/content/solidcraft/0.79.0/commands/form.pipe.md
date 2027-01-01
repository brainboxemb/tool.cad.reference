{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "form.pipe",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/form.pipe.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/form.pipe.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/form.pipe.json)

Form Pipe

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No |  |  |
| ` curves ` | ` array \| null ` | No |  |  |
| ` diameter ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` edges ` | ` array \| null ` | No |  |  |
| ` end ` | [` PipeEnd `](#input-json-schema-type-pipeend) \| ` null ` | No | How the free ends where a path segment ends are finished (soft). |  |
| ` overrides ` | ` array \| null ` | No |  |  |
| ` path_samples ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` regenerate ` | ` boolean ` | No |  | default: ` false ` |
| ` section_density ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` start ` | [` PipeEnd `](#input-json-schema-type-pipeend) \| ` null ` | No | How the free ends where a path segment starts are finished (soft). Closed loops have no ends, and an end at a junction joins the other segments. |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` edges `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` end `

- ` anyOf 1 ` — [` PipeEnd `](#input-json-schema-type-pipeend)
- ` anyOf 2 ` — ` null `

### Structure: ` overrides `

- ` Array item ` — [` PipeOverride `](#input-json-schema-type-pipeoverride)

### Structure: ` start `

- ` anyOf 1 ` — [` PipeEnd `](#input-json-schema-type-pipeend)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type PipeEnd

` string `

How a free end of a Form Pipe is finished: \`soft\`, a flat grid whose rim the surface rounds off; \`flat\`, flat behind a sharp rim; \`round\`, a half sphere; \`point\`, a cone one radius long to a creased tip; \`open\`, no cap, so the Form finishes to a surface. enum: ` ["soft", "flat", "round", "point", "open"] `


#### Input JSON Schema type PipeOverride

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` segment ` | ` string ` | Yes |  |  |
| ` diameter ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` samples ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "PipeEnd": {
      "description": "How a free end of a Form Pipe is finished: `soft`, a flat grid whose rim the surface rounds\noff; `flat`, flat behind a sharp rim; `round`, a half sphere; `point`, a cone one radius long\nto a creased tip; `open`, no cap, so the Form finishes to a surface.",
      "enum": [
        "soft",
        "flat",
        "round",
        "point",
        "open"
      ],
      "type": "string"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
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
    "end": {
      "anyOf": [
        {
          "$ref": "#/$defs/PipeEnd"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the free ends where a path segment ends are finished (soft)."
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
    },
    "start": {
      "anyOf": [
        {
          "$ref": "#/$defs/PipeEnd"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the free ends where a path segment starts are finished (soft). Closed loops have no\nends, and an end at a junction joins the other segments."
    }
  },
  "title": "Pipe",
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
| ` edit_curve ` | [` EditCurveReply `](#output-json-schema-type-editcurvereply) \| ` null ` | No | The curve of Edit by Curve, in its own reply and in its preview's: its handles, the chain's points in order and the curve to draw. |  |
| ` editing_feature ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` faces ` | ` array \| null ` | No |  |  |
| ` finish_options ` | [` FinishOptions `](#output-json-schema-type-finishoptions) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` frozen ` | ` array \| null ` | No | Frozen points: logical point IDs that edits leave where they are. |  |
| ` hierarchy ` | ` any ` | No |  |  |
| ` imported ` | ` any ` | No |  |  |
| ` interpolate ` | [` InterpolateReply `](#output-json-schema-type-interpolatereply) \| ` null ` | No | What Interpolate did, in its own reply and in its preview's: how many points the surface now passes through, how far they moved and what is left. |  |
| ` isolated ` | ` boolean \| null ` | No | Only the active Form is shown while sculpting. |  |
| ` levels ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` loop_seams ` | ` array \| null ` | No | Logical seam edges created by base cage Insert Loop. |  |
| ` make_circular ` | ` not specified ` | No | What Make Circular did: groups (of one point per sector), fixed (points on the axis), moved, largest\_move, mismatched, deviation. |  |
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
| ` pull ` | [` PullReply `](#output-json-schema-type-pullreply) \| ` null ` | No | What Pull did, in its own reply and in its preview's: the points it moved and left, and whether the evaluated Form keeps the offset. |  |
| ` redo ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` repair ` | ` string \| null ` | No | Retained authoring data whose external support needs explicit reattachment (null when there is none). |  |
| ` result ` | [` ResultKind `](#output-json-schema-type-resultkind) \| ` null ` | No | What Finish makes, solid or surface; null for a Form saved before the choice (a closed cage makes a solid, an open one a surface). |  |
| ` revision ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` spun_edges ` | ` array \| null ` | No | Where the edges turned by Spin Edge went, in the order they were given. |  |
| ` symmetry ` | ` integer \| null ` | No | The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off, but also with circular symmetry and a mirror about another plane, an offset one included. | minimum: ` 0 `; format: ` "uint" ` |
| ` symmetry_axis ` | ` not specified ` | No | The axis of circular symmetry: \{origin, dir, sectors\}, origin and dir in the editor's frame (mm); absent with a mirror or symmetry off. |  |
| ` symmetry_off ` | ` boolean \| null ` | No | true when this Weld or Unweld, or its preview, turned symmetry off because the result can't keep it; absent otherwise. |  |
| ` symmetry_plane ` | ` not specified ` | No | The mirror plane whenever the Form is mirrored (not with circular symmetry): \{origin, normal\} in mm in the editor's frame. |  |
| ` tool_preview ` | ` boolean \| null ` | No |  |  |
| ` triangles ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` undo ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` vertex_creases ` | ` any ` | No |  |  |
| ` weld ` | [` WeldReply `](#output-json-schema-type-weldreply) \| ` null ` | No | What a Weld within a distance joined, in its own reply and in its preview's. |  |


### Structure: ` consumed_features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` edit_curve `

- ` anyOf 1 ` — [` EditCurveReply `](#output-json-schema-type-editcurvereply)
- ` anyOf 2 ` — ` null `

### Structure: ` faces `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` finish_options `

- ` anyOf 1 ` — [` FinishOptions `](#output-json-schema-type-finishoptions)
- ` anyOf 2 ` — ` null `

### Structure: ` frozen `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` interpolate `

- ` anyOf 1 ` — [` InterpolateReply `](#output-json-schema-type-interpolatereply)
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

### Structure: ` pull `

- ` anyOf 1 ` — [` PullReply `](#output-json-schema-type-pullreply)
- ` anyOf 2 ` — ` null `

### Structure: ` result `

- ` anyOf 1 ` — [` ResultKind `](#output-json-schema-type-resultkind)
- ` anyOf 2 ` — ` null `

### Structure: ` spun_edges `

- ` Array item ` — ` array ` of (` integer `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` weld `

- ` anyOf 1 ` — [` WeldReply `](#output-json-schema-type-weldreply)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type EditCurveReply

` object `

The curve of Edit by Curve: \`edit\_curve\` in the reply of \`form.prototype.edit\_curve\` and of its preview.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closed ` | ` boolean ` | Yes | The chain goes on from its last point to its first. |  |
| ` curve ` | ` array ` of (` array ` of (` number `)) | Yes | The curve as a polyline (mm), from the first handle; a closed curve ends where it begins. |  |
| ` handles ` | ` array ` of (` array ` of (` number `)) | Yes | The handles the curve passes through (mm), in the chain's order. |  |
| ` held ` | ` array ` of (` integer `) | Yes | Points of the chain that the curve does not move: frozen points and the fixed rim of a Form Surface. A frozen point keeps its control point, as in every edit; the surface there still follows the points moved beside it, with \`points: surface\` too. |  |
| ` stations ` | ` array ` of (` integer `) | Yes | For each handle, the index in \`vertices\` of the point whose place along the chain it has. |  |
| ` vertices ` | ` array ` of (` integer `) | Yes | The chain's points in order, by ID. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FinishOptions

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` operation ` | ` string \| null ` | No |  |  |
| ` result ` | [` ResultKind `](#output-json-schema-type-resultkind) \| ` null ` | No | What Finish makes. Kept on the Form itself, not among the staged options. |  |
| ` tolerance ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type InterpolateReply

` object `

What an Interpolate did: \`interpolate\` in the reply of \`form.prototype.interpolate\` and of its preview.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` before ` | ` number ` | Yes | How far the surface was from the worst of the points before (mm). | format: ` "double" ` |
| ` deviation ` | ` number ` | Yes | The largest distance left between the surface and one of the points (mm), at most 1e-6. | format: ` "double" ` |
| ` held ` | ` integer ` | Yes | How many of the given points and their partners are frozen: they stay where they were, and the surface is not solved for them. | minimum: ` 0 `; format: ` "uint" ` |
| ` largest_move ` | ` number ` | Yes | The farthest a control point went (mm). | format: ` "double" ` |
| ` moved ` | ` integer ` | Yes | How many control points moved. | minimum: ` 0 `; format: ` "uint" ` |
| ` points ` | ` integer ` | Yes | How many points the surface now passes through: the given ones and their symmetry partners, without the frozen ones. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PullClearance

[` PullMeasured `](#output-json-schema-type-pullmeasured) \| [` PullNotMeasured `](#output-json-schema-type-pullnotmeasured)

How the evaluated Form stands against the target after a Pull.

- ` anyOf 1 ` — [` PullMeasured `](#output-json-schema-type-pullmeasured)
- ` anyOf 2 ` — [` PullNotMeasured `](#output-json-schema-type-pullnotmeasured)

#### Output JSON Schema type PullMeasured

` object `

The part of the Form the pull moves, judged over its whole evaluated surface.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | Yes | Where that was measured (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` largest_raise ` | ` number ` | Yes | The largest of those raises (mm); 0 with none. | format: ` "double" ` |
| ` looks ` | ` integer ` | Yes | The work spent, of the kernel's limit for one pull. | minimum: ` 0 `; format: ` "uint" ` |
| ` minimum ` | ` number \| null ` | Yes | The smallest signed distance from the target's material measured on the part (mm). | format: ` "double" ` |
| ` offset ` | ` number ` | Yes | The offset asked for (mm). | format: ` "double" ` |
| ` raised ` | ` integer ` | Yes | How many pulled points were raised beyond their offset. | minimum: ` 0 `; format: ` "uint" ` |
| ` reached ` | ` boolean ` | Yes | True only where the offset is proved for every point of the part (\`kept\`). |  |
| ` rest ` | [` PullStanding `](#output-json-schema-type-pullstanding) \| ` null ` | Yes | The rest of the Form, judged the same way; null where the pull moves all of it. |  |
| ` rounds ` | ` integer ` | Yes | How often the raise search looked at the whole part. | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerance ` | ` number ` | Yes | How much of the offset (mm) may be missing for \`kept\`. | format: ` "double" ` |
| ` verdict ` | [` PullVerdict `](#output-json-schema-type-pullverdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | [` PullReason `](#output-json-schema-type-pullreason) \| ` null ` | No | Why the verdict is \`unproven\` or \`not\_measured\`. |  |
| ` tried ` | [` PullTried `](#output-json-schema-type-pulltried) \| ` null ` | No | Raises that were tried and not kept: with them the offset was still measured to be missed, or one of them would have passed through a surface body (then \`minimum\` is null). |  |


#### Output JSON Schema type PullNotMeasured

` object `

A Form whose surface between the points is not measured: one with refinement, Match or a Form Surface.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` offset ` | ` number ` | Yes | The offset asked for (mm). | format: ` "double" ` |
| ` reached ` | ` boolean ` | Yes |  |  |
| ` reason ` | [` PullReason `](#output-json-schema-type-pullreason) | Yes |  |  |
| ` verdict ` | [` PullVerdict `](#output-json-schema-type-pullverdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PullReason

` string `

Why a verdict is \`unproven\` or \`not\_measured\`. \`work\_limit\`: the kernel's work limit for one pull was reached. \`target\_surface\`: a face of the target has a surface the proof does not bound, or no boundary (a whole sphere or torus without a loop). \`target\_tolerance\`: the target's own tolerance is too coarse for the offset's tolerance. \`side\`: the side of the target's material could not be decided at a place. \`sheet\`: a surface body without an offset, which has no side to keep to. \`failed\`: the kernel failed on the Form or the target. \`form\_kind\`: the Form has refinement, Match or is a Form Surface. enum: ` ["work_limit", "target_surface", "target_tolerance", "side", "sheet", "failed", "form_kind"] `


#### Output JSON Schema type PullReply

` object `

What a Pull did: \`pull\` in the reply of \`form.prototype.pull\` and of its preview.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clearance ` | [` PullClearance `](#output-json-schema-type-pullclearance) | Yes | How the evaluated Form stands against the target. |  |
| ` distance ` | ` array \| null ` | Yes | The smallest and the largest signed distance of the pulled points from the target's material now (mm); null where one of them could not be measured. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` largest_move ` | ` number ` | Yes | The farthest a pulled point went (mm). | format: ` "double" ` |
| ` offset ` | ` number ` | Yes | The offset asked for (mm). | format: ` "double" ` |
| ` points ` | ` array ` of (` array ` of (` number `)) | Yes | Where each of them is now (mm), in the order of \`vertices\`. |  |
| ` pulled ` | ` integer ` | Yes | How many points were pulled. | minimum: ` 0 `; format: ` "uint" ` |
| ` skipped ` | ` integer ` | Yes | How many selected points stay where they were. | minimum: ` 0 `; format: ` "uint" ` |
| ` skipped_points ` | ` array ` of ([` PullSkipped `](#output-json-schema-type-pullskipped)) | Yes | Each point that stays, with the reason. |  |
| ` vertices ` | ` array ` of (` integer `) | Yes | The pulled Form points, by id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PullSkip

` string `

Why a selected point was not pulled. \`unmeasured\`: the target could not be measured there. \`no\_direction\`: the Form has no normal there to pull along. \`no\_crossing\`: the line meets no face of the target. \`occluded\`: another face of the target lies in front of the picked ones along the line. \`out\_of\_reach\`: it would land farther away than \`max\_distance\`. \`unclassified\`: the kernel could not tell the target's inside from its outside there. \`touching\`: the line only touches the target. \`no\_normal\`: the target has no normal at the point lying on it. \`offset\_unreachable\`: no place at the offset was found (a gap too narrow, a line along a face, or a way that passes through the target before it comes to the offset: the place found lies behind a thin part of it). \`across\_sheet\`: the place at the offset lies across a surface body, so the point would change sides. \`mirror\_plane\`: the point lies on the Form's mirror plane and stays on it, and its place at the offset is straight off the plane, so the plane lets it go nowhere (a point the plane lets go part of its way is pulled that far, and \`distance\` tells how far from the target the pulled points are). \`locked\`: a point of a Form Surface's fixed rim. \`frozen\`: a frozen point, which edits leave where it is; unfreeze it to pull it. enum: ` ["unmeasured", "no_direction", "no_crossing", "occluded", "out_of_reach", "unclassified", "touching", "no_normal", "offset_unreachable", "across_sheet", "mirror_plane", "locked", "frozen"] `


#### Output JSON Schema type PullSkipped

` object `

A selected point a Pull left where it was.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` reason ` | [` PullSkip `](#output-json-schema-type-pullskip) | Yes |  |  |
| ` vertex ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` distance ` | ` number \| null ` | No | With \`offset\_unreachable\`: the signed distance from the target's material (mm) where the point came nearest the offset; left out where its way passes through the target before it comes to the offset. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PullStanding

` object `

How a part of the Form stands against the target.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | Yes | Where that was measured (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` minimum ` | ` number \| null ` | Yes | The smallest signed distance from the target's material measured on the part (mm). | format: ` "double" ` |
| ` reached ` | ` boolean ` | Yes | True only where the offset is proved for every point of the part (\`kept\`). |  |
| ` verdict ` | [` PullVerdict `](#output-json-schema-type-pullverdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | [` PullReason `](#output-json-schema-type-pullreason) \| ` null ` | No | Why the verdict is \`unproven\` or \`not\_measured\`. |  |


#### Output JSON Schema type PullTried

` object `

Raises a Pull tried and did not keep.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` largest_raise ` | ` number ` | Yes | The largest of them (mm). | format: ` "double" ` |
| ` minimum ` | ` number \| null ` | Yes | The smallest distance measured with them (mm); null where they were not made, because one of them would have passed through a surface body. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PullVerdict

` string `

\`kept\` is proved for the whole part, \`broken\` is measured at \`at\`; \`unproven\` is neither; \`not\_measured\` where there is nothing to prove against. enum: ` ["kept", "broken", "unproven", "not_measured"] `


#### Output JSON Schema type ResultKind

` string `

What a Form makes when it is finished: a solid (its cage must be closed) or a surface body. enum: ` ["solid", "surface"] `


#### Output JSON Schema type WeldReply

` object `

What a Weld within a distance joined: \`weld\` in the reply of \`form.prototype.topology\` and \`form.prototype.weld\`, and of their previews. \`points\` points became \`into\` points.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` into ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` points ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "EditCurveReply": {
      "description": "The curve of Edit by Curve: `edit_curve` in the reply of `form.prototype.edit_curve` and of\nits preview.",
      "properties": {
        "closed": {
          "description": "The chain goes on from its last point to its first.",
          "type": "boolean"
        },
        "curve": {
          "description": "The curve as a polyline (mm), from the first handle; a closed curve ends where it begins.",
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
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "handles": {
          "description": "The handles the curve passes through (mm), in the chain's order.",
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
        },
        "held": {
          "description": "Points of the chain that the curve does not move: frozen points and the fixed rim of a\nForm Surface. A frozen point keeps its control point, as in every edit; the surface there\nstill follows the points moved beside it, with `points: surface` too.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "stations": {
          "description": "For each handle, the index in `vertices` of the point whose place along the chain it has.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "vertices": {
          "description": "The chain's points in order, by ID.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "vertices",
        "closed",
        "handles",
        "stations",
        "curve",
        "held"
      ],
      "type": "object"
    },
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
        "result": {
          "anyOf": [
            {
              "$ref": "#/$defs/ResultKind"
            },
            {
              "type": "null"
            }
          ],
          "description": "What Finish makes. Kept on the Form itself, not among the staged options."
        },
        "tolerance": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "InterpolateReply": {
      "description": "What an Interpolate did: `interpolate` in the reply of `form.prototype.interpolate` and of its\npreview.",
      "properties": {
        "before": {
          "description": "How far the surface was from the worst of the points before (mm).",
          "format": "double",
          "type": "number"
        },
        "deviation": {
          "description": "The largest distance left between the surface and one of the points (mm), at most 1e-6.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "held": {
          "description": "How many of the given points and their partners are frozen: they stay where they were, and\nthe surface is not solved for them.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "largest_move": {
          "description": "The farthest a control point went (mm).",
          "format": "double",
          "type": "number"
        },
        "moved": {
          "description": "How many control points moved.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "points": {
          "description": "How many points the surface now passes through: the given ones and their symmetry\npartners, without the frozen ones.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "points",
        "held",
        "moved",
        "largest_move",
        "before",
        "deviation"
      ],
      "type": "object"
    },
    "PullClearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/PullMeasured"
        },
        {
          "$ref": "#/$defs/PullNotMeasured"
        }
      ],
      "description": "How the evaluated Form stands against the target after a Pull."
    },
    "PullMeasured": {
      "description": "The part of the Form the pull moves, judged over its whole evaluated surface.",
      "properties": {
        "at": {
          "description": "Where that was measured (mm).",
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
        "largest_raise": {
          "description": "The largest of those raises (mm); 0 with none.",
          "format": "double",
          "type": "number"
        },
        "looks": {
          "description": "The work spent, of the kernel's limit for one pull.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "minimum": {
          "description": "The smallest signed distance from the target's material measured on the part (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "offset": {
          "description": "The offset asked for (mm).",
          "format": "double",
          "type": "number"
        },
        "raised": {
          "description": "How many pulled points were raised beyond their offset.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "reached": {
          "description": "True only where the offset is proved for every point of the part (`kept`).",
          "type": "boolean"
        },
        "reason": {
          "anyOf": [
            {
              "$ref": "#/$defs/PullReason"
            },
            {
              "type": "null"
            }
          ],
          "description": "Why the verdict is `unproven` or `not_measured`."
        },
        "rest": {
          "anyOf": [
            {
              "$ref": "#/$defs/PullStanding"
            },
            {
              "type": "null"
            }
          ],
          "description": "The rest of the Form, judged the same way; null where the pull moves all of it."
        },
        "rounds": {
          "description": "How often the raise search looked at the whole part.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "tolerance": {
          "description": "How much of the offset (mm) may be missing for `kept`.",
          "format": "double",
          "type": "number"
        },
        "tried": {
          "anyOf": [
            {
              "$ref": "#/$defs/PullTried"
            },
            {
              "type": "null"
            }
          ],
          "description": "Raises that were tried and not kept: with them the offset was still measured to be\nmissed, or one of them would have passed through a surface body (then `minimum` is null)."
        },
        "verdict": {
          "$ref": "#/$defs/PullVerdict"
        }
      },
      "required": [
        "verdict",
        "reached",
        "minimum",
        "at",
        "offset",
        "tolerance",
        "rounds",
        "raised",
        "largest_raise",
        "looks",
        "rest"
      ],
      "type": "object"
    },
    "PullNotMeasured": {
      "description": "A Form whose surface between the points is not measured: one with refinement, Match or a\nForm Surface.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "offset": {
          "description": "The offset asked for (mm).",
          "format": "double",
          "type": "number"
        },
        "reached": {
          "type": "boolean"
        },
        "reason": {
          "$ref": "#/$defs/PullReason"
        },
        "verdict": {
          "$ref": "#/$defs/PullVerdict"
        }
      },
      "required": [
        "verdict",
        "reached",
        "reason",
        "offset"
      ],
      "type": "object"
    },
    "PullReason": {
      "description": "Why a verdict is `unproven` or `not_measured`. `work_limit`: the kernel's work limit for one\npull was reached. `target_surface`: a face of the target has a surface the proof does not\nbound, or no boundary (a whole sphere or torus without a loop). `target_tolerance`: the target's own tolerance is too coarse for the offset's\ntolerance. `side`: the side of the target's material could not be decided at a place.\n`sheet`: a surface body without an offset, which has no side to keep to. `failed`: the kernel\nfailed on the Form or the target. `form_kind`: the Form has refinement, Match or is a Form\nSurface.",
      "enum": [
        "work_limit",
        "target_surface",
        "target_tolerance",
        "side",
        "sheet",
        "failed",
        "form_kind"
      ],
      "type": "string"
    },
    "PullReply": {
      "description": "What a Pull did: `pull` in the reply of `form.prototype.pull` and of its preview.",
      "properties": {
        "clearance": {
          "$ref": "#/$defs/PullClearance",
          "description": "How the evaluated Form stands against the target."
        },
        "distance": {
          "description": "The smallest and the largest signed distance of the pulled points from the target's\nmaterial now (mm); null where one of them could not be measured.",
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
        "largest_move": {
          "description": "The farthest a pulled point went (mm).",
          "format": "double",
          "type": "number"
        },
        "offset": {
          "description": "The offset asked for (mm).",
          "format": "double",
          "type": "number"
        },
        "points": {
          "description": "Where each of them is now (mm), in the order of `vertices`.",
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
        },
        "pulled": {
          "description": "How many points were pulled.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "skipped": {
          "description": "How many selected points stay where they were.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "skipped_points": {
          "description": "Each point that stays, with the reason.",
          "items": {
            "$ref": "#/$defs/PullSkipped"
          },
          "type": "array"
        },
        "vertices": {
          "description": "The pulled Form points, by id.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "vertices",
        "points",
        "pulled",
        "skipped",
        "skipped_points",
        "largest_move",
        "offset",
        "distance",
        "clearance"
      ],
      "type": "object"
    },
    "PullSkip": {
      "description": "Why a selected point was not pulled. `unmeasured`: the target could not be measured there.\n`no_direction`: the Form has no normal there to pull along. `no_crossing`: the line meets no\nface of the target. `occluded`: another face of the target lies in front of the picked ones\nalong the line. `out_of_reach`: it would land farther away than `max_distance`.\n`unclassified`: the kernel could not tell the target's inside from its outside there.\n`touching`: the line only touches the target. `no_normal`: the target has no normal at the\npoint lying on it. `offset_unreachable`: no place at the offset was found (a gap too narrow,\na line along a face, or a way that passes through the target before it comes to the\noffset: the place found lies behind a thin part of it). `across_sheet`: the place at the offset lies across a surface body, so the point\nwould change sides. `mirror_plane`: the point lies on the Form's mirror plane and stays on\nit, and its place at the offset is straight off the plane, so the plane lets it go nowhere\n(a point the plane lets go part of its way is pulled that far, and `distance` tells how far\nfrom the target the pulled points are). `locked`: a point of a Form Surface's\nfixed rim. `frozen`: a frozen point, which edits leave where it is; unfreeze it to pull it.",
      "enum": [
        "unmeasured",
        "no_direction",
        "no_crossing",
        "occluded",
        "out_of_reach",
        "unclassified",
        "touching",
        "no_normal",
        "offset_unreachable",
        "across_sheet",
        "mirror_plane",
        "locked",
        "frozen"
      ],
      "type": "string"
    },
    "PullSkipped": {
      "description": "A selected point a Pull left where it was.",
      "properties": {
        "distance": {
          "description": "With `offset_unreachable`: the signed distance from the target's material (mm) where the\npoint came nearest the offset; left out where its way passes through the target before\nit comes to the offset.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "$ref": "#/$defs/PullSkip"
        },
        "vertex": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "vertex",
        "reason"
      ],
      "type": "object"
    },
    "PullStanding": {
      "description": "How a part of the Form stands against the target.",
      "properties": {
        "at": {
          "description": "Where that was measured (mm).",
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
        "minimum": {
          "description": "The smallest signed distance from the target's material measured on the part (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "reached": {
          "description": "True only where the offset is proved for every point of the part (`kept`).",
          "type": "boolean"
        },
        "reason": {
          "anyOf": [
            {
              "$ref": "#/$defs/PullReason"
            },
            {
              "type": "null"
            }
          ],
          "description": "Why the verdict is `unproven` or `not_measured`."
        },
        "verdict": {
          "$ref": "#/$defs/PullVerdict"
        }
      },
      "required": [
        "verdict",
        "reached",
        "minimum",
        "at"
      ],
      "type": "object"
    },
    "PullTried": {
      "description": "Raises a Pull tried and did not keep.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "largest_raise": {
          "description": "The largest of them (mm).",
          "format": "double",
          "type": "number"
        },
        "minimum": {
          "description": "The smallest distance measured with them (mm); null where they were not made, because\none of them would have passed through a surface body.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "minimum",
        "largest_raise"
      ],
      "type": "object"
    },
    "PullVerdict": {
      "description": "`kept` is proved for the whole part, `broken` is measured at `at`; `unproven` is neither;\n`not_measured` where there is nothing to prove against.",
      "enum": [
        "kept",
        "broken",
        "unproven",
        "not_measured"
      ],
      "type": "string"
    },
    "ResultKind": {
      "description": "What a Form makes when it is finished: a solid (its cage must be closed) or a surface body.",
      "enum": [
        "solid",
        "surface"
      ],
      "type": "string"
    },
    "WeldReply": {
      "description": "What a Weld within a distance joined: `weld` in the reply of `form.prototype.topology` and\n`form.prototype.weld`, and of their previews. `points` points became `into` points.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "into": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "points": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "points",
        "into"
      ],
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
    "edit_curve": {
      "anyOf": [
        {
          "$ref": "#/$defs/EditCurveReply"
        },
        {
          "type": "null"
        }
      ],
      "description": "The curve of Edit by Curve, in its own reply and in its preview's: its handles, the\nchain's points in order and the curve to draw."
    },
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
    "frozen": {
      "description": "Frozen points: logical point IDs that edits leave where they are.",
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
    "hierarchy": true,
    "imported": true,
    "interpolate": {
      "anyOf": [
        {
          "$ref": "#/$defs/InterpolateReply"
        },
        {
          "type": "null"
        }
      ],
      "description": "What Interpolate did, in its own reply and in its preview's: how many points the surface\nnow passes through, how far they moved and what is left."
    },
    "isolated": {
      "description": "Only the active Form is shown while sculpting.",
      "type": [
        "boolean",
        "null"
      ]
    },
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
    "make_circular": {
      "description": "What Make Circular did: groups (of one point per sector), fixed (points on the axis), moved,\nlargest_move, mismatched, deviation."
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
    "pull": {
      "anyOf": [
        {
          "$ref": "#/$defs/PullReply"
        },
        {
          "type": "null"
        }
      ],
      "description": "What Pull did, in its own reply and in its preview's: the points it moved and left, and\nwhether the evaluated Form keeps the offset."
    },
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
    "result": {
      "anyOf": [
        {
          "$ref": "#/$defs/ResultKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "What Finish makes, solid or surface; null for a Form saved before the choice (a closed\ncage makes a solid, an open one a surface)."
    },
    "revision": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "spun_edges": {
      "description": "Where the edges turned by Spin Edge went, in the order they were given.",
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
    "symmetry": {
      "description": "The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off,\nbut also with circular symmetry and a mirror about another plane, an offset one included.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "symmetry_axis": {
      "description": "The axis of circular symmetry: {origin, dir, sectors}, origin and dir in the editor's frame\n(mm); absent with a mirror or symmetry off."
    },
    "symmetry_off": {
      "description": "true when this Weld or Unweld, or its preview, turned symmetry off because the result can't\nkeep it; absent otherwise.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "symmetry_plane": {
      "description": "The mirror plane whenever the Form is mirrored (not with circular symmetry): {origin,\nnormal} in mm in the editor's frame."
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
    "vertex_creases": true,
    "weld": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldReply"
        },
        {
          "type": "null"
        }
      ],
      "description": "What a Weld within a distance joined, in its own reply and in its preview's."
    }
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
sketch and optional curves, or body and optional edges: source path; diameter?, section_density?:1..12, path_samples?:1..20. Overrides replace the segment list; zero diameter/samples inherit globals. start?, end?: soft|flat|round|point|open (soft), shape of the free ends; closed loops and junction ends ignore them. Round and Point reach one radius beyond the end of the path with their controls (the surface about 0.44 and 0.85 of a radius at one section segment); Soft and Flat end at it. regenerate?: false, required to replace a sculpted pipe cage.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.pipe",
  "label": "Form Pipe",
  "panel": "FORMS",
  "params": "sketch and optional curves, or body and optional edges: source path; diameter?, section_density?:1..12, path_samples?:1..20. Overrides replace the segment list; zero diameter/samples inherit globals. start?, end?: soft|flat|round|point|open (soft), shape of the free ends; closed loops and junction ends ignore them. Round and Point reach one radius beyond the end of the path with their controls (the surface about 0.44 and 0.85 of a radius at one section segment); Soft and Flat end at it. regenerate?: false, required to replace a sculpted pipe cage.",
  "ribbon": [
    {
      "group": "Forms",
      "in_menu": false,
      "label": "Form Pipe",
      "tab": "Surface"
    },
    {
      "group": "Create",
      "in_menu": false,
      "label": "Form Pipe",
      "tab": "Form"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SURFACE"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | output: modified |
| 0.74.0 | metadata changed | input: modified, output: modified |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
