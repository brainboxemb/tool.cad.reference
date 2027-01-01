{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.control_net_check",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.control_net_check.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.control_net_check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.control_net_check.json)

## Input JSON Schema

The findings on a face's control net that hints are made from: nearly coincident control points, uneven creases and knots that can be removed within the tolerance. Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object ` | Yes | The face: a point \[x,y,z\] on it, \`\{"name": face name\}\` or \`\{"index": k\}\`. |  |
| ` body ` | ` string \| null ` | No | The body (needed with \`\{"index": k\}\`; else it narrows a point or a name to its faces). | default: ` null `; minLength: ` 1 ` |
| ` preset ` | ` enum ` | No | The tolerance by name: \`print\` (0.2 mm, the default) or \`machine\` (0.05 mm). | default: ` null `; enum: ` ["print", "machine", null] ` |
| ` tolerance_mm ` | ` number \| null ` | No | A typed tolerance in mm, instead of \`preset\`. | default: ` null `; maximum: ` 100.0 `; exclusiveMinimum: ` 0 ` |


### Structure: ` face `

- ` oneOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` oneOf 2 ` — ` object `
    - ` name ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
- ` oneOf 3 ` — ` object `
    - ` index ` — ` integer ` (required in this object): minimum: ` 0 `

### Referenced types

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The findings on a face's control net that hints are made from: nearly coincident control\npoints, uneven creases and knots that can be removed within the tolerance. Read-only.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body (needed with `{\"index\": k}`; else it narrows a point or a name to its faces).",
      "minLength": 1,
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "description": "The face: a point [x,y,z] on it, `{\"name\": face name}` or `{\"index\": k}`.",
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
        },
        {
          "additionalProperties": false,
          "properties": {
            "index": {
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "index"
          ],
          "type": "object"
        }
      ]
    },
    "preset": {
      "default": null,
      "description": "The tolerance by name: `print` (0.2 mm, the default) or `machine` (0.05 mm).",
      "enum": [
        "print",
        "machine",
        null
      ]
    },
    "tolerance_mm": {
      "default": null,
      "description": "A typed tolerance in mm, instead of `preset`.",
      "exclusiveMinimum": 0,
      "maximum": 100.0,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "face"
  ],
  "title": "NetCheckParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.control\_net\_check\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` face ` | ` integer ` | Yes | The face's index in the body. | minimum: ` 0 `; format: ` "uint" ` |
| ` face_name ` | ` string \| null ` | Yes | The face's name, when it has one. |  |
| ` findings ` | ` array ` of ([` NetFinding `](#output-json-schema-type-netfinding)) | Yes | Every finding: nearly coincident points, then uneven creases, then removable knots. |  |
| ` near_truncated ` | ` boolean ` | Yes | Whether more points nearly coincide than are listed. |  |
| ` net ` | [` CheckedNet `](#output-json-schema-type-checkednet) | Yes |  |  |
| ` skipped ` | ` array ` of ([` SkippedCheck `](#output-json-schema-type-skippedcheck)) | Yes |  |  |
| ` thresholds ` | [` CheckThresholds `](#output-json-schema-type-checkthresholds) | Yes |  |  |
| ` tolerance ` | [` CheckTolerance `](#output-json-schema-type-checktolerance) | Yes |  |  |
| ` version ` | ` integer ` | Yes | The reply's version (\[\`CHECK\_VERSION\`\]). | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` findings `

- ` Array item ` — [` NetFinding `](#output-json-schema-type-netfinding)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` skipped `

- ` Array item ` — [` SkippedCheck `](#output-json-schema-type-skippedcheck)

### Referenced types

#### Output JSON Schema type CheckThresholds

` object `

The distances the check measured the net with.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` crease_gap_mm ` | ` number ` | Yes | Two neighbouring lines whose points are this close or closer run close (a crease). | format: ` "double" ` |
| ` near_mm ` | ` number ` | Yes | Two points this close or closer nearly coincide (a share of the typical spacing). | format: ` "double" ` |
| ` typical_spacing_mm ` | ` number ` | Yes | The median distance between neighbouring control points. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CheckTolerance

` object `

The tolerance a check measured against.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mm ` | ` number ` | Yes | The tolerance in mm. | format: ` "double" ` |
| ` preset ` | [` TolerancePreset `](#output-json-schema-type-tolerancepreset) \| ` null ` | Yes | The preset it came from; null for a typed one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CheckedNet

` object `

The net a check read.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | [` Uv `](#output-json-schema-type-uv) | Yes |  |  |
| ` degree ` | [` Uv `](#output-json-schema-type-uv) | Yes |  |  |
| ` surface ` | [` NetSurface `](#output-json-schema-type-netsurface) | Yes |  |  |
| ` trimmed ` | ` boolean ` | Yes | Whether the face is less than its surface's whole natural box (the whole surface's net is checked). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CreaseFinding

` object `

Two neighbouring lines of the net that nearly meet along a run, but unevenly: a gap sticks out of its neighbours' (a slipped point) or the gaps shrink and grow again.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The midpoint of the run's middle gap, in the world frame. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` direction ` | [` LineDirection `](#output-json-schema-type-linedirection) | Yes |  |  |
| ` gaps ` | ` array ` of ([` CreaseGap `](#output-json-schema-type-creasegap)) | Yes |  |  |
| ` id ` | ` string ` | Yes | Stable while the net is unchanged: \`uneven\_crease:u2-3:0-7\` (direction, lines, run). |  |
| ` knot ` | [` CreaseKnot `](#output-json-schema-type-creaseknot) | Yes |  |  |
| ` law ` | [` CreaseLaw `](#output-json-schema-type-creaselaw) | Yes |  |  |
| ` lines ` | ` array ` of (` integer `) | Yes | The two lines' indices. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` outliers ` | ` array ` of ([` CreaseOutlier `](#output-json-schema-type-creaseoutlier)) | Yes |  |  |
| ` run ` | ` array ` of (` integer `) | Yes | The first and last index along the run. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` turns ` | ` integer ` | Yes | How often the gaps (outliers left out) turn from shrinking to growing or back. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CreaseGap

` object `

One gap of a crease run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` gap_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` index ` | ` integer ` | Yes | The index along the run. | minimum: ` 0 `; format: ` "uint" ` |
| ` position_mm ` | ` number ` | Yes | The distance along the run from its start. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CreaseKnot

` object `

Where a sharp crease knot would go.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` multiplicity ` | ` integer ` | Yes | The multiplicity of a sharp crease (the degree that way). | minimum: ` 0 `; format: ` "uint" ` |
| ` value ` | ` number ` | Yes | The parameter in the run's \`direction\`. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CreaseLaw

` object `

The monotonic law a run's gaps keep (outliers left out). No curve is fitted: a crease that is hard along part of the run and then fades smoothly is a design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` end_mm ` | ` number ` | Yes | The last gap kept. | format: ` "double" ` |
| ` hard ` | ` array \| null ` | Yes | The first and last index along the run of the hard stretch (gaps of at most a tenth of \`crease\_gap\_mm\`) at the run's start or end; null for none. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` start_mm ` | ` number ` | Yes | The first gap kept. | format: ` "double" ` |
| ` trend ` | [` LawTrend `](#output-json-schema-type-lawtrend) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CreaseOutlier

` object `

A gap off its run's law.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` across_mm ` | ` number ` | Yes | The part across the run. | format: ` "double" ` |
| ` along_mm ` | ` number ` | Yes | The part along the run of the gap's difference from its neighbours'. | format: ` "double" ` |
| ` along_run ` | ` boolean ` | Yes | Whether the point slipped along the run rather than across it. |  |
| ` gap_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` law_gap_mm ` | ` number ` | Yes | The gap the law expects there: between its kept neighbours' gaps, by position. | format: ` "double" ` |
| ` off_mm ` | ` number ` | Yes | How far the gap is off the law. | format: ` "double" ` |
| ` point ` | ` array ` of (` integer `) | Yes | The point of the two that is off its line's course, \`\[i, j\]\`: the one to move back. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type KnotRemoved

` object `

A knot value removed, and how many times.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` times ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type KnotsFinding

` object `

Knots the kernel can remove together while the surface stays within the tolerance.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bound_mm ` | ` number ` | Yes | The kernel's certified bound of how far the surface moves anywhere. | format: ` "double" ` |
| ` count_after ` | [` Uv `](#output-json-schema-type-uv) | Yes | The control points along u and v after the removal. |  |
| ` id ` | ` string ` | Yes | Stable while the net is unchanged: \`removable\_knots\`. |  |
| ` points_after ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` points_before ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` removed ` | [` Uv2 `](#output-json-schema-type-uv2) | Yes | The knots removed from each knot vector. |  |
| ` tolerance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LawTrend

` "steady" ` \| ` "rising" ` \| ` "falling" ` \| ` "turning" `

Which way a run's gaps (outliers left out) go along it.

- ` oneOf 1 ` — ` "steady" `: No step that counts: an even crease.
- ` oneOf 2 ` — ` "rising" `: Never shrinking: the crease softens along the run.
- ` oneOf 3 ` — ` "falling" `: Never growing: the crease sharpens along the run.
- ` oneOf 4 ` — ` "turning" `: Shrinking and growing again: the crease comes and goes.

#### Output JSON Schema type LineDirection

` "u" ` \| ` "v" `

Which index two neighbouring lines of the net differ in.

- ` oneOf 1 ` — ` "u" `: Two u indices (rows): the run goes along v.
- ` oneOf 2 ` — ` "v" `: Two v indices (columns): the run goes along u.

#### Output JSON Schema type NearFinding

` object `

Two control points that nearly coincide.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Their midpoint, in the world frame. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` distance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` id ` | ` string ` | Yes | Stable while the net is unchanged: \`near\_coincident:i.j-k.l\`. |  |
| ` join_moves_at_most_mm ` | ` number \| null ` | Yes | How far the surface moves at most when the two are joined at their midpoint; null for a rational surface. | format: ` "double" ` |
| ` points ` | ` array ` of (` array ` of (` integer `)) | Yes | The two points, \`\[\[i, j\], \[k, l\]\]\` (u index, v index). | minItems: ` 2 `; maxItems: ` 2 ` |
| ` within_tolerance ` | ` boolean \| null ` | Yes | Whether that stays within the tolerance; null for a rational surface. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NetFinding

[` NearFinding `](#output-json-schema-type-nearfinding) \| [` CreaseFinding `](#output-json-schema-type-creasefinding) \| [` KnotsFinding `](#output-json-schema-type-knotsfinding)

One finding on a control net, by its \`kind\`.

- ` oneOf 1 ` — [` NearFinding `](#output-json-schema-type-nearfinding)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "near_coincident" ` (required in this object)
- ` oneOf 2 ` — [` CreaseFinding `](#output-json-schema-type-creasefinding)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "uneven_crease" ` (required in this object)
- ` oneOf 3 ` — [` KnotsFinding `](#output-json-schema-type-knotsfinding)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "removable_knots" ` (required in this object)

#### Output JSON Schema type NetSurface

` "spline" ` \| ` "rational_spline" `

The kind of B-spline surface a net places.

- ` oneOf 1 ` — ` "spline" `: Every weight 1.
- ` oneOf 2 ` — ` "rational_spline" `: Weighted points (\`weights\`).

#### Output JSON Schema type SkippedCheck

` object `

A check that was not run on this net, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` check ` | ` string ` | Yes | \`removable\_knots\`. |  |
| ` reason ` | ` string ` | Yes | \`rational\`, \`unclamped\`, \`past\_tolerance\` or \`failed\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TolerancePreset

` "print" ` \| ` "machine" `

A named tolerance for the control net check.

- ` oneOf 1 ` — ` "print" `: 0.2 mm: what a 3D printer resolves.
- ` oneOf 2 ` — ` "machine" `: 0.05 mm: what a machine tool resolves.

#### Output JSON Schema type Uv

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` v ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Uv2

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` array ` of ([` KnotRemoved `](#output-json-schema-type-knotremoved)) | Yes |  |  |
| ` v ` | ` array ` of ([` KnotRemoved `](#output-json-schema-type-knotremoved)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CheckThresholds": {
      "description": "The distances the check measured the net with.",
      "properties": {
        "crease_gap_mm": {
          "description": "Two neighbouring lines whose points are this close or closer run close (a crease).",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "near_mm": {
          "description": "Two points this close or closer nearly coincide (a share of the typical spacing).",
          "format": "double",
          "type": "number"
        },
        "typical_spacing_mm": {
          "description": "The median distance between neighbouring control points.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "typical_spacing_mm",
        "near_mm",
        "crease_gap_mm"
      ],
      "type": "object"
    },
    "CheckTolerance": {
      "description": "The tolerance a check measured against.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "mm": {
          "description": "The tolerance in mm.",
          "format": "double",
          "type": "number"
        },
        "preset": {
          "anyOf": [
            {
              "$ref": "#/$defs/TolerancePreset"
            },
            {
              "type": "null"
            }
          ],
          "description": "The preset it came from; null for a typed one."
        }
      },
      "required": [
        "mm",
        "preset"
      ],
      "type": "object"
    },
    "CheckedNet": {
      "description": "The net a check read.",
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
        },
        "surface": {
          "$ref": "#/$defs/NetSurface"
        },
        "trimmed": {
          "description": "Whether the face is less than its surface's whole natural box (the whole surface's net is\nchecked).",
          "type": "boolean"
        }
      },
      "required": [
        "surface",
        "count",
        "degree",
        "trimmed"
      ],
      "type": "object"
    },
    "CreaseFinding": {
      "description": "Two neighbouring lines of the net that nearly meet along a run, but unevenly: a gap sticks\nout of its neighbours' (a slipped point) or the gaps shrink and grow again.",
      "properties": {
        "at": {
          "description": "The midpoint of the run's middle gap, in the world frame.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "direction": {
          "$ref": "#/$defs/LineDirection"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gaps": {
          "items": {
            "$ref": "#/$defs/CreaseGap"
          },
          "type": "array"
        },
        "id": {
          "description": "Stable while the net is unchanged: `uneven_crease:u2-3:0-7` (direction, lines, run).",
          "type": "string"
        },
        "knot": {
          "$ref": "#/$defs/CreaseKnot"
        },
        "law": {
          "$ref": "#/$defs/CreaseLaw"
        },
        "lines": {
          "description": "The two lines' indices.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "outliers": {
          "items": {
            "$ref": "#/$defs/CreaseOutlier"
          },
          "type": "array"
        },
        "run": {
          "description": "The first and last index along the run.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "turns": {
          "description": "How often the gaps (outliers left out) turn from shrinking to growing or back.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "id",
        "direction",
        "lines",
        "run",
        "gaps",
        "law",
        "outliers",
        "turns",
        "knot",
        "at"
      ],
      "type": "object"
    },
    "CreaseGap": {
      "description": "One gap of a crease run.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "format": "double",
          "type": "number"
        },
        "index": {
          "description": "The index along the run.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "position_mm": {
          "description": "The distance along the run from its start.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "index",
        "position_mm",
        "gap_mm"
      ],
      "type": "object"
    },
    "CreaseKnot": {
      "description": "Where a sharp crease knot would go.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "multiplicity": {
          "description": "The multiplicity of a sharp crease (the degree that way).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "value": {
          "description": "The parameter in the run's `direction`.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "multiplicity"
      ],
      "type": "object"
    },
    "CreaseLaw": {
      "description": "The monotonic law a run's gaps keep (outliers left out). No curve is fitted: a crease that is\nhard along part of the run and then fades smoothly is a design.",
      "properties": {
        "end_mm": {
          "description": "The last gap kept.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hard": {
          "description": "The first and last index along the run of the hard stretch (gaps of at most a tenth of\n`crease_gap_mm`) at the run's start or end; null for none.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "start_mm": {
          "description": "The first gap kept.",
          "format": "double",
          "type": "number"
        },
        "trend": {
          "$ref": "#/$defs/LawTrend"
        }
      },
      "required": [
        "trend",
        "start_mm",
        "end_mm",
        "hard"
      ],
      "type": "object"
    },
    "CreaseOutlier": {
      "description": "A gap off its run's law.",
      "properties": {
        "across_mm": {
          "description": "The part across the run.",
          "format": "double",
          "type": "number"
        },
        "along_mm": {
          "description": "The part along the run of the gap's difference from its neighbours'.",
          "format": "double",
          "type": "number"
        },
        "along_run": {
          "description": "Whether the point slipped along the run rather than across it.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "format": "double",
          "type": "number"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "law_gap_mm": {
          "description": "The gap the law expects there: between its kept neighbours' gaps, by position.",
          "format": "double",
          "type": "number"
        },
        "off_mm": {
          "description": "How far the gap is off the law.",
          "format": "double",
          "type": "number"
        },
        "point": {
          "description": "The point of the two that is off its line's course, `[i, j]`: the one to move back.",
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
        "index",
        "point",
        "gap_mm",
        "law_gap_mm",
        "off_mm",
        "along_mm",
        "across_mm",
        "along_run"
      ],
      "type": "object"
    },
    "KnotRemoved": {
      "description": "A knot value removed, and how many times.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "times": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "times"
      ],
      "type": "object"
    },
    "KnotsFinding": {
      "description": "Knots the kernel can remove together while the surface stays within the tolerance.",
      "properties": {
        "bound_mm": {
          "description": "The kernel's certified bound of how far the surface moves anywhere.",
          "format": "double",
          "type": "number"
        },
        "count_after": {
          "$ref": "#/$defs/Uv",
          "description": "The control points along u and v after the removal."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Stable while the net is unchanged: `removable_knots`.",
          "type": "string"
        },
        "points_after": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "points_before": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "removed": {
          "$ref": "#/$defs/Uv2",
          "description": "The knots removed from each knot vector."
        },
        "tolerance_mm": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "id",
        "removed",
        "points_before",
        "points_after",
        "count_after",
        "bound_mm",
        "tolerance_mm"
      ],
      "type": "object"
    },
    "LawTrend": {
      "description": "Which way a run's gaps (outliers left out) go along it.",
      "oneOf": [
        {
          "const": "steady",
          "description": "No step that counts: an even crease.",
          "type": "string"
        },
        {
          "const": "rising",
          "description": "Never shrinking: the crease softens along the run.",
          "type": "string"
        },
        {
          "const": "falling",
          "description": "Never growing: the crease sharpens along the run.",
          "type": "string"
        },
        {
          "const": "turning",
          "description": "Shrinking and growing again: the crease comes and goes.",
          "type": "string"
        }
      ]
    },
    "LineDirection": {
      "description": "Which index two neighbouring lines of the net differ in.",
      "oneOf": [
        {
          "const": "u",
          "description": "Two u indices (rows): the run goes along v.",
          "type": "string"
        },
        {
          "const": "v",
          "description": "Two v indices (columns): the run goes along u.",
          "type": "string"
        }
      ]
    },
    "NearFinding": {
      "description": "Two control points that nearly coincide.",
      "properties": {
        "at": {
          "description": "Their midpoint, in the world frame.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "distance_mm": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Stable while the net is unchanged: `near_coincident:i.j-k.l`.",
          "type": "string"
        },
        "join_moves_at_most_mm": {
          "description": "How far the surface moves at most when the two are joined at their midpoint; null for a\nrational surface.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "points": {
          "description": "The two points, `[[i, j], [k, l]]` (u index, v index).",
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
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "within_tolerance": {
          "description": "Whether that stays within the tolerance; null for a rational surface.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "points",
        "distance_mm",
        "at",
        "join_moves_at_most_mm",
        "within_tolerance"
      ],
      "type": "object"
    },
    "NetFinding": {
      "description": "One finding on a control net, by its `kind`.",
      "oneOf": [
        {
          "$ref": "#/$defs/NearFinding",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "near_coincident",
              "type": "string"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        },
        {
          "$ref": "#/$defs/CreaseFinding",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "uneven_crease",
              "type": "string"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        },
        {
          "$ref": "#/$defs/KnotsFinding",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "removable_knots",
              "type": "string"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        }
      ]
    },
    "NetSurface": {
      "description": "The kind of B-spline surface a net places.",
      "oneOf": [
        {
          "const": "spline",
          "description": "Every weight 1.",
          "type": "string"
        },
        {
          "const": "rational_spline",
          "description": "Weighted points (`weights`).",
          "type": "string"
        }
      ]
    },
    "SkippedCheck": {
      "description": "A check that was not run on this net, and why.",
      "properties": {
        "check": {
          "description": "`removable_knots`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "`rational`, `unclamped`, `past_tolerance` or `failed`.",
          "type": "string"
        }
      },
      "required": [
        "check",
        "reason"
      ],
      "type": "object"
    },
    "TolerancePreset": {
      "description": "A named tolerance for the control net check.",
      "oneOf": [
        {
          "const": "print",
          "description": "0.2 mm: what a 3D printer resolves.",
          "type": "string"
        },
        {
          "const": "machine",
          "description": "0.05 mm: what a machine tool resolves.",
          "type": "string"
        }
      ]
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
    "Uv2": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "items": {
            "$ref": "#/$defs/KnotRemoved"
          },
          "type": "array"
        },
        "v": {
          "items": {
            "$ref": "#/$defs/KnotRemoved"
          },
          "type": "array"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.control_net_check` returns.",
  "properties": {
    "body": {
      "description": "The body, by name.",
      "type": "string"
    },
    "face": {
      "description": "The face's index in the body.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "face_name": {
      "description": "The face's name, when it has one.",
      "type": [
        "string",
        "null"
      ]
    },
    "findings": {
      "description": "Every finding: nearly coincident points, then uneven creases, then removable knots.",
      "items": {
        "$ref": "#/$defs/NetFinding"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "near_truncated": {
      "description": "Whether more points nearly coincide than are listed.",
      "type": "boolean"
    },
    "net": {
      "$ref": "#/$defs/CheckedNet"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "skipped": {
      "items": {
        "$ref": "#/$defs/SkippedCheck"
      },
      "type": "array"
    },
    "thresholds": {
      "$ref": "#/$defs/CheckThresholds"
    },
    "tolerance": {
      "$ref": "#/$defs/CheckTolerance"
    },
    "version": {
      "description": "The reply's version ([`CHECK_VERSION`]).",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "version",
    "body",
    "face",
    "face_name",
    "tolerance",
    "net",
    "thresholds",
    "findings",
    "near_truncated",
    "skipped"
  ],
  "title": "NetCheckReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
face: [x,y,z] a point on the face | {"name": face name} | {"index": k} (needs `body`); body?: name; preset?: print (0.2 mm, the default) | machine (0.05 mm); tolerance_mm?: a typed tolerance instead (0 < t <= 100). -> findings on the control net of the B-spline surface the face lies on, each with a stable id and kind: near_coincident (two points much closer than the net's typical spacing: points, distance_mm, at, join_moves_at_most_mm, within_tolerance), uneven_crease (two neighbouring rows or columns that nearly meet along a run but unevenly: direction, lines, run, gaps, law {trend: steady|rising|falling|turning, start_mm, end_mm, hard: [first, last] | null}, outliers [{index, point, gap_mm, law_gap_mm, off_mm, along_mm, across_mm, along_run}], turns, knot {value, multiplicity}, at) and removable_knots (knots the kernel removes within the tolerance: removed {u,v}, points_before, points_after, count_after, bound_mm, the kernel's certified bound). Also tolerance, net, thresholds {typical_spacing_mm, near_mm, crease_gap_mm}, near_truncated and skipped checks with their reasons. Read-only; points in the world frame
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "spline_cv",
  "id": "inspect.control_net_check",
  "label": "Check Control Net",
  "panel": "",
  "params": "face: [x,y,z] a point on the face | {\"name\": face name} | {\"index\": k} (needs `body`); body?: name; preset?: print (0.2 mm, the default) | machine (0.05 mm); tolerance_mm?: a typed tolerance instead (0 < t <= 100). -> findings on the control net of the B-spline surface the face lies on, each with a stable id and kind: near_coincident (two points much closer than the net's typical spacing: points, distance_mm, at, join_moves_at_most_mm, within_tolerance), uneven_crease (two neighbouring rows or columns that nearly meet along a run but unevenly: direction, lines, run, gaps, law {trend: steady|rising|falling|turning, start_mm, end_mm, hard: [first, last] | null}, outliers [{index, point, gap_mm, law_gap_mm, off_mm, along_mm, across_mm, along_run}], turns, knot {value, multiplicity}, at) and removable_knots (knots the kernel removes within the tolerance: removed {u,v}, points_before, points_after, count_after, bound_mm, the kernel's certified bound). Also tolerance, net, thresholds {typical_spacing_mm, near_mm, crease_gap_mm}, near_truncated and skipped checks with their reasons. Read-only; points in the world frame",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
