{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.midsurface_analyze",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.midsurface_analyze.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.midsurface_analyze.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.midsurface_analyze.json)

## Input JSON Schema

Propose the mid-surface pairs of a thin-walled solid, without changing the design: each pair of faces that face each other across material, with its thickness, area, aspect, confidence and notes; every other face with the reason it is in no pair (a rim of a wall is accounted for); the wall thicknesses found, with a limit suggested for each; where walls meet and how their sheets are joined there (the T, X and L joint lines between flat walls with their ends, the circles where flat walls meet round ones) or why not; and what building the confident pairs would leave out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The solid, by name. |  |
| ` max_thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thickest wall to pair across. A wall is taken when its thickness (a drafted wall's thickest section, two faces tilted apart) is no more than this plus the analysis's tolerance (about a millionth of the body's size), so a wall reported a hair over it can still be taken. Default: the suggestion from a first look at the body. |  |
| ` min_aspect ` | ` number \| null ` | No | Walls whose span is less than this many times their thickness (a drafted wall's thickest) need a decision. Default: 5. | default: ` null `; format: ` "double" ` |
| ` min_thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thinnest wall to pair across. A wall is taken when its thickness (a drafted wall's thinnest section) is no less than this less the analysis's tolerance. Default: 0. |  |
| ` tolerance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far a freeform wall's sheet may lie from its true mid-surface, as \`surface.midsurface\` takes it: a wall proved within it is \`high\`, one whose thickness varies by more is left for review (\`varying\`). Default: each wall's own, 1% of its thickness and at most 0.05 mm. |  |


### Structure: ` max_thickness `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` min_thickness `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` tolerance `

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
  "description": "Propose the mid-surface pairs of a thin-walled solid, without changing the design: each pair\nof faces that face each other across material, with its thickness, area, aspect, confidence\nand notes; every other face with the reason it is in no pair (a rim of a wall is accounted\nfor); the wall thicknesses found, with a limit suggested for each; where walls meet and how\ntheir sheets are joined there (the T, X and L joint lines between flat walls with their ends,\nthe circles where flat walls meet round ones) or why not; and what building the confident\npairs would leave out.",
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
    },
    "tolerance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far a freeform wall's sheet may lie from its true mid-surface, as `surface.midsurface`\ntakes it: a wall proved within it is `high`, one whose thickness varies by more is left for\nreview (`varying`). Default: each wall's own, 1% of its thickness and at most 0.05 mm."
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
| ` joints ` | ` array ` of ([` MidsurfaceJoint `](#output-json-schema-type-midsurfacejoint)) | Yes | Where walls meet, and how their sheets meet. First a flat wall meeting a round one, or two round walls meeting, each two walls once: a proposed circle joint, meeting tangentially, or not joined and why (the build's warning says which joints a build made). Then the flat walls, as a build of every pair joins them: each joint line (\`l\`, \`t\`, \`x\`, \`star\`, with its ends), each two flat walls the build does not join, with why, and each two whose joint could not be read (\`unread\`), with why. |  |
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
| ` bridged ` | ` integer ` | No | Concave root fillet faces whose built walls meet at a sharp joint (omitted when 0). | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MidsurfaceJoint

` object `

Where walls meet, and how their sheets meet: a flat wall and a round wall, two round walls, or flat walls (on a straight joint line).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | ` string ` | Yes | A flat wall and a round wall, or two round walls: \`circle\` (proposed: the flat wall is square to the round wall's axis, and a build of both pairs joins the sheets on the circle where the flat wall's halfway plane meets the round wall's halfway cylinder), \`tangent\` (the faces meet smoothly, as a bend and its leg: the sheets meet on the tangent line, no joint to make) or \`not\_joined\` (see \`why\`). This is the analysis, made before any pairs are chosen: whether a build made the joint is in that build's warning (a build that leaves either pair out, finds that the flat wall does not reach all the way round the round wall, or cannot carry the round sheet's end to the plane, says the joint was not made). A freeform wall and any other wall: \`tangent\`, or \`not\_joined\` (its sheet is not joined to another yet). Flat walls, as a build of every pair listed in \`pairs\` (\`include\_review\_pairs\`) joins them, read from that build's own joining: the sheets meet on the straight line their halfway planes meet in, from one of \`ends\` to the other. \`l\`: two walls each ending on the line, a corner (two walls of a tray). \`t\`: one wall ending on the line and one running on past it on both sides (a rib standing on a floor). \`x\`: two walls each running on past the line on both sides (two ribs crossing). \`star\`: three walls or more on one line. A joint the build makes is listed made whatever the angle between the walls. \`not\_joined\` (see \`why\`): the build leaves the first pair's sheet its own edge there and says so in its warning, or the build moved both sheets onto the line but they share no stretch of it (the lower index first; the build says nothing about it), or two walls meet at a slight kink (their halfway planes within the angular tolerance of one plane, so no joint line is made; \`why\` gives the angle). Walls meeting at a slant are joined like square ones, and when such a joint is not made \`why\` gives the build's reason. When the build would fail on one of these joints, every flat joint is \`not\_joined\`, each two pairs once, and the first one's \`why\` holds the build's error. \`unread\` (see \`why\`): how the build joins the two flat walls is not known, so nothing is said either way (the build may join them): a sheet of either has curved edges in its outline, which joint lines are not read from yet (the build does not extend or trim such a sheet), or the joint lines could not be read at all (more than 10,000 meetings), when every two flat walls meeting are \`unread\`. A build of fewer pairs makes only the joints between the pairs it builds, and their ends may then lie elsewhere. |  |
| ` pairs ` | ` array ` of (` integer `) | Yes | The walls' pairs, as indices into \`pairs\`. A flat wall and a round wall: the flat wall's pair, then the round wall's. Two round walls, or a freeform wall and another: their two pairs, the lower index first. Flat walls joined (\`l\`, \`t\`, \`x\`, \`star\`): every pair with a sheet on the joint line, in increasing order (a wall the others cut in pieces is several pairs: a floor split by two crossing ribs is four, each rib two). Flat walls \`not\_joined\`: two pairs; when the build's warning names the joint (it does on one pair's sheet), that pair first, then the one it meets; when the build would fail, the lower index first. Flat walls \`unread\`: two pairs, the lower index first. Round entries always have two pairs; flat ones made have two or more. |  |
| ` centre ` | ` array \| null ` | No | For \`circle\`: the proposed joint circle's centre, on the round wall's axis in the flat wall's halfway plane. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` ends ` | ` array \| null ` | No | For \`l\`, \`t\`, \`x\` and \`star\`: the joint line's two ends, mm, \`\[\[x, y, z\], \[x, y, z\]\]\`, on the halfway planes of all the walls on it: where the stretch on which the same walls meet the same way, with a sheet's edge the build puts on the line all along it, starts and ends (a rib's foot on a floor: from one end of the rib to the other, on the floor's halfway plane; a line where two walls cross for part of its length and one ends on the other for the rest is an \`x\` and one or two \`t\`s). | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` radius ` | ` number \| null ` | No | For \`circle\`: the proposed joint circle's radius, the round wall's halfway radius, mm. | format: ` "double" ` |
| ` warning ` | ` string \| null ` | No | For \`l\`, \`t\`, \`x\` and \`star\`: what the build's warning still says about this joint, when it says anything (a floor the line runs across has no edge of its own there, so the build names the joint not made on the floor's sheet, though the rib's sheet ends on it): "on the sheet of faces \[a, b\]: " and then the build's note on that sheet word for word, several joined by "; ". Every joint line that holds both pairs the note names carries it. |  |
| ` why ` | ` string \| null ` | No | For \`not\_joined\` and \`unread\`: why, in words (a flat wall along the round wall's axis or across it at a slant, a round wall that does not go all the way round its axis, and two round walls meeting, are not joined yet; a round wall that is not built; two flat walls meeting at a slant, with the angle between their halfway planes in degrees, or whose sheets the build leaves apart; a freeform wall meeting another wall, whose sheet keeps its own edges; the build's error, when it would fail; for \`unread\`, the sheet with curved edges, or why the joint lines could not be read). |  |


#### Output JSON Schema type MidsurfaceLeftover

` object `

A face in no pair.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | ` integer ` | Yes | The face's index in the body. | minimum: ` 0 `; format: ` "uint" ` |
| ` reason ` | ` string ` | Yes | \`rim\` (the thin end of a paired wall, of any surface kind: accounted for), \`root\_fillet\` (a concave cylindrical root fillet between flat or drafted walls whose sharp root corner was reconstructed for joining: accounted for in \`completeness.bridged\` when both walls are built and their sheets meet at the sharp joint), \`not\_plane\_or\_cylinder\` (a face neither a plane nor a cylinder that no face looks back at across material within reach), \`out\_of\_range\` (a face looks back, \`gap\` mm away, past \`max\_thickness\`), \`too\_thin\` (a face looks back nearer than \`min\_thickness\`), \`no\_overlap\` (a face looks back within the limits but the two do not overlap), \`too\_steep\` (a planar face looks back across material within the limits, but the two lean \`draft\` degrees apart, past the 10 degrees a drafted wall may have), \`unchecked\` (a planar face tilted toward it looks back, but the candidate could not be checked exactly: what the two share, or a ray between them meeting a face the kernel cannot test; the pair is not proposed, and the completeness entry says which), or \`no\_facing\_face\` (also for two planar faces leaning 45 degrees or more apart: a chamfer or a slope is not looked at as a wall). |  |
| ` draft ` | ` number \| null ` | No | For \`too\_steep\`: the angle between the two faces, degrees. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` gap ` | ` number \| null ` | No | For \`out\_of\_range\`, \`too\_thin\` and \`no\_overlap\`: how far away the facing face is, mm. When the two are drafted (tilted apart), measured across the wall between them: for \`out\_of\_range\` its thickest (or, for a wall far past the limit, a thickness it is at least; for drafted faces that share no area, the least distance across, an estimate of the gap; for drafted faces too far apart with a face between them, the greatest distance across, which may span more than one wall: neither is one wall's thickness), for \`too\_thin\` its thinnest, for \`no\_overlap\` the least it would be between the two faces. For \`too\_steep\`: the wall's thinnest, mm. | format: ` "double" ` |
| ` pairs ` | ` array ` of (` integer `) | No | For \`rim\` and \`root\_fillet\`: the pairs (indices into \`pairs\`) whose walls hold or bridge it. |  |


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
| ` round ` | ` boolean ` | Yes | Whether the wall is round (two coaxial cylinders, or two a little off coaxial). |  |
| ` thickest ` | ` number ` | Yes | The wall's thickest over the sheet (the area \`thickness\` is taken over), mm: \`thickness\` for a flat wall or a round one with one axis, and for one with its axes apart the bound on the other side. Read as \`thinnest\` is. \`aspect\` is read against it. | format: ` "double" ` |
| ` thickness ` | ` number ` | Yes | The wall's thickness, mm. For a drafted wall, its mean over the sheet (what the sheet carries), measured along the sheet's normal: over what the two faces' outlines share less the openings through both, an opening in one face only (filled over, see \`filled\_over\`) counted as the wall the two planes bound there. \`thinnest\` and \`thickest\` give its range over the same area. | format: ` "double" ` |
| ` thickness_gradient ` | ` array ` of (` number `) | Yes | How the thickness changes across the sheet, mm per mm (a vector in world coordinates): the wall at a point \`p\` of the sheet (on its plane, such as a mesh node of the mid-surface) is \`thickness + thickness\_gradient · (p - thickness\_origin)\` thick. \`\[0, 0, 0\]\` for a flat or round wall. A round wall whose \`thinnest\` and \`thickest\` differ (its two faces' axes lie apart) is not that thick at every point: the formula then gives only the one thickness its sheet is made for, and the two bound the wall. For a drafted wall it lies in the sheet, square to the line where the two faces' planes meet, pointing the way the wall gets thicker (away from that line), and is \`2 tan(draft / 2)\` long: it is linear across the sheet, so this is exact, and an FE shell model reads its element or node thicknesses from it (the mean alone is wrong for a taper). Both fields are the pair's own, over its sheet before the joints: where a joint moves the sheet's edge into a neighbouring wall (a leg into its base plate), the field there extrapolates this pair's two planes; it does not measure the neighbour. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` thickness_origin ` | ` array ` of (` number `) | Yes | A point (mm, world coordinates) where the wall is \`thickness\` thick: for a drafted wall the centroid of its sheet before the joints, where its mean holds; for a flat wall a point of its mid-plane, for a round one a point of its axis. With \`thickness\_gradient\` it gives the thickness anywhere on the sheet, except of a round wall whose two faces' axes lie apart (its \`thinnest\` and \`thickest\` differ). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` thinnest ` | ` number ` | Yes | The wall's thinnest over the sheet (the area \`thickness\` is taken over), mm: \`thickness\` for a flat wall or a round one with one axis; for a round wall whose two faces' axes lie a little apart, a bound (the radii's difference less how far apart they lie). Where that area has a curved edge it is read through points on the edge at a sag s of 1e-4 × the body's size (its bounding-box diagonal, mm), never under 1e-4 mm: on an arc within s × 2 tan(draft / 2), under a micrometre for most parts. The points are a sample, not a bound: on a spline edge with an S-bend the value can be off by more. The thickness limits take a pair when its thinnest and thickest both lie within them (and the analysis's tolerance); a round wall whose axes lie apart, when its \`thickness\` does. | format: ` "double" ` |
| ` wall ` | ` string ` | Yes | \`flat\`, \`drafted\`, \`round\`, or \`freeform\`: two faces of any kind (at least one neither a plane nor a cylinder), read through the balls that touch both. A freeform wall's \`thickness\` is its proved thickness where one face is proved the other's offset, else the mean of the balls read; \`thinnest\` and \`thickest\` are the least and greatest ball read (at a grid of points of both faces: a sample, not a bound); \`draft\` the largest angle its faces' normals lean from straight apart; \`thickness\_origin\` a point of its mid-surface; \`area\` the mean of its faces' areas, times \`coverage\`, the share of the points read that met the other face. That mean is an estimate for the aspect, read before the sheet is made: it differs from the sheet's own area by \`t² / 4\` times the wall's total Gaussian curvature (Steiner's formula; 0 on a developable wall, 4π on a whole sphere, so 1448π against the sheet's 1444π mm² for radii 20 and 18). |  |
| ` deviation ` | ` number \| null ` | No | For a freeform wall one face of which is proved the other's offset: the bound on how far its sheet will lie from the true mid-surface, mm (half the proved bound on the wall's thickness, plus the fit asked of the sheet). Absent where nothing was proved (\`varying\`): it is not built. Building proves the sheet itself against the offset it stands for, reports half the wall's bound plus that proved distance, and refuses a sheet past the tolerance. | format: ` "double" ` |
| ` exact ` | ` boolean \| null ` | No | For a freeform wall: whether one face is the other's offset exactly (concentric spheres, coaxial cones of one angle, tori of one ring, or a sheet whose offset definition is the other face: a thickened or shelled spline sheet), rather than proved within \`deviation\` (a fitted or exchanged face). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` thickness_field ` | ` array ` of (` array<not specified> `) | No | For a freeform wall: its thickness at points of its mid-surface, \`\[\[x, y, z\], t\]\` (mm), the balls read, at most 256 spread over both faces: what an FE shell model reads its thicknesses from where the wall varies. |  |
| ` tolerance ` | ` number \| null ` | No | For a freeform wall: the tolerance it was proved against, mm (\`tolerance\`, or its default). | format: ` "double" ` |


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
        "bridged": {
          "description": "Concave root fillet faces whose built walls meet at a sharp joint (omitted when 0).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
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
      "description": "Where walls meet, and how their sheets meet: a flat wall and a round wall, two round walls, or\nflat walls (on a straight joint line).",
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
        "ends": {
          "description": "For `l`, `t`, `x` and `star`: the joint line's two ends, mm, `[[x, y, z], [x, y, z]]`, on\nthe halfway planes of all the walls on it: where the stretch on which the same walls meet\nthe same way, with a sheet's edge the build puts on the line all along it, starts and ends\n(a rib's foot on a floor: from one end of the rib to the other, on the floor's halfway\nplane; a line where two walls cross for part of its length and one ends on the other for\nthe rest is an `x` and one or two `t`s).",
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
          "description": "A flat wall and a round wall, or two round walls: `circle` (proposed: the flat wall is\nsquare to the round wall's axis, and a build of both pairs joins the sheets on the circle\nwhere the flat wall's halfway plane meets the round wall's halfway cylinder), `tangent`\n(the faces meet smoothly, as a bend and its leg: the sheets meet on the tangent line, no\njoint to make) or `not_joined` (see `why`). This is the analysis, made before any pairs are\nchosen: whether a build made the joint is in that build's warning (a build that leaves\neither pair out, finds that the flat wall does not reach all the way round the round wall,\nor cannot carry the round sheet's end to the plane, says the joint was not made).\n\nA freeform wall and any other wall: `tangent`, or `not_joined` (its sheet is not joined to\nanother yet).\n\nFlat walls, as a build of every pair listed in `pairs` (`include_review_pairs`) joins\nthem, read from that build's own joining: the sheets meet on the straight line their\nhalfway planes meet in, from one of `ends` to the other. `l`: two walls each ending on the\nline, a corner (two walls of a tray). `t`: one wall ending on the line and one running on\npast it on both sides (a rib standing on a floor). `x`: two walls each running on past the\nline on both sides (two ribs crossing). `star`: three walls or more on one line.\nA joint the build makes is listed made whatever the angle between the walls. `not_joined`\n(see `why`): the build leaves the first pair's sheet its own edge there and says so in its\nwarning, or the build moved both sheets onto the line but they share no stretch of it (the\nlower index first; the build says nothing about it), or two walls meet at a slight kink\n(their halfway planes within the angular tolerance of one plane, so no joint line is made;\n`why` gives the angle). Walls meeting at a slant are joined like square ones, and when such\na joint is not made `why` gives the build's reason. When the build would\nfail on one of these joints, every flat joint is `not_joined`, each two pairs once, and the\nfirst one's `why` holds the build's error. `unread` (see `why`): how the build joins the two\nflat walls is not known, so nothing is said either way (the build may join them): a sheet\nof either has curved edges in its outline, which joint lines are not read from yet (the\nbuild does not extend or trim such a sheet), or the joint lines could not be read at all\n(more than 10,000 meetings), when every two flat walls meeting are `unread`. A build of\nfewer pairs makes only the joints between the pairs it builds, and their ends may then lie\nelsewhere.",
          "type": "string"
        },
        "pairs": {
          "description": "The walls' pairs, as indices into `pairs`. A flat wall and a round wall: the flat wall's\npair, then the round wall's. Two round walls, or a freeform wall and another: their two\npairs, the lower index first. Flat\nwalls joined (`l`, `t`, `x`, `star`): every pair with a sheet on the joint line, in\nincreasing order (a wall the others cut in pieces is several pairs: a floor split by two\ncrossing ribs is four, each rib two). Flat walls `not_joined`: two pairs; when the build's\nwarning names the joint (it does on one pair's sheet), that pair first, then the one it\nmeets; when the build would fail, the lower index first. Flat walls `unread`: two pairs, the\nlower index first. Round entries always have two pairs; flat ones made have two or more.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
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
        "warning": {
          "description": "For `l`, `t`, `x` and `star`: what the build's warning still says about this joint, when it\nsays anything (a floor the line runs across has no edge of its own there, so the build\nnames the joint not made on the floor's sheet, though the rib's sheet ends on it): \"on the\nsheet of faces [a, b]: \" and then the build's note on that sheet word for word, several\njoined by \"; \". Every joint line that holds both pairs the note names carries it.",
          "type": [
            "string",
            "null"
          ]
        },
        "why": {
          "description": "For `not_joined` and `unread`: why, in words (a flat wall along the round wall's axis or across it at a\nslant, a round wall that does not go all the way round its axis, and two round walls\nmeeting, are not joined yet; a round wall that is not built; two flat walls meeting at a\nslant, with the angle between their halfway planes in degrees, or whose sheets the build\nleaves apart; a freeform wall meeting another wall, whose sheet keeps its own edges; the\nbuild's error, when it would fail; for `unread`, the sheet with curved edges, or why the\njoint lines could not be read).",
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
          "description": "For `rim` and `root_fillet`: the pairs (indices into `pairs`) whose walls hold or bridge it.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "reason": {
          "description": "`rim` (the thin end of a paired wall, of any surface kind: accounted for),\n`root_fillet` (a concave cylindrical root fillet between flat or drafted walls whose sharp\nroot corner was reconstructed for joining: accounted for in `completeness.bridged` when both\nwalls are built and their sheets meet at the sharp joint),\n`not_plane_or_cylinder` (a face neither a plane nor a cylinder that no face looks back at\nacross material within reach),\n`out_of_range` (a face looks back, `gap` mm away, past `max_thickness`), `too_thin` (a face\nlooks back nearer than `min_thickness`), `no_overlap` (a face looks back within the limits\nbut the two do not overlap), `too_steep` (a planar face looks back across material within\nthe limits, but the two lean `draft` degrees apart, past the 10 degrees a drafted wall may\nhave), `unchecked` (a planar face tilted toward it looks back, but the candidate could not be\nchecked exactly: what the two share, or a ray between them meeting a face the kernel cannot\ntest; the pair is not proposed, and the completeness entry says which), or\n`no_facing_face` (also for two planar faces leaning 45 degrees or more apart: a chamfer or\na slope is not looked at as a wall).",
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
        "deviation": {
          "description": "For a freeform wall one face of which is proved the other's offset: the bound on how far\nits sheet will lie from the true mid-surface, mm (half the proved bound on the wall's\nthickness, plus the fit asked of the sheet). Absent where nothing was proved (`varying`): it\nis not built. Building proves the sheet itself against the offset it stands for, reports\nhalf the wall's bound plus that proved distance, and refuses a sheet past the tolerance.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "draft": {
          "description": "The angle between the two faces, degrees: 0 for a flat or round wall; more than 0.5 and at\nmost 10 for a drafted wall (two planes tilted apart, its sheet on the plane bisecting them).",
          "format": "double",
          "type": "number"
        },
        "exact": {
          "description": "For a freeform wall: whether one face is the other's offset exactly (concentric spheres,\ncoaxial cones of one angle, tori of one ring, or a sheet whose offset definition is the\nother face: a thickened or shelled spline sheet), rather than proved within `deviation` (a\nfitted or exchanged face).",
          "type": [
            "boolean",
            "null"
          ]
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
          "description": "Whether the wall is round (two coaxial cylinders, or two a little off coaxial).",
          "type": "boolean"
        },
        "thickest": {
          "description": "The wall's thickest over the sheet (the area `thickness` is taken over), mm: `thickness`\nfor a flat wall or a round one with one axis, and for one with its axes apart the bound on\nthe other side. Read as `thinnest` is. `aspect` is read against it.",
          "format": "double",
          "type": "number"
        },
        "thickness": {
          "description": "The wall's thickness, mm. For a drafted wall, its mean over the sheet (what the sheet\ncarries), measured along the sheet's normal: over what the two faces' outlines share less\nthe openings through both, an opening in one face only (filled over, see\n`filled_over`) counted as the wall the two planes bound there. `thinnest` and\n`thickest` give its range over the same area.",
          "format": "double",
          "type": "number"
        },
        "thickness_field": {
          "description": "For a freeform wall: its thickness at points of its mid-surface, `[[x, y, z], t]` (mm),\nthe balls read, at most 256 spread over both faces: what an FE shell model reads its\nthicknesses from where the wall varies.",
          "items": {
            "maxItems": 2,
            "minItems": 2,
            "prefixItems": [
              {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              {
                "format": "double",
                "type": "number"
              }
            ],
            "type": "array"
          },
          "type": "array"
        },
        "thickness_gradient": {
          "description": "How the thickness changes across the sheet, mm per mm (a vector in world coordinates):\nthe wall at a point `p` of the sheet (on its plane, such as a mesh node of the\nmid-surface) is `thickness + thickness_gradient · (p - thickness_origin)` thick.\n`[0, 0, 0]` for a flat or round wall. A round wall whose `thinnest` and `thickest` differ\n(its two faces' axes lie apart) is not that thick at every point: the formula then gives only\nthe one thickness its sheet is made for, and the two bound the wall. For a drafted wall it lies in the sheet, square to\nthe line where the two faces' planes meet, pointing the way the wall gets thicker (away\nfrom that line), and is `2 tan(draft / 2)` long: it is linear across the sheet, so this\nis exact, and an FE shell model reads its element or node thicknesses from it (the mean\nalone is wrong for a taper). Both fields are the pair's own, over its sheet before the joints: where a joint\nmoves the sheet's edge into a neighbouring wall (a leg into its base plate), the field\nthere extrapolates this pair's two planes; it does not measure the neighbour.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "thickness_origin": {
          "description": "A point (mm, world coordinates) where the wall is `thickness` thick: for a drafted wall\nthe centroid of its sheet before the joints, where its mean holds; for a flat wall a point\nof its mid-plane, for a round one a point of its axis. With `thickness_gradient` it gives\nthe thickness anywhere on the sheet, except of a round wall whose two faces' axes lie apart\n(its `thinnest` and `thickest` differ).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "thinnest": {
          "description": "The wall's thinnest over the sheet (the area `thickness` is taken over), mm: `thickness`\nfor a flat wall or a round one with one axis; for a round wall whose two faces' axes lie a\nlittle apart, a bound (the radii's difference less how far apart they lie). Where that area\nhas a curved edge it is read through points on the edge at a sag s of 1e-4 × the body's size\n(its bounding-box diagonal, mm), never under 1e-4 mm: on an arc within s × 2 tan(draft / 2),\nunder a micrometre for most parts. The points are a sample, not a bound: on a spline edge\nwith an S-bend the value can be off by more. The thickness limits take a pair when its\nthinnest and thickest both lie within them (and the analysis's tolerance); a round wall whose\naxes lie apart, when its `thickness` does.",
          "format": "double",
          "type": "number"
        },
        "tolerance": {
          "description": "For a freeform wall: the tolerance it was proved against, mm (`tolerance`, or its default).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "wall": {
          "description": "`flat`, `drafted`, `round`, or `freeform`: two faces of any kind (at least one neither a\nplane nor a cylinder), read through the balls that touch both. A freeform wall's\n`thickness` is its proved thickness where one face is proved the other's offset, else the\nmean of the balls read; `thinnest` and `thickest` are the least and greatest ball read (at a\ngrid of points of both faces: a sample, not a bound); `draft` the largest angle its faces'\nnormals lean from straight apart; `thickness_origin` a point of its mid-surface; `area` the\nmean of its faces' areas, times `coverage`, the share of the points read that met the other\nface. That mean is an estimate for the aspect, read before the sheet is made: it differs\nfrom the sheet's own area by `t² / 4` times the wall's total Gaussian curvature (Steiner's\nformula; 0 on a developable wall, 4π on a whole sphere, so 1448π against the sheet's 1444π\nmm² for radii 20 and 18).",
          "type": "string"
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
        "wall",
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
      "description": "Where walls meet, and how their sheets meet. First a flat wall meeting a round one, or two\nround walls meeting, each two walls once: a proposed circle joint, meeting tangentially, or\nnot joined and why (the build's warning says which joints a build made). Then the flat\nwalls, as a build of every pair joins them: each joint line (`l`, `t`, `x`, `star`, with\nits ends), each two flat walls the build does not join, with why, and each two whose\njoint could not be read (`unread`), with why.",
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
body; max_thickness?: expr (default: the suggestion from a first look); min_thickness?: expr (default 0); min_aspect?: number (default 5); tolerance?: expr (freeform walls: as surface.midsurface). Read-only: the proposed pairs (faces, points, thickness, thinnest, thickest, draft in degrees, area, coverage, aspect, confidence high|review, wall flat|drafted|round|freeform, for a freeform wall exact, deviation, tolerance and its thickness field, notes), the faces in no pair with their reasons (a rim of a wall is accounted for), the wall thicknesses found with a suggested max_thickness each, and what building the confident pairs leaves out
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_midsurface",
  "id": "surface.midsurface_analyze",
  "label": "Midsurface Analysis",
  "panel": "",
  "params": "body; max_thickness?: expr (default: the suggestion from a first look); min_thickness?: expr (default 0); min_aspect?: number (default 5); tolerance?: expr (freeform walls: as surface.midsurface). Read-only: the proposed pairs (faces, points, thickness, thinnest, thickest, draft in degrees, area, coverage, aspect, confidence high|review, wall flat|drafted|round|freeform, for a freeform wall exact, deviation, tolerance and its thickness field, notes), the faces in no pair with their reasons (a rim of a wall is accounted for), the wall thicknesses found with a suggested max_thickness each, and what building the confident pairs leaves out",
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
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified, output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
