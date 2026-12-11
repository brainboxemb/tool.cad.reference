{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "surface.midsurface_analyze",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/surface.midsurface_analyze.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/surface.midsurface_analyze.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/surface.midsurface_analyze.json)

## Input JSON Schema

Propose the mid-surface pairs of a thin-walled solid, without changing the design: each pair of faces that face each other across material, with its thickness, area, aspect, confidence and notes; every other face with the reason it is in no pair (a rim of a wall is accounted for); the wall thicknesses found, with a limit suggested for each; and what building the confident pairs would leave out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The solid, by name. |  |
| ` max_thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thickest wall to pair across. A wall is taken when its thickness (a drafted wall's thickest section, two faces tilted apart) is no more than this plus the analysis's tolerance (about a millionth of the body's size), so a wall reported a hair over it can still be taken. Default: the suggestion from a first look at the body. |  |
| ` min_aspect ` | ` number \| null ` | No | Walls whose span is less than this many times their thickness (a drafted wall's thickest) need a decision. Default: 5. | default: ` null `; format: ` "double" ` |
| ` min_thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thinnest wall to pair across. A wall is taken when its thickness (a drafted wall's thinnest section) is no less than this less the analysis's tolerance. Default: 0. |  |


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
      "description": "The thickest wall to pair across. A wall is taken when its thickness (a drafted wall's\nthickest section, two faces tilted apart) is no more than this plus the analysis's\ntolerance (about a millionth of the body's size), so a wall reported a hair over it can\nstill be taken. Default: the suggestion from a first look at the body."
    },
    "min_aspect": {
      "default": null,
      "description": "Walls whose span is less than this many times their thickness (a drafted wall's thickest)\nneed a decision. Default: 5.",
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
      "description": "The thinnest wall to pair across. A wall is taken when its thickness (a drafted wall's\nthinnest section) is no less than this less the analysis's tolerance. Default: 0."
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
| ` joints ` | ` array ` of ([` MidsurfaceJoint `](#output-json-schema-type-midsurfacejoint)) | Yes | Where a flat wall meets a round one, or two round walls meet, each two walls once: a proposed circle joint, meeting tangentially, or not joined and why (the build's warning says which joints a build made). |  |
| ` leftovers ` | ` array ` of ([` MidsurfaceLeftover `](#output-json-schema-type-midsurfaceleftover)) | Yes | The faces in no pair, each with its reason; rims (the thin ends of paired walls) among them are accounted for by their pairs. |  |
| ` max_thickness ` | ` number ` | Yes | The thickness limit the analysis used: the thickest wall it pairs across, mm (the given \`max\_thickness\` or the suggestion), not a measured thickness (see \`pairs\`). | format: ` "double" ` |
| ` min_thickness ` | ` number ` | Yes | The thickness limit the analysis used: the thinnest wall it pairs across, mm. | format: ` "double" ` |
| ` pairs ` | ` array ` of ([` MidsurfacePair `](#output-json-schema-type-midsurfacepair)) | Yes | The pairs, in the order \`rim\` leftovers refer to. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` clusters `

- ` Array item ` — [` MidsurfaceCluster `](#output-json-schema-type-midsurfacecluster)

### Structure: ` joints `

- ` Array item ` — [` MidsurfaceJoint `](#output-json-schema-type-midsurfacejoint)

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
| ` suggested_limit ` | ` number ` | Yes | A \`max\_thickness\` that takes this wall thickness and thinner ones and, where a limit can part them, no thicker one: short of the next thicker pair (more than the analysis's tolerance past it); where the next lies within that tolerance, the cluster's own (half as much again), which takes the next as well. | format: ` "double" ` |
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


#### Output JSON Schema type MidsurfaceJoint

` object `

Where a flat wall meets a round wall, or two round walls meet, and how the analysis proposes their sheets meet.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | ` string ` | Yes | \`circle\` (proposed: the flat wall is square to the round wall's axis, and a build of both pairs joins the sheets on the circle where the flat wall's halfway plane meets the round wall's halfway cylinder), \`tangent\` (the faces meet smoothly, as a bend and its leg: the sheets meet on the tangent line, no joint to make) or \`not\_joined\` (see \`why\`). This is the analysis, made before any pairs are chosen: whether a build made the joint is in that build's warning (a build that leaves either pair out, finds that the flat wall does not reach all the way round the round wall, or cannot carry the round sheet's end to the plane, says the joint was not made). |  |
| ` pairs ` | ` array ` of (` integer `) | Yes | The flat wall's pair and the round wall's, as indices into \`pairs\`; for two round walls, their two pairs, the lower index first. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` centre ` | ` array \| null ` | No | For \`circle\`: the proposed joint circle's centre, on the round wall's axis in the flat wall's halfway plane. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` radius ` | ` number \| null ` | No | For \`circle\`: the proposed joint circle's radius, the round wall's halfway radius, mm. | format: ` "double" ` |
| ` why ` | ` string \| null ` | No | For \`not\_joined\`: why, in words (a flat wall along the round wall's axis or across it at a slant, a round wall that does not go all the way round its axis, and two round walls meeting, are not joined yet; a round wall that is not built). |  |


#### Output JSON Schema type MidsurfaceLeftover

` object `

A face in no pair.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | ` integer ` | Yes | The face's index in the body. | minimum: ` 0 `; format: ` "uint" ` |
| ` reason ` | ` string ` | Yes | \`rim\` (the thin end of a paired wall: accounted for), \`not\_plane\_or\_cylinder\`, \`out\_of\_range\` (a face looks back, \`gap\` mm away, past \`max\_thickness\`), \`too\_thin\` (a face looks back nearer than \`min\_thickness\`), \`no\_overlap\` (a face looks back within the limits but the two do not overlap), \`too\_steep\` (a planar face looks back across material within the limits, but the two lean \`draft\` degrees apart, past the 10 degrees a drafted wall may have), \`unchecked\` (a planar face tilted toward it looks back, but the candidate could not be checked exactly: what the two share, or a ray between them meeting a face the kernel cannot test; the pair is not proposed, and the completeness entry says which), or \`no\_facing\_face\` (also for two planar faces leaning 45 degrees or more apart: a chamfer or a slope is not looked at as a wall). |  |
| ` draft ` | ` number \| null ` | No | For \`too\_steep\`: the angle between the two faces, degrees. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` gap ` | ` number \| null ` | No | For \`out\_of\_range\`, \`too\_thin\` and \`no\_overlap\`: how far away the facing face is, mm. When the two are drafted (tilted apart), measured across the wall between them: for \`out\_of\_range\` its thickest (or, for a wall far past the limit, a thickness it is at least; for drafted faces that share no area, the least distance across, an estimate of the gap; for drafted faces too far apart with a face between them, the greatest distance across, which may span more than one wall: neither is one wall's thickness), for \`too\_thin\` its thinnest, for \`no\_overlap\` the least it would be between the two faces. For \`too\_steep\`: the wall's thinnest, mm. | format: ` "double" ` |
| ` pairs ` | ` array ` of (` integer `) | No | For \`rim\`: the pairs (indices into \`pairs\`) whose walls hold it. |  |


#### Output JSON Schema type MidsurfacePair

` object `

One proposed pair of faces.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area ` | ` number ` | Yes | The sheet's area before its joints are made, mm² (a slanted bore's hole is its exact section on the halfway plane, an ellipse). | format: ` "double" ` |
| ` aspect ` | ` number ` | Yes | The square root of the area over the thickness (\`thickest\`): below \`min\_aspect\`, not shell-like. | format: ` "double" ` |
| ` confidence ` | ` string ` | Yes | \`high\` (built by default) or \`review\` (needs a decision: see \`notes\`). |  |
| ` coverage ` | ` number ` | Yes | The share of the smaller face the other covers, 0 to 1. | format: ` "double" ` |
| ` draft ` | ` number ` | Yes | The angle between the two faces, degrees: 0 for a flat or round wall; more than 0.5 and at most 10 for a drafted wall (two planes tilted apart, its sheet on the plane bisecting them). | format: ` "double" ` |
| ` faces ` | ` array ` of (` integer `) | Yes | The two faces' indices in the body. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` filled_over ` | ` number ` | Yes | Openings that do not go straight through (in one face only, a boss's foot or a pocket; or closed or narrowing between the faces, a counterbored bore) the sheet is filled over, mm², before its joints are made: a round wall joined to it (see \`joints\`) takes back its foot. | format: ` "double" ` |
| ` notes ` | ` array ` of (` string `) | Yes | Why the pair needs a decision, in words. |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | Yes | A point inside each face: what \`pairs\` takes to build this pair. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` round ` | ` boolean ` | Yes | Whether the wall is round (two coaxial cylinders). |  |
| ` thickest ` | ` number ` | Yes | The wall's thickest over the sheet (the area \`thickness\` is taken over), mm: \`thickness\` for a flat or round wall. Read as \`thinnest\` is. \`aspect\` is read against it. | format: ` "double" ` |
| ` thickness ` | ` number ` | Yes | The wall's thickness, mm. For a drafted wall, its mean over the sheet (what the sheet carries), measured along the sheet's normal: over what the two faces' outlines share less the openings through both, an opening in one face only (filled over, see \`filled\_over\`) counted as the wall the two planes bound there. \`thinnest\` and \`thickest\` give its range over the same area. | format: ` "double" ` |
| ` thickness_gradient ` | ` array ` of (` number `) | Yes | How the thickness changes across the sheet, mm per mm (a vector in world coordinates): the wall at a point \`p\` of the sheet (on its plane, such as a mesh node of the mid-surface) is \`thickness + thickness\_gradient · (p - thickness\_origin)\` thick. \`\[0, 0, 0\]\` for a flat or round wall. For a drafted wall it lies in the sheet, square to the line where the two faces' planes meet, pointing the way the wall gets thicker (away from that line), and is \`2 tan(draft / 2)\` long: it is linear across the sheet, so this is exact, and an FE shell model reads its element or node thicknesses from it (the mean alone is wrong for a taper). Both fields are the pair's own, over its sheet before the joints: where a joint moves the sheet's edge into a neighbouring wall (a leg into its base plate), the field there extrapolates this pair's two planes; it does not measure the neighbour. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` thickness_origin ` | ` array ` of (` number `) | Yes | A point (mm, world coordinates) where the wall is \`thickness\` thick: for a drafted wall the centroid of its sheet before the joints, where its mean holds; for a flat wall a point of its mid-plane, for a round one a point of its axis. With \`thickness\_gradient\` it gives the thickness anywhere on the sheet. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` thinnest ` | ` number ` | Yes | The wall's thinnest over the sheet (the area \`thickness\` is taken over), mm: \`thickness\` for a flat or round wall. Where that area has a curved edge it is read through points on the edge at a sag s of 1e-4 × the body's size (its bounding-box diagonal, mm), never under 1e-4 mm: on an arc within s × 2 tan(draft / 2), under a micrometre for most parts. The points are a sample, not a bound: on a spline edge with an S-bend the value can be off by more. The thickness limits take a pair when its thinnest and thickest both lie within them (and the analysis's tolerance). | format: ` "double" ` |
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
          "description": "A `max_thickness` that takes this wall thickness and thinner ones and, where a limit can\npart them, no thicker one: short of the next thicker pair (more than the analysis's\ntolerance past it); where the next lies within that tolerance, the cluster's own (half as\nmuch again), which takes the next as well.",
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
    "MidsurfaceJoint": {
      "description": "Where a flat wall meets a round wall, or two round walls meet, and how the analysis proposes\ntheir sheets meet.",
      "properties": {
        "centre": {
          "description": "For `circle`: the proposed joint circle's centre, on the round wall's axis in the flat\nwall's halfway plane.",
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
        "kind": {
          "description": "`circle` (proposed: the flat wall is square to the round wall's axis, and a build of both\npairs joins the sheets on the circle where the flat wall's halfway plane meets the round\nwall's halfway cylinder), `tangent` (the faces meet smoothly, as a bend and its leg: the\nsheets meet on the tangent line, no joint to make) or `not_joined` (see `why`). This is the\nanalysis, made before any pairs are chosen: whether a build made the joint is in that\nbuild's warning (a build that leaves either pair out, finds that the flat wall does not\nreach all the way round the round wall, or cannot carry the round sheet's end to the plane,\nsays the joint was not made).",
          "type": "string"
        },
        "pairs": {
          "description": "The flat wall's pair and the round wall's, as indices into `pairs`; for two round walls,\ntheir two pairs, the lower index first.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "radius": {
          "description": "For `circle`: the proposed joint circle's radius, the round wall's halfway radius, mm.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "why": {
          "description": "For `not_joined`: why, in words (a flat wall along the round wall's axis or across it at a\nslant, a round wall that does not go all the way round its axis, and two round walls\nmeeting, are not joined yet; a round wall that is not built).",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "pairs",
        "kind"
      ],
      "type": "object"
    },
    "MidsurfaceLeftover": {
      "description": "A face in no pair.",
      "properties": {
        "draft": {
          "description": "For `too_steep`: the angle between the two faces, degrees.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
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
          "description": "For `out_of_range`, `too_thin` and `no_overlap`: how far away the facing face is, mm. When\nthe two are drafted (tilted apart), measured across the wall between them: for\n`out_of_range` its thickest (or, for a wall far past the limit, a thickness it is at\nleast; for drafted faces that share no area, the least distance across, an estimate of\nthe gap; for drafted faces too far apart with a face between them, the greatest distance\nacross, which may span more than one wall: neither is one wall's thickness), for\n`too_thin` its thinnest, for `no_overlap` the least it would be between the two faces.\nFor `too_steep`: the wall's thinnest, mm.",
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
          "description": "`rim` (the thin end of a paired wall: accounted for), `not_plane_or_cylinder`,\n`out_of_range` (a face looks back, `gap` mm away, past `max_thickness`), `too_thin` (a face\nlooks back nearer than `min_thickness`), `no_overlap` (a face looks back within the limits\nbut the two do not overlap), `too_steep` (a planar face looks back across material within\nthe limits, but the two lean `draft` degrees apart, past the 10 degrees a drafted wall may\nhave), `unchecked` (a planar face tilted toward it looks back, but the candidate could not be\nchecked exactly: what the two share, or a ray between them meeting a face the kernel cannot\ntest; the pair is not proposed, and the completeness entry says which), or\n`no_facing_face` (also for two planar faces leaning 45 degrees or more apart: a chamfer or\na slope is not looked at as a wall).",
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
          "description": "The sheet's area before its joints are made, mm² (a slanted bore's hole is its exact\nsection on the halfway plane, an ellipse).",
          "format": "double",
          "type": "number"
        },
        "aspect": {
          "description": "The square root of the area over the thickness (`thickest`): below `min_aspect`, not\nshell-like.",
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
        "draft": {
          "description": "The angle between the two faces, degrees: 0 for a flat or round wall; more than 0.5 and at\nmost 10 for a drafted wall (two planes tilted apart, its sheet on the plane bisecting them).",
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
          "description": "Openings that do not go straight through (in one face only, a boss's foot or a pocket; or\nclosed or narrowing between the faces, a counterbored bore) the sheet is filled over, mm²,\nbefore its joints are made: a round wall joined to it (see `joints`) takes back its foot.",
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
        "thickest": {
          "description": "The wall's thickest over the sheet (the area `thickness` is taken over), mm: `thickness`\nfor a flat or round wall. Read as `thinnest` is. `aspect` is read against it.",
          "format": "double",
          "type": "number"
        },
        "thickness": {
          "description": "The wall's thickness, mm. For a drafted wall, its mean over the sheet (what the sheet\ncarries), measured along the sheet's normal: over what the two faces' outlines share less\nthe openings through both, an opening in one face only (filled over, see\n`filled_over`) counted as the wall the two planes bound there. `thinnest` and\n`thickest` give its range over the same area.",
          "format": "double",
          "type": "number"
        },
        "thickness_gradient": {
          "description": "How the thickness changes across the sheet, mm per mm (a vector in world coordinates):\nthe wall at a point `p` of the sheet (on its plane, such as a mesh node of the\nmid-surface) is `thickness + thickness_gradient · (p - thickness_origin)` thick.\n`[0, 0, 0]` for a flat or round wall. For a drafted wall it lies in the sheet, square to\nthe line where the two faces' planes meet, pointing the way the wall gets thicker (away\nfrom that line), and is `2 tan(draft / 2)` long: it is linear across the sheet, so this\nis exact, and an FE shell model reads its element or node thicknesses from it (the mean\nalone is wrong for a taper). Both fields are the pair's own, over its sheet before the joints: where a joint\nmoves the sheet's edge into a neighbouring wall (a leg into its base plate), the field\nthere extrapolates this pair's two planes; it does not measure the neighbour.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "thickness_origin": {
          "description": "A point (mm, world coordinates) where the wall is `thickness` thick: for a drafted wall\nthe centroid of its sheet before the joints, where its mean holds; for a flat wall a point\nof its mid-plane, for a round one a point of its axis. With `thickness_gradient` it gives\nthe thickness anywhere on the sheet.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "thinnest": {
          "description": "The wall's thinnest over the sheet (the area `thickness` is taken over), mm: `thickness`\nfor a flat or round wall. Where that area has a curved edge it is read through points on\nthe edge at a sag s of 1e-4 × the body's size (its bounding-box diagonal, mm), never under\n1e-4 mm: on an arc within s × 2 tan(draft / 2), under a micrometre for most parts. The\npoints are a sample, not a bound: on a spline edge with an S-bend the value can be off by\nmore. The thickness limits take a pair when its thinnest and thickest both lie within\nthem (and the analysis's tolerance).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "faces",
        "points",
        "thickness",
        "thinnest",
        "thickest",
        "draft",
        "thickness_origin",
        "thickness_gradient",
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
    "joints": {
      "description": "Where a flat wall meets a round one, or two round walls meet, each two walls once: a\nproposed circle joint, meeting tangentially, or not joined and why (the build's warning\nsays which joints a build made).",
      "items": {
        "$ref": "#/$defs/MidsurfaceJoint"
      },
      "type": "array"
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
    "joints",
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
body; max_thickness?: expr (default: the suggestion from a first look); min_thickness?: expr (default 0); min_aspect?: number (default 5). Read-only: the proposed pairs (faces, points, thickness, thinnest, thickest, draft in degrees, area, coverage, aspect, confidence high|review, notes), the faces in no pair with their reasons (a rim of a wall is accounted for), the wall thicknesses found with a suggested max_thickness each, and what building the confident pairs leaves out
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_offset",
  "id": "surface.midsurface_analyze",
  "label": "Midsurface Analysis",
  "panel": "",
  "params": "body; max_thickness?: expr (default: the suggestion from a first look); min_thickness?: expr (default 0); min_aspect?: number (default 5). Read-only: the proposed pairs (faces, points, thickness, thinnest, thickest, draft in degrees, area, coverage, aspect, confidence high|review, notes), the faces in no pair with their reasons (a rim of a wall is accounted for), the wall thicknesses found with a suggested max_thickness each, and what building the confident pairs leaves out",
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
| [0.61.0](../../0.61.0/commands/surface.midsurface_analyze.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/surface.midsurface_analyze.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/surface.midsurface_analyze.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/surface.midsurface_analyze.md) | metadata changed | input: modified, output: modified |
| [0.52.0](../../0.52.0/commands/surface.midsurface_analyze.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/surface.midsurface_analyze.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
