{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "solid.press_pull",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/solid.press_pull.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/solid.press_pull.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/solid.press_pull.json)

## Input JSON Schema

Press Pull a face or round edges. A flat face moves along its normal: a positive distance joins material outward, a negative one cuts inward. A curved face offsets. A fillet's or chamfer's face changes that feature's size by the distance. Edges are rounded with the distance as the radius. \`edges\` is read before \`face\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | Yes | How far the face moves, positive outward; the radius for \`edges\`. |  |
| ` body ` | ` string \| null ` | No | The body the face or edges are on. Default: found from the points. | default: ` null ` |
| ` edges ` | [` EdgeRefs `](#input-json-schema-type-edgerefs) \| ` null ` | No | The edges to round: a point on each, or \`\{body, index\}\`. |  |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point on the face to move. |  |
| ` face_body ` | ` string \| null ` | No | The body the flat face is on, when \`body\` is omitted. Disambiguates touching faces. | default: ` null ` |


### Structure: ` distance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` edges `

- ` anyOf 1 ` — [` EdgeRefs `](#input-json-schema-type-edgerefs)
- ` anyOf 2 ` — ` null `

### Structure: ` face `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type EdgeRef

[` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object `

An edge: a point in mm on it (\[x, y, z\], \{"x", "y", "z"\} or \{"point": \[x, y, z\]\}), or \{"body", "index"\} in the body's edge order (an index written without a fraction).

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` object `
    - ` body ` — ` string ` (required in this object)
    - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type EdgeRefs

` array ` of ([` EdgeRef `](#input-json-schema-type-edgeref))

The edges, 1 to 4096. minItems: ` 1 `; maxItems: ` 4096 `

- ` Array item ` — [` EdgeRef `](#input-json-schema-type-edgeref)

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

### Exact Input JSON Schema

```json
{
  "$defs": {
    "EdgeRef": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "properties": {
            "point": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        },
        {
          "properties": {
            "body": {
              "type": "string"
            },
            "index": {
              "maximum": 18446744073709551615,
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "body",
            "index"
          ],
          "type": "object"
        }
      ],
      "description": "An edge: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or {\"body\", \"index\"} in the body's edge order (an index written without a fraction)."
    },
    "EdgeRefs": {
      "description": "The edges, 1 to 4096.",
      "items": {
        "$ref": "#/$defs/EdgeRef"
      },
      "maxItems": 4096,
      "minItems": 1,
      "type": "array"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "face"
      ]
    },
    {
      "required": [
        "edges"
      ]
    }
  ],
  "description": "Press Pull a face or round edges. A flat face moves along its normal: a positive distance joins\nmaterial outward, a negative one cuts inward. A curved face offsets. A fillet's or chamfer's\nface changes that feature's size by the distance. Edges are rounded with the distance as the\nradius. `edges` is read before `face`. One undo step.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body the face or edges are on. Default: found from the points.",
      "type": [
        "string",
        "null"
      ]
    },
    "distance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far the face moves, positive outward; the radius for `edges`."
    },
    "edges": {
      "anyOf": [
        {
          "$ref": "#/$defs/EdgeRefs"
        },
        {
          "type": "null"
        }
      ],
      "description": "The edges to round: a point on each, or `{body, index}`."
    },
    "face": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point on the face to move."
    },
    "face_body": {
      "default": null,
      "description": "The body the flat face is on, when `body` is omitted. Disambiguates touching faces.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "distance"
  ],
  "title": "PressPullParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`solid.press\_pull\` returns.

- ` anyOf 1 ` — [` FilletResult `](#output-json-schema-type-filletresult): A new feature: the extrude, offset or fillet the press or pull made.
- ` anyOf 2 ` — [` PressPullEdit `](#output-json-schema-type-presspulledit): An existing fillet or chamfer changed size.

### Referenced types

#### Output JSON Schema type AppliedRadius

` object `

The radius applied to one edge.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edge ` | ` array ` of (` number `) | Yes | A point on the edge. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number ` | Yes | The radius it was rounded at. | format: ` "double" ` |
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


#### Output JSON Schema type FilletResult

` object `

What \`solid.fillet\` returns: a feature command's reply, with any automatically chosen radii.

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
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |
| ` radii_applied ` | ` array \| null ` | No | The radius of each edge in a full round or a reduced fillet. |  |
| ` radius_applied ` | ` number \| null ` | No | The automatic full round radius, or the smallest radius used by \`fit: reduce\` if reduced. | format: ` "double" ` |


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


#### Output JSON Schema type PressPullEdit

` object `

A fillet's or chamfer's face was pressed or pulled: the feature it belongs to changed size.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edited ` | ` string ` | Yes | The edited feature's name. |  |
| ` feature ` | ` integer ` | Yes | The edited feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` recomputed ` | ` integer \| null ` | Yes | How many features were evaluated again. | minimum: ` 0 `; format: ` "uint" ` |
| ` restored ` | ` integer \| null ` | Yes | How many features were restored from earlier results. | minimum: ` 0 `; format: ` "uint" ` |
| ` distance ` | ` string \| null ` | No | A chamfer's new distance, as an expression. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` radius ` | ` string \| null ` | No | A fillet's new radius, as an expression. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "AppliedRadius": {
      "description": "The radius applied to one edge.",
      "properties": {
        "edge": {
          "description": "A point on the edge.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "radius": {
          "description": "The radius it was rounded at.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "edge",
        "radius"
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
    "FilletResult": {
      "description": "What `solid.fillet` returns: a feature command's reply, with any automatically chosen radii.",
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
        "radii_applied": {
          "description": "The radius of each edge in a full round or a reduced fillet.",
          "items": {
            "$ref": "#/$defs/AppliedRadius"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "radius_applied": {
          "description": "The automatic full round radius, or the smallest radius used by `fit: reduce` if reduced.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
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
    "PressPullEdit": {
      "description": "A fillet's or chamfer's face was pressed or pulled: the feature it belongs to changed size.",
      "properties": {
        "distance": {
          "description": "A chamfer's new distance, as an expression.",
          "type": [
            "string",
            "null"
          ]
        },
        "edited": {
          "description": "The edited feature's name.",
          "type": "string"
        },
        "feature": {
          "description": "The edited feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "radius": {
          "description": "A fillet's new radius, as an expression.",
          "type": [
            "string",
            "null"
          ]
        },
        "recomputed": {
          "description": "How many features were evaluated again.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "restored": {
          "description": "How many features were restored from earlier results.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "feature",
        "edited",
        "recomputed",
        "restored"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/FilletResult",
      "description": "A new feature: the extrude, offset or fillet the press or pull made."
    },
    {
      "$ref": "#/$defs/PressPullEdit",
      "description": "An existing fillet or chamfer changed size."
    }
  ],
  "description": "What `solid.press_pull` returns.",
  "title": "PressPullResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
face: [x,y,z] and distance: expr (positive adds material, negative cuts), or edges: [[x,y,z]…] and distance (a fillet); body?: the body the face or edges are on (for edges, as for solid.fillet); face_body?: the body a flat face is on, used when body is omitted
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "presspull",
  "id": "solid.press_pull",
  "label": "Press Pull",
  "panel": "MODIFY",
  "params": "face: [x,y,z] and distance: expr (positive adds material, negative cuts), or edges: [[x,y,z]…] and distance (a fillet); body?: the body the face or edges are on (for edges, as for solid.fillet); face_body?: the body a flat face is on, used when body is omitted",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": false,
      "label": "Press Pull",
      "tab": "Model"
    }
  ],
  "shortcut": "Q",
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
