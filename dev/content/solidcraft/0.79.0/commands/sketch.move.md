{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.move",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.move.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.move.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.move.json)

## Input JSON Schema

Move, turn or copy sketch curves and points: turned by \`angle\` about \`center\`, then moved by \`translate\`. A rotation turns the constraints tied to the sketch axes when all their geometry moves (horizontal and vertical relations and dimensions swap at odd quarter turns and stay at half turns, line angles turn with the line) and removes the horizontal and vertical ones that cannot hold at other angles. Picking a text outline or linked point moves its whole text source once, and copies of text stay editable. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entities ` | [` StringList `](#input-json-schema-type-stringlist) | Yes | The curves and points to move or copy, by id (one id is taken as a list of one). With \`copy\`, also drawn 3D curves, which keep their exact arcs and height above the plane. |  |
| ` angle ` | ` number ` | No | The turn, in degrees (a number). Default: 0. | exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` center ` | [` SketchPointOrId `](#input-json-schema-type-sketchpointorid) | No | What the turn is about: a point \[x, y\] in mm or a point's id. Default: the sketch origin. |  |
| ` copy ` | ` boolean \| null ` | No | Make copies and leave the originals where they are. Default: false. | default: ` null ` |
| ` rotate_constraints ` | ` boolean \| null ` | No | Turn the constraints tied to the sketch axes with the geometry; false keeps constraints unchanged. Default: true. Not used with \`copy\`. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |
| ` spatial ` | [` SpatialMoveParams `](#input-json-schema-type-spatialmoveparams) | No | Rigid world-space Move/Copy, instead of \`translate\`, \`angle\`, \`center\` and \`z\`. Off-plane results become 3D curves. A move releases their planar constraints; a copy keeps the originals and their constraints. |  |
| ` translate ` | [` Move2 `](#input-json-schema-type-move2) | No | The move, \`\[dx, dy\]\` in mm. Default: none. |  |
| ` z ` | ` number \| null ` | No | How far along the sketch's normal, in mm, within 1 km: in a 3D sketch the moved lines, arcs, circles and fit-point splines (or their copies) become drawn 3D curves that far off the plane, a circle staying one exact circle. Default: 0. | default: ` null `; format: ` "double" ` |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Move2

` array ` of (` number `) \| ` object `

A move in the sketch, in mm, how far along its X and Y: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type Move3

` array ` of (` number `) \| ` object `

A move in mm, how far along X, Y and Z: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchPointOrId

[` Point2 `](#input-json-schema-type-point2) \| ` string `

A point of the sketch: \[x, y\] or \{"x", "y"\} in mm, or the id of an existing point.

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type SpatialMoveParams

` object `

Translation and pivot are in world millimetres. The rotation is in degrees, first about world X, then Y, then Z through \`center\`, followed by \`translate\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | [` Point3 `](#input-json-schema-type-point3) | No | The world pivot \[x, y, z\] in mm. Default: the world origin. |  |
| ` rotation ` | ` array ` of (` number `) \| ` object ` | No | Right-handed turns about world X, Y and Z in degrees. Default: zero. |  |
| ` translate ` | [` Move3 `](#input-json-schema-type-move3) | No | The world offset \[dx, dy, dz\] in mm, applied after rotation. Default: zero. |  |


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
    "Move2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A move in the sketch, in mm, how far along its X and Y: [x, y] or {\"x\", \"y\"}."
    },
    "Move3": {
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
      "description": "A move in mm, how far along X, Y and Z: [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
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
    "SketchPointOrId": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "string"
        }
      ],
      "description": "A point of the sketch: [x, y] or {\"x\", \"y\"} in mm, or the id of an existing point."
    },
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    },
    "SpatialMoveParams": {
      "additionalProperties": false,
      "description": "Translation and pivot are in world millimetres. The rotation is in degrees, first about\nworld X, then Y, then Z through `center`, followed by `translate`.",
      "properties": {
        "center": {
          "$ref": "#/$defs/Point3",
          "description": "The world pivot [x, y, z] in mm. Default: the world origin."
        },
        "rotation": {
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
          "description": "Right-handed turns about world X, Y and Z in degrees. Default: zero."
        },
        "translate": {
          "$ref": "#/$defs/Move3",
          "description": "The world offset [dx, dy, dz] in mm, applied after rotation. Default: zero."
        }
      },
      "type": "object"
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
  "description": "Move, turn or copy sketch curves and points: turned by `angle` about `center`, then moved by\n`translate`. A rotation turns the constraints tied to the sketch axes when all their geometry\nmoves (horizontal and vertical relations and dimensions swap at odd quarter turns and stay\nat half turns, line angles turn with the line) and removes the horizontal and vertical ones\nthat cannot hold at other angles. Picking a text outline or linked point moves its whole text\nsource once, and copies of text stay editable. One undo step.",
  "not": {
    "anyOf": [
      {
        "required": [
          "spatial",
          "translate"
        ]
      },
      {
        "required": [
          "spatial",
          "angle"
        ]
      },
      {
        "required": [
          "spatial",
          "center"
        ]
      },
      {
        "required": [
          "spatial",
          "z"
        ]
      }
    ]
  },
  "properties": {
    "angle": {
      "description": "The turn, in degrees (a number). Default: 0.",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    "center": {
      "$ref": "#/$defs/SketchPointOrId",
      "description": "What the turn is about: a point [x, y] in mm or a point's id. Default: the sketch origin."
    },
    "copy": {
      "default": null,
      "description": "Make copies and leave the originals where they are. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "entities": {
      "$ref": "#/$defs/StringList",
      "description": "The curves and points to move or copy, by id (one id is taken as a list of one). With\n`copy`, also drawn 3D curves, which keep their exact arcs and height above the plane."
    },
    "rotate_constraints": {
      "default": null,
      "description": "Turn the constraints tied to the sketch axes with the geometry; false keeps constraints\nunchanged. Default: true. Not used with `copy`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch (default: the one being edited)."
    },
    "spatial": {
      "$ref": "#/$defs/SpatialMoveParams",
      "description": "Rigid world-space Move/Copy, instead of `translate`, `angle`, `center` and `z`.\nOff-plane results become 3D curves. A move releases their planar constraints;\na copy keeps the originals and their constraints."
    },
    "translate": {
      "$ref": "#/$defs/Move2",
      "description": "The move, `[dx, dy]` in mm. Default: none."
    },
    "z": {
      "default": null,
      "description": "How far along the sketch's normal, in mm, within 1 km: in a 3D sketch the moved lines,\narcs, circles and fit-point splines (or their copies) become drawn 3D curves that far off\nthe plane, a circle staying one exact circle. Default: 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "entities"
  ],
  "title": "MoveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.move\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The curves moved, or with \`copy\` the copies made, by id. |  |
| ` released ` | ` array<any> ` | Yes | The constraints tying the moved geometry to what stays that the move let go, as \`\{id, kind\}\`. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` added ` | ` array<any> ` | No | The parallel and perpendicular relations a rotation put in place of the horizontal and vertical ones it could not keep, as \`\{id, kind\}\`. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` promoted ` | ` array \| null ` | No | Planar entities converted to 3D curves by the spatial form, or the new IDs of their copies. Already drawn 3D curves are not listed here. Absent for the legacy form. |  |
| ` removed_constraints ` | ` integer \| null ` | No | Number of released planar constraints for the spatial form. A copy releases none. | minimum: ` 0 `; format: ` "uint" ` |
| ` warning ` | ` string \| null ` | No | Names the picked pattern copies that stayed where their pattern puts them while the rest moved, and how to move them. Left out when none stayed. |  |


### Structure: ` added `

- ` Array item ` — ` any `

### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` promoted `

- ` Array item ` — ` string `

### Structure: ` released `

- ` Array item ` — ` any `

### Referenced types

#### Output JSON Schema type Created

` object `

What a command added to its sketch: the ids that the sketch has now and did not before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | Constraint ids, dimensions not among them. |  |
| ` curves ` | ` array ` of (` string `) | Yes | Curve ids. |  |
| ` dimensions ` | ` array ` of (` string `) | Yes | Dimension ids. |  |
| ` points ` | ` array ` of (` string `) | Yes | Point ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` wires ` | ` array ` of (` string `) | No | The ids of 3D curves, when the command made any. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Created": {
      "description": "What a command added to its sketch: the ids that the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.move` returns.",
  "properties": {
    "added": {
      "description": "The parallel and perpendicular relations a rotation put in place of the horizontal and\nvertical ones it could not keep, as `{id, kind}`.",
      "items": true,
      "type": "array"
    },
    "created": {
      "anyOf": [
        {
          "$ref": "#/$defs/Created"
        },
        {
          "type": "null"
        }
      ],
      "description": "Everything the call added to the sketch: `{points, curves, constraints, dimensions}`."
    },
    "curves": {
      "description": "The curves moved, or with `copy` the copies made, by id.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "promoted": {
      "description": "Planar entities converted to 3D curves by the spatial form, or the new IDs of their\ncopies. Already drawn 3D curves are not listed here. Absent for the legacy form.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "released": {
      "description": "The constraints tying the moved geometry to what stays that the move let go, as\n`{id, kind}`.",
      "items": true,
      "type": "array"
    },
    "removed_constraints": {
      "description": "Number of released planar constraints for the spatial form. A copy releases none.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    },
    "warning": {
      "description": "Names the picked pattern copies that stayed where their pattern puts them while the rest\nmoved, and how to move them. Left out when none stayed.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "curves",
    "released",
    "sketch"
  ],
  "title": "MoveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
entities: [ids], translate?: [dx,dy], angle?: deg, center?: [x,y], copy?: bool, z?: mm along the sketch's normal (3D sketches: the moved lines, arcs and fit-point splines become drawn 3D curves (arcs exact) that far off the plane, and drawn picks move that far along it); rotate_constraints?: bool (default true; false keeps constraints unchanged); a rotation turns the constraints tied to the sketch axes when all their geometry moves (horizontal and vertical relations and dimensions swap at odd quarter turns and stay at half turns, line angles turn with the line) and removes the horizontal and vertical ones that cannot hold at other angles; picking a text outline or linked point transforms its whole text source once, and copies remain editable text; copy also accepts drawn 3D curves, preserving exact arcs and height above the sketch plane; a turned rectangle keeps its shape: parallel and perpendicular relations replace the horizontal and vertical ones lost; `wire@index` (or `wire.start`, `wire.end`, `wire.through`, `wire.<n>`) picks a drawn 3D point, a drawn curve's id the whole curve: they move with the rest, along the plane and by `z` along its normal; returns `released`: the constraints tying the moved geometry to what stays that the move let go, as {id, kind}, and `added`: the relations put in their place, as {id, kind}; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works Optional `spatial`: {center?: [x,y,z] world mm, rotation?: [rx,ry,rz] world degrees (X then Y then Z), translate?: [dx,dy,dz] world mm}. It excludes top-level translate, angle, center and z. Entire planar curves can become exact 3D curves; Copy leaves the originals. The reply adds promoted (newly spatial IDs) and removed_constraints.. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_move",
  "id": "sketch.move",
  "label": "Move/Copy Sketch Entities",
  "panel": "MODIFY",
  "params": "entities: [ids], translate?: [dx,dy], angle?: deg, center?: [x,y], copy?: bool, z?: mm along the sketch's normal (3D sketches: the moved lines, arcs and fit-point splines become drawn 3D curves (arcs exact) that far off the plane, and drawn picks move that far along it); rotate_constraints?: bool (default true; false keeps constraints unchanged); a rotation turns the constraints tied to the sketch axes when all their geometry moves (horizontal and vertical relations and dimensions swap at odd quarter turns and stay at half turns, line angles turn with the line) and removes the horizontal and vertical ones that cannot hold at other angles; picking a text outline or linked point transforms its whole text source once, and copies remain editable text; copy also accepts drawn 3D curves, preserving exact arcs and height above the sketch plane; a turned rectangle keeps its shape: parallel and perpendicular relations replace the horizontal and vertical ones lost; `wire@index` (or `wire.start`, `wire.end`, `wire.through`, `wire.<n>`) picks a drawn 3D point, a drawn curve's id the whole curve: they move with the rest, along the plane and by `z` along its normal; returns `released`: the constraints tying the moved geometry to what stays that the move let go, as {id, kind}, and `added`: the relations put in their place, as {id, kind}; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works Optional `spatial`: {center?: [x,y,z] world mm, rotation?: [rx,ry,rz] world degrees (X then Y then Z), translate?: [dx,dy,dz] world mm}. It excludes top-level translate, angle, center and z. Entire planar curves can become exact 3D curves; Copy leaves the originals. The reply adds promoted (newly spatial IDs) and removed_constraints.. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": true,
      "label": "Move/Copy Sketch Entities",
      "tab": "Sketch"
    }
  ],
  "shortcut": "M",
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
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
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | metadata changed | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
