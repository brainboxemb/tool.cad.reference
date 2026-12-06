{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "form.create",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/form.create.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/form.create.json)

Form: subdivision surfaces from a control cage: \`form\` and \`form.\*\`

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/form.create.json)

## Native command JSON Schema

Adds a Form at the timeline marker: a body whose surface is the Catmull-Clark limit surface of a control cage made from a primitive (a solid when the cage is closed, a surface body when open). Result: uid, name, vertices, faces (the stored half's counts), closed, error when the Form failed. Its reference: model\_reference \{"command": "form.create"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.create" ` | Yes |  |  |
| ` primitive ` | ` object ` | Yes | The cage it starts from, by its type: box \{size \[x, y, z\], segments \[nx, ny, nz\] (default 1 each)\}, cylinder about z \{diameter, height, segments (round, default 8), rows (default 1)\}, sphere \{diameter, segments (default 2)\}, plane facing +z \{size \[x, y\], segments \[nx, ny\]\}, face \{body, face, thickness\} (a planar face's outline; with thickness a slab), cage \{cage\} (a cage given whole), kept\_cage \{body\} (the cage kept with an imported body); sizes in mm |  |
| ` center ` | ` array ` of (` number `) | No | Where a box, cylinder, sphere or plane is centred, mm (a face's outline stays where it is) | default: ` [0, 0, 0] `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` name ` | ` string ` | No | Its name; default the next Form\<n\> |  |
| ` operation ` | ` string ` | No | What it does with the bodies (an open cage: new\_body only) | default: ` "new_body" `; enum: ` ["new_body", "join", "cut", "intersect", "new_component"] ` |
| ` participants ` | ` array ` of (` string `) | No | The bodies (F2.b0) a join, cut or intersect acts on |  |
| ` symmetry ` | ` string ` \| ` object ` | No | A symmetry plane; with an axis name the primitive's segments along it are made even so that vertices lie on it: "x", "y" or "z" (the plane square to that axis through center), or \{"origin": \[x, y, z\], "normal": \[x, y, z\]\} (the half on the side the normal points to is kept) |  |


### Structure: ` center `

- ` Array item ` — ` number `

### Structure: ` participants `

- ` Array item ` — ` string `

### Structure: ` primitive `

- ` body ` — ` string `
- ` cage ` — ` object `: The cage: vertices \[\{id, at \[x, y, z\] mm\}\], faces \[\{id, vertices (counter-clockwise from outside, three or more)\}\], creases \[\{edge \[a, b\], sharpness\}\], corners, symmetry \{origin, normal\}, next\_vertex, next\_face (model\_reference \{"feature": "form"\})
    - ` corners ` — ` array ` of (` integer `)
        - ` Array item ` — ` integer `
    - ` creases ` — ` array ` of (` object `)
        - ` Array item ` — ` object `
    - ` faces ` — ` array ` of (` object `) (required in this object)
        - ` Array item ` — ` object `
            - ` id ` — ` integer ` (required in this object): minimum: ` 1 `
            - ` vertices ` — ` array ` of (` integer `) (required in this object): minItems: ` 3 `
                - Further nesting: see exact JSON Schema.
    - ` next_face ` — ` integer `: minimum: ` 0 `
    - ` next_vertex ` — ` integer `: minimum: ` 0 `
    - ` symmetry ` — ` object `
        - ` normal ` — ` array ` of (` number `) (required in this object): Towards the stored half; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` origin ` — ` array ` of (` number `) (required in this object): A point of the plane; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
    - ` vertices ` — ` array ` of (` object `) (required in this object)
        - ` Array item ` — ` object `
            - ` at ` — ` array ` of (` number `) (required in this object): mm; minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` id ` — ` integer ` (required in this object): minimum: ` 1 `
- ` diameter ` — ` number `
- ` face ` — ` string `
- ` height ` — ` number `
- ` rows ` — ` integer `
- ` segments ` — ` integer \| array `
- ` size ` — ` array ` of (` number `)
    - ` Array item ` — ` number `
- ` thickness ` — ` number `
- ` type ` — ` string ` (required in this object): enum: ` ["box", "cylinder", "sphere", "plane", "face", "cage", "kept_cage"] `

### Structure: ` symmetry `

- ` oneOf 1 ` — ` string `: enum: ` ["x", "y", "z"] `
- ` oneOf 2 ` — ` object `
    - ` normal ` — ` array ` of (` number `) (required in this object): Its normal; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` origin ` — ` array ` of (` number `) (required in this object): A point of the plane; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "form.create",
    "primitive": {
      "segments": [
        2,
        2,
        1
      ],
      "size": [
        40,
        30,
        20
      ],
      "type": "box"
    }
  },
  {
    "cmd": "form.create",
    "name": "Handle",
    "primitive": {
      "diameter": 30,
      "height": 50,
      "type": "cylinder"
    },
    "symmetry": "x"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a Form at the timeline marker: a body whose surface is the Catmull-Clark limit surface of a control cage made from a primitive (a solid when the cage is closed, a surface body when open). Result: uid, name, vertices, faces (the stored half's counts), closed, error when the Form failed. Its reference: model_reference {\"command\": \"form.create\"}.",
  "examples": [
    {
      "cmd": "form.create",
      "primitive": {
        "segments": [
          2,
          2,
          1
        ],
        "size": [
          40,
          30,
          20
        ],
        "type": "box"
      }
    },
    {
      "cmd": "form.create",
      "name": "Handle",
      "primitive": {
        "diameter": 30,
        "height": 50,
        "type": "cylinder"
      },
      "symmetry": "x"
    }
  ],
  "properties": {
    "center": {
      "default": [
        0,
        0,
        0
      ],
      "description": "Where a box, cylinder, sphere or plane is centred, mm (a face's outline stays where it is)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "form.create"
    },
    "name": {
      "description": "Its name; default the next Form<n>",
      "type": "string"
    },
    "operation": {
      "default": "new_body",
      "description": "What it does with the bodies (an open cage: new_body only)",
      "enum": [
        "new_body",
        "join",
        "cut",
        "intersect",
        "new_component"
      ],
      "type": "string"
    },
    "participants": {
      "description": "The bodies (F2.b0) a join, cut or intersect acts on",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "primitive": {
      "additionalProperties": false,
      "description": "The cage it starts from, by its type: box {size [x, y, z], segments [nx, ny, nz] (default 1 each)}, cylinder about z {diameter, height, segments (round, default 8), rows (default 1)}, sphere {diameter, segments (default 2)}, plane facing +z {size [x, y], segments [nx, ny]}, face {body, face, thickness} (a planar face's outline; with thickness a slab), cage {cage} (a cage given whole), kept_cage {body} (the cage kept with an imported body); sizes in mm",
      "properties": {
        "body": {
          "type": "string"
        },
        "cage": {
          "additionalProperties": false,
          "description": "The cage: vertices [{id, at [x, y, z] mm}], faces [{id, vertices (counter-clockwise from outside, three or more)}], creases [{edge [a, b], sharpness}], corners, symmetry {origin, normal}, next_vertex, next_face (model_reference {\"feature\": \"form\"})",
          "properties": {
            "corners": {
              "items": {
                "type": "integer"
              },
              "type": "array"
            },
            "creases": {
              "items": {
                "type": "object"
              },
              "type": "array"
            },
            "faces": {
              "items": {
                "additionalProperties": false,
                "properties": {
                  "id": {
                    "minimum": 1,
                    "type": "integer"
                  },
                  "vertices": {
                    "items": {
                      "type": "integer"
                    },
                    "minItems": 3,
                    "type": "array"
                  }
                },
                "required": [
                  "id",
                  "vertices"
                ],
                "type": "object"
              },
              "type": "array"
            },
            "next_face": {
              "minimum": 0,
              "type": "integer"
            },
            "next_vertex": {
              "minimum": 0,
              "type": "integer"
            },
            "symmetry": {
              "additionalProperties": false,
              "properties": {
                "normal": {
                  "description": "Towards the stored half",
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                },
                "origin": {
                  "description": "A point of the plane",
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              },
              "required": [
                "origin",
                "normal"
              ],
              "type": "object"
            },
            "vertices": {
              "items": {
                "additionalProperties": false,
                "properties": {
                  "at": {
                    "description": "mm",
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  },
                  "id": {
                    "minimum": 1,
                    "type": "integer"
                  }
                },
                "required": [
                  "id",
                  "at"
                ],
                "type": "object"
              },
              "type": "array"
            }
          },
          "required": [
            "vertices",
            "faces"
          ],
          "type": "object"
        },
        "diameter": {
          "type": "number"
        },
        "face": {
          "type": "string"
        },
        "height": {
          "type": "number"
        },
        "rows": {
          "type": "integer"
        },
        "segments": {
          "type": [
            "integer",
            "array"
          ]
        },
        "size": {
          "items": {
            "type": "number"
          },
          "type": "array"
        },
        "thickness": {
          "type": "number"
        },
        "type": {
          "enum": [
            "box",
            "cylinder",
            "sphere",
            "plane",
            "face",
            "cage",
            "kept_cage"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "symmetry": {
      "description": "A symmetry plane; with an axis name the primitive's segments along it are made even so that vertices lie on it: \"x\", \"y\" or \"z\" (the plane square to that axis through center), or {\"origin\": [x, y, z], \"normal\": [x, y, z]} (the half on the side the normal points to is kept)",
      "oneOf": [
        {
          "enum": [
            "x",
            "y",
            "z"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "normal": {
              "description": "Its normal",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "origin": {
              "description": "A point of the plane",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "origin",
            "normal"
          ],
          "type": "object"
        }
      ]
    }
  },
  "required": [
    "cmd",
    "primitive"
  ],
  "title": "form.create",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Form: subdivision surfaces from a control cage: `form` and `form.*`

| Command | Fields | Result |
|---|---|---|
| `form.create` | `primitive` (one of: `{"type": "box", "size": [x, y, z], "segments": [nx, ny, nz]}` (default 1 each), `{"type": "cylinder", "diameter", "height", "segments"` (round, default 8), `"rows"` (default 1)`}` about z with a cap at each end, `{"type": "sphere", "diameter", "segments"}` (a box cage of that many a side on the sphere, default 2), `{"type": "plane", "size": [x, y], "segments": [nx, ny]}` (facing +z: a surface body), `{"type": "face", "body", "face", "thickness"}` (a planar face's outline: one face, a surface body; with `thickness`, a slab standing on the face), `{"type": "cage", "cage"}` (a cage as the definition has it)); `center` [x, y, z] (default the origin; a face's outline stays where it is); `symmetry` (optional: `"x"`, `"y"` or `"z"`, the plane through `center` square to that axis, the primitive's segments along it made even (a cylinder's round ones a multiple of four) so that vertices lie on it; or `{"origin", "normal"}`); `operation` (default `new_body`), `participants`, `name` | `uid`, `name` (`Form1`), `vertices`, `faces` (the stored half's counts), `closed`, `error` when the Form failed |

## Forms from imported cages

A control cage another program made becomes a [Form](#form-subdivision-surfaces-from-a-control-cage-form-and-form-mitcad1757)'s
cage where it maps onto one:

- **`.f3d` Form bodies** come in as the faces the file stores, their
  cages kept beside them ([Control cages of imported Form
  bodies](#control-cages-of-imported-form-bodies-mitcad1365)). A kept cage
  maps onto a Form's when it is uniform: a surface of degree 3 whose
  control points are its vertices' own (no secondary points), each of
  weight 1, and whose edges all have the same knot interval. Its vertices
  and faces get the ids 1, 2, … in order, its faces are turned to run
  counter-clockwise seen from outside, its creased edges between two
  faces are creases sharp for good and its corner vertices corners.
  `form.create` with `"primitive": {"type": "kept_cage", "body": "F4.b0"}`
  makes an editable Form of it, where it is (`center` is not used), in
  the active component (activate the body's component first); the
  imported body stays as it is: the Form's surface is the Catmull-Clark
  limit surface of the cage, the same as the stored faces on the cage's
  regular quads but not exactly near extraordinary vertices and
  T-junctions, so the import does not replace the body (hide or delete it
  once the Form is as wanted). A cage that does not map is refused in
  words (`a control point of the kept cage has a weight other than 1 (a
  rational surface), which a Form's cage does not have`, `the kept cage
  has control points beside its vertices' own, …`, `the edges of the kept
  cage have knot intervals that are not all the same, …`, `the body has
  no control cage kept with it`). The `.f3d` import report's `form_cages`
  says of each kept cage (`cage`, the file's entry; `body`) whether it
  maps (`form`) and, if not, why in words (`why`); its text, `control cage
  of <body>: opens as an editable Form` or `… does not open as a Form, the
  body stays as stored: <why>`.

## Form: subdivision surfaces from a control cage: `form` and `form.*`

Every edit but `form.create` names its Form (`"form": "F3"`) and the
vertices, edges and faces by their ids in the whole cage. On a symmetric
cage an edit keeps the halves equal: a mirrored vertex moves its stored
one by the mirror image of the motion, a vertex on the plane moves along
the plane only, and extrusions and edge loops are made on the whole cage
with their mirror images and the stored half cut from the result. An edit
is one undo step (`Extrude in Form1`, `Insert Edge Loop in Form1`, ...);
one that is refused (an id the cage does not have, a cage the edit would
leave invalid) or whose Form would then fail to evaluate leaves the
document as it was. With `preview` nothing changes: the answer has
`preview`, the edited `cage` (as `form_cage` gives it) and its `limit`
mesh (as `form_limit` gives it, 3 steps), for an editor's drag.
