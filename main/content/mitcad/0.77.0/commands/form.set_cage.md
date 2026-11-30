{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "form.set_cage",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/form.set_cage.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/form.set_cage.json)

Form: subdivision surfaces from a control cage: \`form\` and \`form.\*\`

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/form.set_cage.json)

## Native command JSON Schema

Replaces the cage whole (an editor's own edit, an import), keeping the earlier cage's next ids; undo step Edit Cage in \<Form\>. Its reference: model\_reference \{"command": "form.set\_cage"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cage ` | ` object ` | Yes | The new cage: vertices \[\{id, at \[x, y, z\] mm\}\], faces \[\{id, vertices (counter-clockwise from outside, three or more)\}\], creases \[\{edge \[a, b\], sharpness\}\], corners, symmetry \{origin, normal\}, next\_vertex, next\_face (model\_reference \{"feature": "form"\}) |  |
| ` cmd ` | ` "form.set_cage" ` | Yes |  |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |


### Structure: ` cage `

- ` corners ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `
- ` creases ` — ` array ` of (` object `)
    - ` Array item ` — ` object `
- ` faces ` — ` array ` of (` object `) (required in this object)
    - ` Array item ` — ` object `
        - ` id ` — ` integer ` (required in this object): minimum: ` 1 `
        - ` vertices ` — ` array ` of (` integer `) (required in this object): minItems: ` 3 `
            - ` Array item ` — ` integer `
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
            - ` Array item ` — ` number `
        - ` id ` — ` integer ` (required in this object): minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cage": {
      "faces": [
        {
          "id": 1,
          "vertices": [
            1,
            3,
            2
          ]
        },
        {
          "id": 2,
          "vertices": [
            1,
            2,
            4
          ]
        },
        {
          "id": 3,
          "vertices": [
            1,
            4,
            3
          ]
        },
        {
          "id": 4,
          "vertices": [
            2,
            3,
            4
          ]
        }
      ],
      "vertices": [
        {
          "at": [
            0,
            0,
            0
          ],
          "id": 1
        },
        {
          "at": [
            10,
            0,
            0
          ],
          "id": 2
        },
        {
          "at": [
            0,
            10,
            0
          ],
          "id": 3
        },
        {
          "at": [
            0,
            0,
            10
          ],
          "id": 4
        }
      ]
    },
    "cmd": "form.set_cage",
    "form": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Replaces the cage whole (an editor's own edit, an import), keeping the earlier cage's next ids; undo step Edit Cage in <Form>. Its reference: model_reference {\"command\": \"form.set_cage\"}.",
  "examples": [
    {
      "cage": {
        "faces": [
          {
            "id": 1,
            "vertices": [
              1,
              3,
              2
            ]
          },
          {
            "id": 2,
            "vertices": [
              1,
              2,
              4
            ]
          },
          {
            "id": 3,
            "vertices": [
              1,
              4,
              3
            ]
          },
          {
            "id": 4,
            "vertices": [
              2,
              3,
              4
            ]
          }
        ],
        "vertices": [
          {
            "at": [
              0,
              0,
              0
            ],
            "id": 1
          },
          {
            "at": [
              10,
              0,
              0
            ],
            "id": 2
          },
          {
            "at": [
              0,
              10,
              0
            ],
            "id": 3
          },
          {
            "at": [
              0,
              0,
              10
            ],
            "id": 4
          }
        ]
      },
      "cmd": "form.set_cage",
      "form": "F1"
    }
  ],
  "properties": {
    "cage": {
      "additionalProperties": false,
      "description": "The new cage: vertices [{id, at [x, y, z] mm}], faces [{id, vertices (counter-clockwise from outside, three or more)}], creases [{edge [a, b], sharpness}], corners, symmetry {origin, normal}, next_vertex, next_face (model_reference {\"feature\": \"form\"})",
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
    "cmd": {
      "const": "form.set_cage"
    },
    "form": {
      "description": "The Form (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "preview": {
      "default": false,
      "description": "Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "form",
    "cage"
  ],
  "title": "form.set_cage",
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
| `form.set_cage` | `form`, `cage` (as the definition has it), `preview` | the cage replaced whole (an editor's own edit, an import), undo step `Edit Cage in Form1` |

## Form: subdivision surfaces from a control cage: `form` and `form.*`

**The definition** (`add_feature`, `edit_feature`, the design file):

- `next_vertex`, `next_face` (in the cage, written once an edit gave or
  took out an id): the ids the next new vertex and face get at least, so
  that an id that went is never given again and a later feature's
  reference to a face that is gone finds no new one. `form.set_cage`
  keeps the earlier cage's.
