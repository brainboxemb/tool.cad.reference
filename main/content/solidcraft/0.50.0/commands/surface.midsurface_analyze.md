{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.50.0",
  "title": "surface.midsurface_analyze",
  "type": "reference",
  "url": "/solidcraft/0.50.0/commands/surface.midsurface_analyze.html"
}

[Registry JSON](../../../../solidcraft/0.50.0/commands/surface.midsurface_analyze.json) · [Exact engine.describe JSON](../../../../solidcraft/0.50.0/describe/surface.midsurface_analyze.json)

## Input JSON Schema

Propose the mid-surface pairs of a thin-walled solid, without changing the design: each pair of faces that face each other across material, with its thickness, area, aspect, confidence and notes; every other face with the reason it is in no pair (a rim of a wall is accounted for); the wall thicknesses found, with a limit suggested for each; and what building the confident pairs would leave out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The solid, by name. |  |
| ` max_thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thickest wall to pair across. Default: the suggestion from a first look at the body. |  |
| ` min_aspect ` | ` number \| null ` | No | Walls whose span is less than this many times their thickness need a decision. Default: 5. | default: ` null `; format: ` "double" ` |
| ` min_thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thinnest wall to pair across. Default: 0. |  |


### Structure: ` max_thickness `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` min_thickness `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Propose the mid-surface pairs of a thin-walled solid, without changing the design: each pair\nof faces that face each other across material, with its thickness, area, aspect, confidence\nand notes; every other face with the reason it is in no pair (a rim of a wall is accounted\nfor); the wall thicknesses found, with a limit suggested for each; and what building the\nconfident pairs would leave out.",
  "properties": {
    "body": {
      "description": "The solid, by name.",
      "type": "string"
    },
    "max_thickness": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The thickest wall to pair across. Default: the suggestion from a first look at the body."
    },
    "min_aspect": {
      "default": null,
      "description": "Walls whose span is less than this many times their thickness need a decision. Default: 5.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "min_thickness": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The thinnest wall to pair across. Default: 0."
    }
  },
  "required": [
    "body"
  ],
  "title": "MidsurfaceAnalyzeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`surface.midsurface\_analyze\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body analysed. |  |
