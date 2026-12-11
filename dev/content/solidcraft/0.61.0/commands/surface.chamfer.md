{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "surface.chamfer",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/surface.chamfer.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/surface.chamfer.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/surface.chamfer.json)

## Input JSON Schema

Bevel the seam between two surface bodies, or between a surface body and a face of a solid body (\`surface.chamfer\`, #769): each is cut where the other meets it, keeping the side its point is on; the kept pieces are sewn into \`a\`'s body (\`b\`'s is then gone, with \`trim\` both) and the seam is bevelled \`distance\` back along each surface, or \`distance\` along the reference surface and \`distance2\` along the other, or \`distance\` along the reference surface at \`angle\` to it. The reference surface is not \`a\` by default: it is whichever of the two faces has its normal, at the middle of the seam on the sewn body, pointing most upward (+Z); \`flip\` takes the one pointing most downward (-Z) instead. Each surface body is one face. With a solid (\`a\` or \`b\`, not both) the solid is left as it was, as for \`surface.fillet\`: only the surface is cut back and sewn to the bevel (or the bevel alone, with \`trim\` none). The two must meet along one seam (one edge once cut): more than one seam is refused. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` FilletFace `](#input-json-schema-type-filletface) | Yes | One of the two faces (not necessarily the reference surface: see \`flip\`). Its body keeps the result with \`trim\` both or first. |  |
| ` b ` | [` FilletFace `](#input-json-schema-type-filletface) | Yes | The other of the two faces. |  |
| ` distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | A length (\> 0). Alone: how far back along each of the two surfaces the bevel reaches. With \`distance2\` or \`angle\`: how far back along the reference surface (the one facing most upward, +Z; most downward with \`flip\`). |  |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The angle the bevel makes with the reference surface; \`distance\` is along the reference surface and the reach along the other follows from the angle. Strictly between 0 and 180 degrees (checked when the bevel is built). Not with \`distance2\`. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` distance2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | A length (\> 0): how far back along the other surface (not the reference surface) the bevel reaches. Not with \`angle\`. |  |
| ` extend ` | ` boolean \| null ` | No | Default false. True extends a surface that stops short of the other so that they meet; with false such surfaces are refused. | default: ` null ` |
| ` flip ` | ` boolean \| null ` | No | Default false: the reference surface (for \`distance\` with \`distance2\` or \`angle\`) is the face whose normal at the middle of the seam points most upward (+Z). True: the face pointing most downward (-Z). Where both lean alike, either way takes the same face. No effect on an equal bevel (\`distance\` alone). It does not change what \`a\`, \`b\` or \`trim\` first mean. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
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

### Structure: ` trim `

- ` anyOf 1 ` — [` FilletTrimParam `](#input-json-schema-type-fillettrimparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type FilletFace

` object `

One of the two faces to round between: a surface body (of one face) or a solid body, and a point on the face. At most one of the two may be a solid.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name: a surface body of one face, or a solid body (the other of the two must then be a surface body). A solid is never changed: the blend rolls on its picked face and is sewn to the surface, not joined to the solid. |  |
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
    "FilletFace": {
      "additionalProperties": false,
      "description": "One of the two faces to round between: a surface body (of one face) or a solid body, and a\npoint on the face. At most one of the two may be a solid.",
      "properties": {
        "body": {
          "description": "The body, by name: a surface body of one face, or a solid body (the other of the two must\nthen be a surface body). A solid is never changed: the blend rolls on its picked face and\nis sewn to the surface, not joined to the solid.",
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
  "description": "Bevel the seam between two surface bodies, or between a surface body and a face of a solid\nbody (`surface.chamfer`, #769): each is cut where the other meets it, keeping the side its\npoint is on; the kept pieces are sewn into `a`'s body (`b`'s is then gone, with `trim` both)\nand the seam is bevelled `distance` back along each surface, or `distance` along the\nreference surface and `distance2` along the other, or `distance` along the reference surface\nat `angle` to it. The reference surface is not `a` by default: it is whichever of the two\nfaces has its normal, at the middle of the seam on the sewn body, pointing most upward (+Z);\n`flip` takes the one pointing most downward (-Z) instead. Each surface body is one face. With\na solid (`a` or `b`, not both) the solid is left as it was, as for `surface.fillet`: only the\nsurface is cut back and sewn to the bevel (or the bevel alone, with `trim` none). The two must\nmeet along one seam (one edge once cut): more than one seam is refused. One undo step.",
  "properties": {
    "a": {
      "$ref": "#/$defs/FilletFace",
      "description": "One of the two faces (not necessarily the reference surface: see `flip`). Its body keeps\nthe result with `trim` both or first."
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
      "description": "A length (> 0). Alone: how far back along each of the two surfaces the bevel reaches.\nWith `distance2` or `angle`: how far back along the reference surface (the one facing most\nupward, +Z; most downward with `flip`)."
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
      "description": "Default false: the reference surface (for `distance` with `distance2` or `angle`) is the\nface whose normal at the middle of the seam points most upward (+Z). True: the face\npointing most downward (-Z). Where both lean alike, either way takes the same face. No\neffect on an equal bevel (`distance` alone). It does not change what `a`, `b` or `trim`\nfirst mean.",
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
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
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


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold).",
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
      "description": "How long the feature took to evaluate, in milliseconds.",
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
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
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
a, b: {body, point} (two bodies, in either order, a point [x,y,z] mm on each face: each a surface body of one face, or one of them a solid body, whose face at the point the bevel runs on, as surface.fillet; not both solids; the points pick the side of the other surface or face that is kept; a point the bevel would cut away is refused); distance: expr (length > 0; alone: how far back along each surface the bevel reaches; with distance2 or angle: along the reference surface); distance2?: expr (length > 0: how far back along the other surface, not the reference) or angle?: expr (strictly between 0 and 180 deg: the angle the bevel makes with the reference surface), not both; flip?: bool (default false: the reference surface is the face whose normal at the middle of the seam points most upward, +Z, whichever of a and b it is; true: the one pointing most downward, -Z; no effect with distance alone); trim?: both|first|none (as surface.fillet: both: each surface is cut back and sewn to the bevel, one body under a's name; first: only a, whatever flip says; none: the bevel alone as a new surface body; with a solid, both and first alike cut back only the surface, and the solid is never changed); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). The two must meet along one seam: more than one seam is refused. One undo step; nothing is made if they don't meet, or the bevel does not fit
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fillet",
  "id": "surface.chamfer",
  "label": "Surface Chamfer",
  "panel": "MODIFY",
  "params": "a, b: {body, point} (two bodies, in either order, a point [x,y,z] mm on each face: each a surface body of one face, or one of them a solid body, whose face at the point the bevel runs on, as surface.fillet; not both solids; the points pick the side of the other surface or face that is kept; a point the bevel would cut away is refused); distance: expr (length > 0; alone: how far back along each surface the bevel reaches; with distance2 or angle: along the reference surface); distance2?: expr (length > 0: how far back along the other surface, not the reference) or angle?: expr (strictly between 0 and 180 deg: the angle the bevel makes with the reference surface), not both; flip?: bool (default false: the reference surface is the face whose normal at the middle of the seam points most upward, +Z, whichever of a and b it is; true: the one pointing most downward, -Z; no effect with distance alone); trim?: both|first|none (as surface.fillet: both: each surface is cut back and sewn to the bevel, one body under a's name; first: only a, whatever flip says; none: the bevel alone as a new surface body; with a solid, both and first alike cut back only the surface, and the solid is never changed); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). The two must meet along one seam: more than one seam is refused. One undo step; nothing is made if they don't meet, or the bevel does not fit",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/surface.chamfer.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/surface.chamfer.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/surface.chamfer.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/surface.chamfer.md) | metadata changed | input: modified |
| [0.52.0](../../0.52.0/commands/surface.chamfer.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
