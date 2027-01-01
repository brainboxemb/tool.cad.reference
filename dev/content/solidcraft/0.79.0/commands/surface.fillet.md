{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.fillet",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.fillet.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.fillet.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.fillet.json)

## Input JSON Schema

Round the seam between two surface bodies, or between a surface body and a face of a solid body: each is cut where the other meets it, keeping the side its point is on; the kept pieces are sewn into \`a\`'s body (\`b\`'s is then gone) and the seam is rounded with a fillet of \`radius\`. A surface may have several faces: the seam runs across them, one round face for each stretch of the seam between one face of each surface, and a surface's own edges (where two of its faces meet) are not rounded. Where the seam turns at a sharp edge of one surface, the two rounds run on and meet in a mitre that carries that edge on through them; at a smooth (tangent) edge they run on into each other smoothly. With a solid (\`a\` or \`b\`, not both) the solid is left as it was: the round is built where the ball touches the surface and the solid's picked face (where the seam runs on past that face's edges, every face of the solid it cuts through that joins the picked one, the rounds meeting in a mitre at a sharp edge), and only the surface is cut back and sewn to it (or, with \`trim\` none, the round alone is a new surface body); the result is not joined to the solid. Where the kept pieces meet along more than one seam (a flat sheet across an arched one meets it along two lines), every seam is rounded, each with its own round, under the same \`trim\`; if any seam's round does not fit, nothing is made and the refusal names that seam by a point on it. Each surface must be kept in one piece: a surface cut into several pieces is refused with \`trim\` first or none, and with a solid under any \`trim\`. A surface that ends inside the other without cutting it through (a wall standing on a larger floor) is refused by the trim. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` FilletFace `](#input-json-schema-type-filletface) | Yes | One of the two faces. Its body keeps the result with \`trim\` both or first (when it is a surface; with a solid here, the surface \`b\` keeps it). |  |
| ` b ` | [` FilletFace `](#input-json-schema-type-filletface) | Yes | The other of the two faces. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` extend ` | ` boolean \| null ` | No | Default false. True extends a surface that stops short of the other so that they meet; with false such surfaces are refused. | default: ` null ` |
| ` hold ` | [` HoldLine `](#input-json-schema-type-holdline) \| ` null ` | No | A hold line in place of \`radius\` (#30367): \{"sketch": the sketch, "curves": its curve ids in order (a piece in another sketch as \{"sketch", "curve"\})\}, a chain of curves on \`a\`'s face (each point taken to the nearest point of that face) running from one end of the seam to the other. The round meets \`a\` along that line: at each point of it the radius is the rolling ball's that touches \`a\` there and \`b\` too, so it varies along the seam. The two surfaces must meet along one seam between one face of each; a line that touches \`b\`, crosses the seam, turns back along it or stops short of an end of it is refused, saying which. Draw it smooth: a slight corner builds, one of more than a degree or so is refused as a corner. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The radius of the rolling ball, a length (\> 0). Required unless \`hold\` is given. |  |
| ` trim ` | [` FilletTrimParam `](#input-json-schema-type-fillettrimparam) \| ` null ` | No | What is left of the two surfaces. \`both\` (the default): each is cut back to the round and sewn to it, one body under \`a\`'s name (\`b\`'s body is gone). \`first\`: only \`a\` is cut back and sewn to the round; \`b\` is left as it was. \`none\`: neither changes, and the round alone is a new surface body, all of a seam's rounds one body (across several faces they meet in mitres or run on into each other; where they meet along several seams, one body per seam, named in the order of the rounds' face names (each round's first by name), which follow the design's history, not the order of the seams: tell the bodies apart by where they lie, not by their names' order; rounds that run into each other, as the halves of a closed seam, are one body). With a solid face, \`both\` and \`first\` alike cut back only the surface and sew it to the round, under the surface's name (the solid is never cut). With several seams, \`both\` and \`first\` sew every round. |  |
| ` type ` | [` SurfaceFilletTypeParam `](#input-json-schema-type-surfacefillettypeparam) \| ` null ` | No | The round's cross-section, as Fillet's \`type\` names it. \`constant\` (the default): a circular arc of \`radius\`. \`chord\`: a circular arc whose chord, the width across the round between where it meets the two surfaces, is \`radius\`. \`curvature\` (also \`g2\`): a curvature-continuous (G2) round, meeting the surfaces where a circular one of \`radius\` would and matching their curvature there. |  |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` hold `

- ` anyOf 1 ` — [` HoldLine `](#input-json-schema-type-holdline)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` radius `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` trim `

- ` anyOf 1 ` — [` FilletTrimParam `](#input-json-schema-type-fillettrimparam)
- ` anyOf 2 ` — ` null `

### Structure: ` type `

- ` anyOf 1 ` — [` SurfaceFilletTypeParam `](#input-json-schema-type-surfacefillettypeparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FilletFace

` object `

One of the two faces to round between: a surface body (of any number of faces) or a solid body, and a point on the face. At most one of the two may be a solid.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name: a surface body (one face or several, such as a stitched or multi-segment sheet), or a solid body (the other of the two must then be a surface body). A solid is never changed: the blend rolls on its picked face (and on the faces joined to it that the seam runs on across) and is sewn to the surface, not joined to the solid. |  |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) | Yes | A point \[x, y, z\] in mm on the face; on a solid it picks which of its faces the blend rolls on. It also picks the side of the other surface or face that is kept: the side the rolling ball (or the bevel) stays on. Pick it farther from the seam than the round or bevel reaches: a point the round or bevel would cut away is refused. |  |


#### Input JSON Schema type FilletTrimParam

` string `

What Surface Fillet leaves of the two surfaces, as the handler spells it (any case). enum: ` ["both", "first", "none"] `


#### Input JSON Schema type HoldLine

` object `

A hold line: \{"sketch": the sketch its curves are in, "curves": its curve ids in order, 1 to 1000\}; a piece drawn in another sketch is \{"sketch": \<sketch\>, "curve": \<id\>\}, the pieces meeting end to end.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` string ` \| ` array ` of (` string ` \| ` object `) | Yes |  |  |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) | Yes |  |  |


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

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type SurfaceFilletTypeParam

` string `

Surface Fillet's cross-section, as the handler spells it (any case; \`g2\` is \`curvature\`). enum: ` ["constant", "chord", "curvature"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FilletFace": {
      "additionalProperties": false,
      "description": "One of the two faces to round between: a surface body (of any number of faces) or a solid\nbody, and a point on the face. At most one of the two may be a solid.",
      "properties": {
        "body": {
          "description": "The body, by name: a surface body (one face or several, such as a stitched or\nmulti-segment sheet), or a solid body (the other of the two must then be a surface body). A solid is never changed: the blend rolls on its picked face (and\non the faces joined to it that the seam runs on across) and is sewn to the surface, not joined to the solid.",
          "type": "string"
        },
        "point": {
          "$ref": "#/$defs/Point3",
          "description": "A point [x, y, z] in mm on the face; on a solid it picks which of its faces the blend rolls\non. It also picks the side of the other surface or face that is kept: the side the rolling\nball (or the bevel) stays on. Pick it farther from the seam than the round or bevel\nreaches: a point the round or bevel would cut away is refused."
        }
      },
      "required": [
        "body",
        "point"
      ],
      "type": "object"
    },
    "FilletTrimParam": {
      "description": "What Surface Fillet leaves of the two surfaces, as the handler spells it (any case).",
      "enum": [
        "both",
        "first",
        "none"
      ],
      "type": "string"
    },
    "HoldLine": {
      "additionalProperties": false,
      "description": "A hold line: {\"sketch\": the sketch its curves are in, \"curves\": its curve ids in order, 1 to 1000}; a piece drawn in another sketch is {\"sketch\": <sketch>, \"curve\": <id>}, the pieces meeting end to end.",
      "properties": {
        "curves": {
          "anyOf": [
            {
              "type": "string"
            },
            {
              "items": {
                "anyOf": [
                  {
                    "type": "string"
                  },
                  {
                    "additionalProperties": false,
                    "properties": {
                      "curve": {
                        "type": "string"
                      },
                      "sketch": {
                        "description": "The sketch the curve is in.",
                        "type": [
                          "number",
                          "string"
                        ]
                      }
                    },
                    "required": [
                      "sketch",
                      "curve"
                    ],
                    "type": "object"
                  }
                ]
              },
              "maxItems": 1000,
              "minItems": 1,
              "type": "array"
            }
          ]
        },
        "sketch": {
          "$ref": "#/$defs/SketchRef"
        }
      },
      "required": [
        "sketch",
        "curves"
      ],
      "type": "object"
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
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
    },
    "SurfaceFilletTypeParam": {
      "description": "Surface Fillet's cross-section, as the handler spells it (any case; `g2` is `curvature`).",
      "enum": [
        "constant",
        "chord",
        "curvature"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Round the seam between two surface bodies, or between a surface body and a face of a solid\nbody: each is cut where the other meets it, keeping the side its point is on; the kept pieces\nare sewn into `a`'s body (`b`'s is then gone) and the seam is rounded with a fillet of\n`radius`. A surface may have several faces: the seam runs across them, one round face for each\nstretch of the seam between one face of each surface, and a surface's own edges (where two of\nits faces meet) are not rounded. Where the seam turns at a sharp edge of one surface, the two\nrounds run on and meet in a mitre that carries that edge on through them; at a smooth\n(tangent) edge they run on into each other smoothly. With a solid (`a` or `b`, not both) the solid is left\nas it was: the round is built where the ball touches the surface and the solid's picked face\n(where the seam runs on past that face's edges, every face of the solid it cuts through that\njoins the picked one, the rounds meeting in a mitre at a sharp edge), and only the surface is cut back and sewn to it (or, with `trim` none, the round alone is a\nnew surface body); the result is not joined to the solid. Where the kept pieces meet along\nmore than one seam (a flat sheet across an arched one meets it along two lines), every seam is\nrounded, each with its own round, under the same `trim`; if any seam's round does not fit,\nnothing is made and the refusal names that seam by a point on it. Each surface must be kept in\none piece: a surface cut into several pieces is refused with `trim` first or none, and with a\nsolid under any `trim`. A surface that ends inside the other without cutting it through (a\nwall standing on a larger floor) is refused by the trim. One undo step.",
  "properties": {
    "a": {
      "$ref": "#/$defs/FilletFace",
      "description": "One of the two faces. Its body keeps the result with `trim` both or first (when it is a\nsurface; with a solid here, the surface `b` keeps it)."
    },
    "b": {
      "$ref": "#/$defs/FilletFace",
      "description": "The other of the two faces."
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
    "extend": {
      "default": null,
      "description": "Default false. True extends a surface that stops short of the other so that they meet;\nwith false such surfaces are refused.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "hold": {
      "anyOf": [
        {
          "$ref": "#/$defs/HoldLine"
        },
        {
          "type": "null"
        }
      ],
      "description": "A hold line in place of `radius` (#30367): {\"sketch\": the sketch, \"curves\": its curve ids in\norder (a piece in another sketch as {\"sketch\", \"curve\"})}, a chain of curves on `a`'s face\n(each point taken to the nearest point of that face) running from one end of the seam to\nthe other. The round meets `a` along that line: at each point of it the radius is the\nrolling ball's that touches `a` there and `b` too, so it varies along the seam. The two\nsurfaces must meet along one seam between one face of each; a line that touches `b`, crosses\nthe seam, turns back along it or stops short of an end of it is refused, saying which. Draw it\nsmooth: a slight corner builds, one of more than a degree or so is refused as a corner."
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
    "radius": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The radius of the rolling ball, a length (> 0). Required unless `hold` is given."
    },
    "trim": {
      "anyOf": [
        {
          "$ref": "#/$defs/FilletTrimParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What is left of the two surfaces. `both` (the default): each is cut back to the round and\nsewn to it, one body under `a`'s name (`b`'s body is gone). `first`: only `a` is cut back\nand sewn to the round; `b` is left as it was. `none`: neither changes, and the round alone\nis a new surface body, all of a seam's rounds one body (across several faces they meet in\nmitres or run on into each other; where they meet along several seams, one body per seam, named in\nthe order of the rounds' face names (each round's first by name), which follow the\ndesign's history, not the order of the seams: tell the bodies apart by where they lie, not\nby their names' order; rounds that run into each other, as the halves of a closed seam,\nare one body).\nWith a solid face, `both` and `first` alike cut back only the surface and sew it to the\nround, under the surface's name (the solid is never cut). With several seams, `both` and\n`first` sew every round."
    },
    "type": {
      "anyOf": [
        {
          "$ref": "#/$defs/SurfaceFilletTypeParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The round's cross-section, as Fillet's `type` names it. `constant` (the default): a\ncircular arc of `radius`. `chord`: a circular arc whose chord, the width across the round\nbetween where it meets the two surfaces, is `radius`. `curvature` (also `g2`): a\ncurvature-continuous (G2) round, meeting the surfaces where a circular one of `radius`\nwould and matching their curvature there."
    }
  },
  "required": [
    "a",
    "b"
  ],
  "title": "SurfaceFilletParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a feature command returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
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
  "description": "What a feature command returns.",
  "properties": {
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "error": {
      "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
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
    "ms"
  ],
  "title": "FeatureResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a, b: {body, point} (two bodies, a point [x,y,z] mm on each face: each a surface body of any number of faces (the seam runs across them, one round face per stretch of it between one face of each; a surface's own edges are not rounded, and where the seam turns at a sharp edge of one surface the rounds meet in a mitre that carries that edge on), or one of them a solid body, whose face at the point the ball rolls on; not both solids; the points pick the side of the other surface or face that is kept: the side the rolling ball stays on; a point the round would cut away is refused); radius: expr (length > 0; required unless hold is given); hold?: {sketch, curves: [ids]} (a hold line in place of radius: a chain of sketch curves on a's face, each point taken to the nearest point of the face, from one end of the seam to the other; the round meets a along it, its radius varying along the seam to the rolling ball's that touches a on the line and b too; the surfaces must meet along one seam between one face of each, and a line that touches b, crosses the seam, lies on the part of a that is cut away, turns back along the seam, stops short of an end or bends too often to follow is refused, saying which, and so is one with more than a slight corner; one that runs past an end is cut there; the round keeps within 1/100,000 of the line's length of it, or where no round comes out that close, within 6/100,000); type?: constant|chord|curvature (default constant, a circular arc of the radius; chord: a circular arc whose chord, the width across the round, is `radius`; curvature or g2: curvature-continuous with both surfaces, meeting them where a circular round of the radius would; with a hold line only constant); trim?: both|first|none (default both: each surface is cut back to the round and sewn to it, one body under a's name, b's body gone; first: only a is cut back and sewn to the round, b is left as it was; none: neither changes and the round alone is a new surface body; with a solid, both and first alike cut back only the surface and sew it to the round under the surface's name); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). Where they meet along more than one seam, every seam gets its own round under the same trim (none: one new body per seam, named in the order of the rounds' face names (each round's first by name), which follow the design's history, not the seams' order: tell the bodies apart by where they lie, not by their names' order; rounds that run into each other, as a closed seam's halves or a seam's rounds across several faces, are one body); if one does not fit, nothing is made and the refusal names that seam by a point on it. Each surface must be kept in one piece (a surface cut into several pieces is refused with first or none, and with a solid under any trim); a surface that ends inside the other without cutting it through is refused. Each is cut where the other meets it, the kept pieces are sewn and the seam is rounded with an exact fillet. A solid is never changed: the round is not joined to it. One undo step; nothing is made if they don't meet, or the ball does not fit; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fillet",
  "id": "surface.fillet",
  "label": "Surface Fillet",
  "panel": "MODIFY",
  "params": "a, b: {body, point} (two bodies, a point [x,y,z] mm on each face: each a surface body of any number of faces (the seam runs across them, one round face per stretch of it between one face of each; a surface's own edges are not rounded, and where the seam turns at a sharp edge of one surface the rounds meet in a mitre that carries that edge on), or one of them a solid body, whose face at the point the ball rolls on; not both solids; the points pick the side of the other surface or face that is kept: the side the rolling ball stays on; a point the round would cut away is refused); radius: expr (length > 0; required unless hold is given); hold?: {sketch, curves: [ids]} (a hold line in place of radius: a chain of sketch curves on a's face, each point taken to the nearest point of the face, from one end of the seam to the other; the round meets a along it, its radius varying along the seam to the rolling ball's that touches a on the line and b too; the surfaces must meet along one seam between one face of each, and a line that touches b, crosses the seam, lies on the part of a that is cut away, turns back along the seam, stops short of an end or bends too often to follow is refused, saying which, and so is one with more than a slight corner; one that runs past an end is cut there; the round keeps within 1/100,000 of the line's length of it, or where no round comes out that close, within 6/100,000); type?: constant|chord|curvature (default constant, a circular arc of the radius; chord: a circular arc whose chord, the width across the round, is `radius`; curvature or g2: curvature-continuous with both surfaces, meeting them where a circular round of the radius would; with a hold line only constant); trim?: both|first|none (default both: each surface is cut back to the round and sewn to it, one body under a's name, b's body gone; first: only a is cut back and sewn to the round, b is left as it was; none: neither changes and the round alone is a new surface body; with a solid, both and first alike cut back only the surface and sew it to the round under the surface's name); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). Where they meet along more than one seam, every seam gets its own round under the same trim (none: one new body per seam, named in the order of the rounds' face names (each round's first by name), which follow the design's history, not the seams' order: tell the bodies apart by where they lie, not by their names' order; rounds that run into each other, as a closed seam's halves or a seam's rounds across several faces, are one body); if one does not fit, nothing is made and the refusal names that seam by a point on it. Each surface must be kept in one piece (a surface cut into several pieces is refused with first or none, and with a solid under any trim); a surface that ends inside the other without cutting it through is refused. Each is cut where the other meets it, the kept pieces are sewn and the seam is rounded with an exact fillet. A solid is never changed: the round is not joined to it. One undo step; nothing is made if they don't meet, or the ball does not fit; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Edit",
      "in_menu": true,
      "label": "Surface Fillet",
      "tab": "Surface"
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
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified |
| 0.52.0 | metadata changed | input: introduced, output: introduced |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | unchanged |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
