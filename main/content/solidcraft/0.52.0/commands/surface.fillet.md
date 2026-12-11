{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.52.0",
  "title": "surface.fillet",
  "type": "reference",
  "url": "/solidcraft/0.52.0/commands/surface.fillet.html"
}

[Registry JSON](../../../../solidcraft/0.52.0/commands/surface.fillet.json) · [Exact engine.describe JSON](../../../../solidcraft/0.52.0/describe/surface.fillet.json)

## Input JSON Schema

Round the seam between two surface bodies: each is cut where the other meets it, keeping the side its point is on; the kept pieces are sewn into \`a\`'s body (\`b\`'s is then gone) and the seam is rounded with a fillet of \`radius\`. Each body is one face. The two surfaces must meet along one seam (one edge once cut): surfaces that meet along more than one seam are refused. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` FilletFace `](#input-json-schema-type-filletface) | Yes | One of the two faces. Its body keeps the result with \`trim\` both or first. |  |
| ` b ` | [` FilletFace `](#input-json-schema-type-filletface) | Yes | The other of the two faces. |  |
| ` radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | The radius of the rolling ball, a length (\> 0). |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` extend ` | ` boolean \| null ` | No | Default false. True extends a surface that stops short of the other so that they meet; with false such surfaces are refused. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` trim ` | [` FilletTrimParam `](#input-json-schema-type-fillettrimparam) \| ` null ` | No | What is left of the two surfaces. \`both\` (the default): each is cut back to the round and sewn to it, one body under \`a\`'s name (\`b\`'s body is gone). \`first\`: only \`a\` is cut back and sewn to the round; \`b\` is left as it was. \`none\`: neither changes, and the round alone is a new surface body. |  |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` trim `

- ` anyOf 1 ` — [` FilletTrimParam `](#input-json-schema-type-fillettrimparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FilletFace

` object `

One of the two faces to round between: a surface body and a point on its (one) face.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The surface body, by name. |  |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) | Yes | A point \[x, y, z\] in mm on the face. It also picks the side of the other surface that is kept: the side the rolling ball (or the bevel) stays on. Pick it farther from the seam than the round or bevel reaches: a point the round or bevel would cut away is refused. |  |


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
    "FilletFace": {
      "additionalProperties": false,
      "description": "One of the two faces to round between: a surface body and a point on its (one) face.",
      "properties": {
        "body": {
          "description": "The surface body, by name.",
          "type": "string"
        },
        "point": {
          "$ref": "#/$defs/Point3",
          "description": "A point [x, y, z] in mm on the face. It also picks the side of the other surface that is\nkept: the side the rolling ball (or the bevel) stays on. Pick it farther from the seam than\nthe round or bevel reaches: a point the round or bevel would cut away is refused."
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
  "description": "Round the seam between two surface bodies: each is cut where the other meets it, keeping the\nside its point is on; the kept pieces are sewn into `a`'s body (`b`'s is then gone) and the\nseam is rounded with a fillet of `radius`. Each body is one face. The two surfaces must meet\nalong one seam (one edge once cut): surfaces that meet along more than one seam are refused.\nOne undo step.",
  "properties": {
    "a": {
      "$ref": "#/$defs/FilletFace",
      "description": "One of the two faces. Its body keeps the result with `trim` both or first."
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
      "$ref": "#/$defs/LengthExpr",
      "description": "The radius of the rolling ball, a length (> 0)."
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
      "description": "What is left of the two surfaces. `both` (the default): each is cut back to the round and\nsewn to it, one body under `a`'s name (`b`'s body is gone). `first`: only `a` is cut back\nand sewn to the round; `b` is left as it was. `none`: neither changes, and the round alone\nis a new surface body."
    }
  },
  "required": [
    "a",
    "b",
    "radius"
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
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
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
a, b: {body, point} (two surface bodies of one face each, a point [x,y,z] mm on each face; the points pick the side of the other surface that is kept: the side the rolling ball stays on; a point the round would cut away is refused); radius: expr (length > 0); trim?: both|first|none (default both: each surface is cut back to the round and sewn to it, one body under a's name, b's body gone; first: only a is cut back and sewn to the round, b is left as it was; none: neither changes and the round alone is a new surface body); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). The two surfaces must meet along one seam: more than one seam is refused. Each surface is cut where the other meets it, the kept pieces are sewn into a's body and the seam is rounded with an exact fillet. One undo step; nothing is made if the surfaces don't meet, or the ball does not fit
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fillet",
  "id": "surface.fillet",
  "label": "Surface Fillet",
  "panel": "MODIFY",
  "params": "a, b: {body, point} (two surface bodies of one face each, a point [x,y,z] mm on each face; the points pick the side of the other surface that is kept: the side the rolling ball stays on; a point the round would cut away is refused); radius: expr (length > 0); trim?: both|first|none (default both: each surface is cut back to the round and sewn to it, one body under a's name, b's body gone; first: only a is cut back and sewn to the round, b is left as it was; none: neither changes and the round alone is a new surface body); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). The two surfaces must meet along one seam: more than one seam is refused. Each surface is cut where the other meets it, the kept pieces are sewn into a's body and the seam is rounded with an exact fillet. One undo step; nothing is made if the surfaces don't meet, or the ball does not fit",
  "shortcut": null,
  "tab": "SURFACE"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/surface.fillet.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/surface.fillet.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/surface.fillet.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/surface.fillet.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/surface.fillet.md) | metadata changed | input: modified |
| 0.52.0 (current) | metadata changed | input: introduced, output: introduced |
| [0.50.0](../../0.50.0/commands/surface.fillet.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/surface.fillet.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/surface.fillet.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/surface.fillet.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/surface.fillet.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/surface.fillet.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
