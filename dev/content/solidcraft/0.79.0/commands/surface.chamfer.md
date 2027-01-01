{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.chamfer",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.chamfer.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.chamfer.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.chamfer.json)

## Input JSON Schema

Bevel the seam between two surface bodies, or between a surface body and a face of a solid body (\`surface.chamfer\`, #769): each is cut where the other meets it, keeping the side its point is on; the kept pieces are sewn into \`a\`'s body (\`b\`'s is then gone, with \`trim\` both) and the seam is bevelled \`distance\` back along each surface, or \`distance\` along the reference surface and \`distance2\` along the other, or \`distance\` along the reference surface at \`angle\` to it. \`reference\` names the reference surface: \`a\` (first) or \`b\` (second), at every seam. It is not \`a\` by default (upward): it is whichever of the two faces has its normal, at the middle of the seam on the sewn body, pointing most upward (along the design's +Z when the chamfer is made: a part tilted afterwards keeps it as it is, and so does an edit that leaves both surfaces picked where they were); \`flip\` takes the one pointing most downward (-Z) instead (with \`reference\` first or second, the other surface). A surface may have several faces, as for \`surface.fillet\`: the seam is bevelled across them, the bevels meeting in a mitre at a sharp edge of one surface. With a solid (\`a\` or \`b\`, not both) the solid is left as it was, as for \`surface.fillet\`: only the surface is cut back and sewn to the bevel (or the bevel alone, with \`trim\` none). Where they meet along more than one seam, every seam is bevelled, each with its own bevel and, by default, its reference surface chosen at that seam, so the reference may be \`a\` at one seam and \`b\` at another; under the same \`trim\` (with \`none\`, one body per seam, as for \`surface.fillet\`); if any seam's bevel does not fit, nothing is made and the refusal names that seam by a point on it. A seam across several faces must keep one reference surface along its whole length: where the default rule would pick \`a\` at some of its edges and \`b\` at others, a bevel by \`distance2\` or \`angle\` is refused, naming the seam (\`distance\` alone, or \`reference\` first or second, builds it); seams that touch at a point count as one seam here. Each surface must be kept in one piece, as for \`surface.fillet\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` FilletFace `](#input-json-schema-type-filletface) | Yes | One of the two faces (not necessarily the reference surface: see \`reference\`). Its body keeps the result with \`trim\` both or first. |  |
| ` b ` | [` FilletFace `](#input-json-schema-type-filletface) | Yes | The other of the two faces. |  |
| ` distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | A length (\> 0). Alone: how far back along each of the two surfaces the bevel reaches. With \`distance2\` or \`angle\`: how far back along the reference surface (by default the one facing most upward, along the design's +Z when the chamfer is made; most downward with \`flip\`; see \`reference\`). |  |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The angle the bevel makes with the reference surface; \`distance\` is along the reference surface and the reach along the other follows from the angle. Strictly between 0 and 180 degrees (checked when the bevel is built). Not with \`distance2\`. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` distance2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | A length (\> 0): how far back along the other surface (not the reference surface) the bevel reaches. Not with \`angle\`. |  |
| ` extend ` | ` boolean \| null ` | No | Default false. True extends a surface that stops short of the other so that they meet; with false such surfaces are refused. | default: ` null ` |
| ` flip ` | ` boolean \| null ` | No | Default false: with \`reference\` upward, the reference surface (for \`distance\` with \`distance2\` or \`angle\`) is the face whose normal at the middle of the seam points most upward, along the design's +Z when the chamfer is made (a part tilted afterwards keeps it); where there are several seams, chosen at each seam on its own, so it may be \`a\` at one and \`b\` at another; a seam across several faces whose edges would not all choose the same surface is refused. Which way a surface's normal points is the way it was made or sewn. True: the face pointing most downward (-Z). Where both lean alike in a tilted part, \`a\` is the reference, so there the order of the two decides (with a solid the surface is, in either order; on a seam across several faces, the one its other edges have); in a part that is not tilted, the seam's first face is. True always swaps the two, also with \`reference\` first or second. No effect on an equal bevel (\`distance\` alone). It does not change what \`a\`, \`b\` or \`trim\` first mean. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` reference ` | [` ChamferReferenceParam `](#input-json-schema-type-chamferreferenceparam) \| ` null ` | No | Which surface is the reference, for \`distance\` with \`distance2\` or \`angle\`. \`upward\` (the default): the one facing most upward, as \`flip\` describes. \`first\`: \`a\`; \`second\`: \`b\`; each at every seam and along all of it, whichever way the surfaces face, also where one of them is a solid's face. No effect on an equal bevel (\`distance\` alone). |  |
| ` trim ` | [` FilletTrimParam `](#input-json-schema-type-fillettrimparam) \| ` null ` | No | What is left of the two surfaces, as for \`surface.fillet\`. Default: both. \`first\` always means \`a\`, whichever surface is the reference. With a solid face, \`both\` and \`first\` alike cut back only the surface (the solid is never cut). |  |


### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` distance2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` reference `

- ` anyOf 1 ` — [` ChamferReferenceParam `](#input-json-schema-type-chamferreferenceparam)
- ` anyOf 2 ` — ` null `

### Structure: ` trim `

- ` anyOf 1 ` — [` FilletTrimParam `](#input-json-schema-type-fillettrimparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type ChamferReferenceParam

` string `

Which surface a two-sided Surface Chamfer's first distance is along, as the handler spells it (any case). enum: ` ["upward", "first", "second"] `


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
    "AngleExpr": {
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
      "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
    },
    "ChamferReferenceParam": {
      "description": "Which surface a two-sided Surface Chamfer's first distance is along, as the handler spells it\n(any case).",
      "enum": [
        "upward",
        "first",
        "second"
      ],
      "type": "string"
    },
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
  "description": "Bevel the seam between two surface bodies, or between a surface body and a face of a solid\nbody (`surface.chamfer`, #769): each is cut where the other meets it, keeping the side its\npoint is on; the kept pieces are sewn into `a`'s body (`b`'s is then gone, with `trim` both)\nand the seam is bevelled `distance` back along each surface, or `distance` along the\nreference surface and `distance2` along the other, or `distance` along the reference surface\nat `angle` to it. `reference` names the reference surface: `a` (first) or `b` (second), at\nevery seam. It is not `a` by default (upward): it is whichever of the two\nfaces has its normal, at the middle of the seam on the sewn body, pointing most upward (along\nthe design's +Z when the chamfer is made: a part tilted afterwards keeps it as it is, and so\ndoes an edit that leaves both surfaces picked where they were);\n`flip` takes the one pointing most downward (-Z) instead (with `reference` first or second, the\nother surface). A surface may have several faces, as\nfor `surface.fillet`: the seam is bevelled across them, the bevels meeting in a mitre at a\nsharp edge of one surface. With a solid (`a` or `b`, not both) the solid is left as it was, as for `surface.fillet`: only the\nsurface is cut back and sewn to the bevel (or the bevel alone, with `trim` none). Where they\nmeet along more than one seam, every seam is bevelled, each with its own bevel and, by default,\nits reference surface chosen at that seam, so the reference may be `a` at one seam and `b` at\nanother; under the same `trim` (with `none`, one body per seam, as for `surface.fillet`); if\nany seam's bevel does not fit, nothing is made and the refusal names that seam by a point on\nit. A seam across several faces must keep one reference surface along its whole length: where\nthe default rule would pick `a` at some of its edges and `b` at others, a bevel by `distance2` or\n`angle` is refused, naming the seam (`distance` alone, or `reference` first or second, builds\nit); seams that touch at a point count as one seam here. Each surface must be kept in\none piece, as for `surface.fillet`. One undo step.",
  "properties": {
    "a": {
      "$ref": "#/$defs/FilletFace",
      "description": "One of the two faces (not necessarily the reference surface: see `reference`). Its body keeps\nthe result with `trim` both or first."
    },
    "angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The angle the bevel makes with the reference surface; `distance` is along the reference\nsurface and the reach along the other follows from the angle. Strictly between 0 and 180 degrees (checked when the bevel is built).\nNot with `distance2`."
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
    "distance": {
      "$ref": "#/$defs/LengthExpr",
      "description": "A length (> 0). Alone: how far back along each of the two surfaces the bevel reaches.\nWith `distance2` or `angle`: how far back along the reference surface (by default the one\nfacing most upward, along the design's +Z when the chamfer is made; most downward with\n`flip`; see `reference`)."
    },
    "distance2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A length (> 0): how far back along the other surface (not the reference surface) the\nbevel reaches. Not with `angle`."
    },
    "extend": {
      "default": null,
      "description": "Default false. True extends a surface that stops short of the other so that they meet;\nwith false such surfaces are refused.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "flip": {
      "default": null,
      "description": "Default false: with `reference` upward, the reference surface (for `distance` with\n`distance2` or `angle`) is the face whose normal at the middle of the seam points most upward, along the design's +Z when\nthe chamfer is made (a part tilted afterwards keeps it); where there are\nseveral seams, chosen at each seam on its own, so it may be `a` at one and `b` at\nanother; a seam across several faces whose edges would not all choose the same surface is\nrefused. Which way a surface's normal points is the way it was made or sewn. True: the face\npointing most downward (-Z). Where both lean alike in a tilted part, `a` is the reference, so\nthere the order of the two decides (with a solid the surface is, in either order; on a seam\nacross several faces, the one its other edges have); in a part that is not tilted, the seam's\nfirst face is. True always swaps the two, also with `reference` first or second. No\neffect on an equal bevel (`distance` alone). It does not change what `a`, `b` or `trim`\nfirst mean.",
      "type": [
        "boolean",
        "null"
      ]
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
    "reference": {
      "anyOf": [
        {
          "$ref": "#/$defs/ChamferReferenceParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "Which surface is the reference, for `distance` with `distance2` or `angle`. `upward` (the\ndefault): the one facing most upward, as `flip` describes. `first`: `a`; `second`: `b`; each\nat every seam and along all of it, whichever way the surfaces face, also where one of them is\na solid's face. No effect on an equal bevel (`distance` alone)."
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
      "description": "What is left of the two surfaces, as for `surface.fillet`. Default: both. `first` always\nmeans `a`, whichever surface is the reference. With a solid face, `both` and `first` alike\ncut back only the surface (the solid is never cut)."
    }
  },
  "required": [
    "a",
    "b",
    "distance"
  ],
  "title": "SurfaceChamferParams",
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
a, b: {body, point} (two bodies, in either order, a point [x,y,z] mm on each face: each a surface body of any number of faces, or one of them a solid body, whose face at the point the bevel runs on, as surface.fillet; not both solids; the points pick the side of the other surface or face that is kept; a point the bevel would cut away is refused); distance: expr (length > 0; alone: how far back along each surface the bevel reaches; with distance2 or angle: along the reference surface); distance2?: expr (length > 0: how far back along the other surface, not the reference) or angle?: expr (strictly between 0 and 180 deg: the angle the bevel makes with the reference surface), not both; reference?: upward|first|second (which surface is the reference; default upward: the one flip describes; first: `a`, second: `b`, at every seam and along all of it, whichever way the surfaces face, so no seam is refused for it; flip then takes the other one; no effect with distance alone); flip?: bool (default false: with reference upward, the reference surface is the face whose normal at the middle of the seam points most upward, along the design's +Z when the chamfer is made (tilting its part afterwards, or editing it with both surfaces picked where they were, does not choose again), whichever of a and b it is, chosen at each seam on its own where there are several, so it may be a at one and b at another; a seam across several faces whose edges would not all choose the same surface is refused (distance alone, or reference first or second, builds it); a surface's normal points the way it was made or sewn; where both point upward alike in a tilted part, a is the reference, or the surface with a solid; true: the one pointing most downward, -Z, always the other of the two; no effect with distance alone); trim?: both|first|none (as surface.fillet: both: each surface is cut back and sewn to the bevel, one body under a's name; first: only a, whatever flip says; none: the bevel alone as a new surface body; with a solid, both and first alike cut back only the surface, and the solid is never changed); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). Where they meet along more than one seam, every seam gets its own bevel under the same trim (none: one new body per bevel, as surface.fillet); if one does not fit, nothing is made and the refusal names that seam by a point on it. Each surface must be kept in one piece, as surface.fillet. One undo step; nothing is made if they don't meet, or the bevel does not fit; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fillet",
  "id": "surface.chamfer",
  "label": "Surface Chamfer",
  "panel": "MODIFY",
  "params": "a, b: {body, point} (two bodies, in either order, a point [x,y,z] mm on each face: each a surface body of any number of faces, or one of them a solid body, whose face at the point the bevel runs on, as surface.fillet; not both solids; the points pick the side of the other surface or face that is kept; a point the bevel would cut away is refused); distance: expr (length > 0; alone: how far back along each surface the bevel reaches; with distance2 or angle: along the reference surface); distance2?: expr (length > 0: how far back along the other surface, not the reference) or angle?: expr (strictly between 0 and 180 deg: the angle the bevel makes with the reference surface), not both; reference?: upward|first|second (which surface is the reference; default upward: the one flip describes; first: `a`, second: `b`, at every seam and along all of it, whichever way the surfaces face, so no seam is refused for it; flip then takes the other one; no effect with distance alone); flip?: bool (default false: with reference upward, the reference surface is the face whose normal at the middle of the seam points most upward, along the design's +Z when the chamfer is made (tilting its part afterwards, or editing it with both surfaces picked where they were, does not choose again), whichever of a and b it is, chosen at each seam on its own where there are several, so it may be a at one and b at another; a seam across several faces whose edges would not all choose the same surface is refused (distance alone, or reference first or second, builds it); a surface's normal points the way it was made or sewn; where both point upward alike in a tilted part, a is the reference, or the surface with a solid; true: the one pointing most downward, -Z, always the other of the two; no effect with distance alone); trim?: both|first|none (as surface.fillet: both: each surface is cut back and sewn to the bevel, one body under a's name; first: only a, whatever flip says; none: the bevel alone as a new surface body; with a solid, both and first alike cut back only the surface, and the solid is never changed); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). Where they meet along more than one seam, every seam gets its own bevel under the same trim (none: one new body per bevel, as surface.fillet); if one does not fit, nothing is made and the refusal names that seam by a point on it. Each surface must be kept in one piece, as surface.fillet. One undo step; nothing is made if they don't meet, or the bevel does not fit; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Edit",
      "in_menu": true,
      "label": "Surface Chamfer",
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
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