| ` clusters ` | ` array ` of ([` MidsurfaceCluster `](#output-json-schema-type-midsurfacecluster)) | Yes | The wall thicknesses found, thinnest first. |  |
| ` completeness ` | [` MidsurfaceCompleteness `](#output-json-schema-type-midsurfacecompleteness) | Yes | What building the confident pairs would cover. |  |
| ` leftovers ` | ` array ` of ([` MidsurfaceLeftover `](#output-json-schema-type-midsurfaceleftover)) | Yes | The faces in no pair, each with its reason; rims (the thin ends of paired walls) among them are accounted for by their pairs. |  |
| ` max_thickness ` | ` number ` | Yes | The thickness limit the analysis used: the thickest wall it pairs across, mm (the given \`max\_thickness\` or the suggestion), not a measured thickness (see \`pairs\`). | format: ` "double" ` |
| ` min_thickness ` | ` number ` | Yes | The thickness limit the analysis used: the thinnest wall it pairs across, mm. | format: ` "double" ` |
| ` pairs ` | ` array ` of ([` MidsurfacePair `](#output-json-schema-type-midsurfacepair)) | Yes | The pairs, in the order \`rim\` leftovers refer to. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` clusters `

- ` Array item ` — [` MidsurfaceCluster `](#output-json-schema-type-midsurfacecluster)

### Structure: ` leftovers `

- ` Array item ` — [` MidsurfaceLeftover `](#output-json-schema-type-midsurfaceleftover)

### Structure: ` pairs `

- ` Array item ` — [` MidsurfacePair `](#output-json-schema-type-midsurfacepair)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type MidsurfaceCluster

` object `

A wall thickness found among the confident pairs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area ` | ` number ` | Yes | The pairs' total area, mm². | format: ` "double" ` |
| ` pairs ` | ` integer ` | Yes | How many pairs. | minimum: ` 0 `; format: ` "uint" ` |
| ` suggested_limit ` | ` number ` | Yes | A \`max\_thickness\` that takes this wall thickness and thinner ones, and no thicker one. | format: ` "double" ` |
| ` thickness ` | ` number ` | Yes | The thickness, mm (the thinnest in the cluster). | format: ` "double" ` |
| ` up_to ` | ` number ` | Yes | The thickest in the cluster, mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MidsurfaceCompleteness

` object `

Where each face goes when the confident pairs are built.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` faces ` | ` integer ` | Yes | How many faces the body has. | minimum: ` 0 `; format: ` "uint" ` |
| ` paired ` | ` integer ` | Yes | Faces in the confident pairs. | minimum: ` 0 `; format: ` "uint" ` |
| ` rims ` | ` integer ` | Yes | Faces that are the thin ends of those walls. | minimum: ` 0 `; format: ` "uint" ` |
| ` uncovered ` | ` array ` of ([` MidsurfaceUncovered `](#output-json-schema-type-midsurfaceuncovered)) | Yes | Every other face, with its reason: nothing is left out silently. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MidsurfaceLeftover

` object `

A face in no pair.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | ` integer ` | Yes | The face's index in the body. | minimum: ` 0 `; format: ` "uint" ` |
| ` reason ` | ` string ` | Yes | \`rim\` (the thin end of a paired wall: accounted for), \`not\_plane\_or\_cylinder\`, \`out\_of\_range\` (a face looks back, \`gap\` mm away, past \`max\_thickness\`), \`too\_thin\` (a face looks back nearer than \`min\_thickness\`), \`no\_overlap\` (a face looks back within the limits but the two do not overlap), or \`no\_facing\_face\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` gap ` | ` number \| null ` | No | For \`out\_of\_range\`, \`too\_thin\` and \`no\_overlap\`: how far away the facing face is, mm. | format: ` "double" ` |
| ` pairs ` | ` array ` of (` integer `) | No | For \`rim\`: the pairs (indices into \`pairs\`) whose walls hold it. |  |


#### Output JSON Schema type MidsurfacePair

` object `

One proposed pair of faces.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area ` | ` number ` | Yes | The sheet's area before its joints are made, mm². | format: ` "double" ` |
| ` aspect ` | ` number ` | Yes | The square root of the area over the thickness: below \`min\_aspect\`, not shell-like. | format: ` "double" ` |
| ` confidence ` | ` string ` | Yes | \`high\` (built by default) or \`review\` (needs a decision: see \`notes\`). |  |
| ` coverage ` | ` number ` | Yes | The share of the smaller face the other covers, 0 to 1. | format: ` "double" ` |
| ` faces ` | ` array ` of (` integer `) | Yes | The two faces' indices in the body. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` filled_over ` | ` number ` | Yes | Openings that do not go straight through (in one face only, a boss's foot or a pocket; or closed or narrowing between the faces, a counterbored bore) the sheet is filled over, mm². | format: ` "double" ` |
| ` notes ` | ` array ` of (` string `) | Yes | Why the pair needs a decision, in words. |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | Yes | A point inside each face: what \`pairs\` takes to build this pair. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` round ` | ` boolean ` | Yes | Whether the wall is round (two coaxial cylinders). |  |
| ` thickness ` | ` number ` | Yes | The wall's thickness, mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MidsurfaceUncovered

` object `

A face that building the confident pairs leaves uncovered.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | ` integer ` | Yes | The face's index in the body. | minimum: ` 0 `; format: ` "uint" ` |
| ` why ` | ` string ` | Yes | Why, in words. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "MidsurfaceCluster": {
      "description": "A wall thickness found among the confident pairs.",
      "properties": {
        "area": {
          "description": "The pairs' total area, mm².",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "pairs": {
          "description": "How many pairs.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "suggested_limit": {
          "description": "A `max_thickness` that takes this wall thickness and thinner ones, and no thicker one.",
          "format": "double",
          "type": "number"
        },
        "thickness": {
          "description": "The thickness, mm (the thinnest in the cluster).",
          "format": "double",
          "type": "number"
        },
        "up_to": {
          "description": "The thickest in the cluster, mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "thickness",
        "up_to",
        "area",
        "pairs",
        "suggested_limit"
      ],
      "type": "object"
    },
    "MidsurfaceCompleteness": {
      "description": "Where each face goes when the confident pairs are built.",
      "properties": {
        "faces": {
          "description": "How many faces the body has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "paired": {
          "description": "Faces in the confident pairs.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "rims": {
          "description": "Faces that are the thin ends of those walls.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "uncovered": {
          "description": "Every other face, with its reason: nothing is left out silently.",
          "items": {
            "$ref": "#/$defs/MidsurfaceUncovered"
          },
          "type": "array"
        }
      },
      "required": [
        "faces",
        "paired",
        "rims",
        "uncovered"
      ],
      "type": "object"
    },
    "MidsurfaceLeftover": {
      "description": "A face in no pair.",
      "properties": {
        "face": {
          "description": "The face's index in the body.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap": {
          "description": "For `out_of_range`, `too_thin` and `no_overlap`: how far away the facing face is, mm.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "pairs": {
          "description": "For `rim`: the pairs (indices into `pairs`) whose walls hold it.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "reason": {
          "description": "`rim` (the thin end of a paired wall: accounted for), `not_plane_or_cylinder`,\n`out_of_range` (a face looks back, `gap` mm away, past `max_thickness`), `too_thin` (a face\nlooks back nearer than `min_thickness`), `no_overlap` (a face looks back within the limits\nbut the two do not overlap), or `no_facing_face`.",
          "type": "string"
        }
      },
      "required": [
        "face",
        "reason"
      ],
      "type": "object"
    },
    "MidsurfacePair": {
      "description": "One proposed pair of faces.",
      "properties": {
        "area": {
          "description": "The sheet's area before its joints are made, mm².",
          "format": "double",
          "type": "number"
        },
        "aspect": {
          "description": "The square root of the area over the thickness: below `min_aspect`, not shell-like.",
          "format": "double",
          "type": "number"
        },
        "confidence": {
          "description": "`high` (built by default) or `review` (needs a decision: see `notes`).",
          "type": "string"
        },
        "coverage": {
          "description": "The share of the smaller face the other covers, 0 to 1.",
          "format": "double",
          "type": "number"
        },
        "faces": {
          "description": "The two faces' indices in the body.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "filled_over": {
          "description": "Openings that do not go straight through (in one face only, a boss's foot or a pocket; or\nclosed or narrowing between the faces, a counterbored bore) the sheet is filled over, mm².",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "notes": {
          "description": "Why the pair needs a decision, in words.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "A point inside each face: what `pairs` takes to build this pair.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "round": {
          "description": "Whether the wall is round (two coaxial cylinders).",
          "type": "boolean"
        },
        "thickness": {
          "description": "The wall's thickness, mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "faces",
        "points",
        "thickness",
        "area",
        "coverage",
        "aspect",
        "confidence",
        "round",
        "filled_over",
        "notes"
      ],
      "type": "object"
    },
    "MidsurfaceUncovered": {
      "description": "A face that building the confident pairs leaves uncovered.",
      "properties": {
        "face": {
          "description": "The face's index in the body.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "why": {
          "description": "Why, in words.",
          "type": "string"
        }
      },
      "required": [
        "face",
        "why"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `surface.midsurface_analyze` returns.",
  "properties": {
    "body": {
      "description": "The body analysed.",
      "type": "string"
    },
    "clusters": {
      "description": "The wall thicknesses found, thinnest first.",
      "items": {
        "$ref": "#/$defs/MidsurfaceCluster"
      },
      "type": "array"
    },
    "completeness": {
      "$ref": "#/$defs/MidsurfaceCompleteness",
      "description": "What building the confident pairs would cover."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "leftovers": {
      "description": "The faces in no pair, each with its reason; rims (the thin ends of paired walls) among\nthem are accounted for by their pairs.",
      "items": {
        "$ref": "#/$defs/MidsurfaceLeftover"
      },
      "type": "array"
    },
    "max_thickness": {
      "description": "The thickness limit the analysis used: the thickest wall it pairs across, mm (the given\n`max_thickness` or the suggestion), not a measured thickness (see `pairs`).",
      "format": "double",
      "type": "number"
    },
    "min_thickness": {
      "description": "The thickness limit the analysis used: the thinnest wall it pairs across, mm.",
      "format": "double",
      "type": "number"
    },
    "pairs": {
      "description": "The pairs, in the order `rim` leftovers refer to.",
      "items": {
        "$ref": "#/$defs/MidsurfacePair"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "body",
    "max_thickness",
    "min_thickness",
    "pairs",
    "leftovers",
    "clusters",
    "completeness"
  ],
  "title": "MidsurfaceAnalysis",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body; max_thickness?: expr (default: the suggestion from a first look); min_thickness?: expr (default 0); min_aspect?: number (default 5). Read-only: the proposed pairs (faces, points, thickness, area, coverage, aspect, confidence high|review, notes), the faces in no pair with their reasons (a rim of a wall is accounted for), the wall thicknesses found with a suggested max_thickness each, and what building the confident pairs leaves out
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_offset",
  "id": "surface.midsurface_analyze",
  "label": "Midsurface Analysis",
  "panel": "",
  "params": "body; max_thickness?: expr (default: the suggestion from a first look); min_thickness?: expr (default 0); min_aspect?: number (default 5). Read-only: the proposed pairs (faces, points, thickness, area, coverage, aspect, confidence high|review, notes), the faces in no pair with their reasons (a rim of a wall is accounted for), the wall thicknesses found with a suggested max_thickness each, and what building the confident pairs leaves out",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/surface.midsurface_analyze.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/surface.midsurface_analyze.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/surface.midsurface_analyze.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/surface.midsurface_analyze.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/surface.midsurface_analyze.md) | metadata changed | input: modified, output: modified |
| [0.52.0](../../0.52.0/commands/surface.midsurface_analyze.md) | unchanged | unchanged |
| 0.50.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
