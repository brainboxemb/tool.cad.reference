{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form.transform",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/form.transform.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/form.transform.json)

Form: one edit that turns and moves

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/form.transform.json)

## Native command JSON Schema

Scales cage vertices, edges and faces along x, y and z about a point, then turns them about x, then y, then z through it, then moves them, as one edit (Edit Form's Transform). Result: moved; undo step Transform in \<Form\>. Its reference: model\_reference \{"command": "form.transform"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.transform" ` | Yes |  |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` angles ` | ` array ` of (` number `) | No | Radians about x, then y, then z, right-handed; default none | minItems: ` 3 `; maxItems: ` 3 ` |
| ` by ` | ` array ` of (` number `) | No | The move after the turn \[x, y, z\], mm; default none | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edges ` | ` array ` of (` array ` of (` integer `)) | No | Edges |  |
| ` faces ` | ` array ` of (` integer `) | No | Faces: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) |  |
| ` factors ` | ` array ` of (` number `) | No | The scale along x, y and z before the turn; not 0; default 1 each | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | No | The point the scale and the turns are about; left out: the selection's center | minItems: ` 3 `; maxItems: ` 3 ` |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |
| ` vertices ` | ` array ` of (` integer `) | No | Vertices: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) |  |


### Structure: ` angles `

- ` Array item ` — ` number `

### Structure: ` by `

- ` Array item ` — ` number `

### Structure: ` edges `

- ` Array item ` — ` array ` of (` integer `): An edge: \[a, b\], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them); minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `

### Structure: ` faces `

- ` Array item ` — ` integer `

### Structure: ` factors `

- ` Array item ` — ` number `

### Structure: ` origin `

- ` Array item ` — ` number `

### Structure: ` vertices `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "angles": [
      0,
      0,
      0.5
    ],
    "by": [
      0,
      0,
      5
    ],
    "cmd": "form.transform",
    "faces": [
      3
    ],
    "form": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Scales cage vertices, edges and faces along x, y and z about a point, then turns them about x, then y, then z through it, then moves them, as one edit (Edit Form's Transform). Result: moved; undo step Transform in <Form>. Its reference: model_reference {\"command\": \"form.transform\"}.",
  "examples": [
    {
      "angles": [
        0,
        0,
        0.5
      ],
      "by": [
        0,
        0,
        5
      ],
      "cmd": "form.transform",
      "faces": [
        3
      ],
      "form": "F1"
    }
  ],
  "properties": {
    "angles": {
      "description": "Radians about x, then y, then z, right-handed; default none",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "by": {
      "description": "The move after the turn [x, y, z], mm; default none",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "form.transform"
    },
    "edges": {
      "description": "Edges",
      "items": {
        "description": "An edge: [a, b], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
        "items": {
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "faces": {
      "description": "Faces: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
      "items": {
        "type": "integer"
      },
      "type": "array"
    },
    "factors": {
      "description": "The scale along x, y and z before the turn; not 0; default 1 each",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "form": {
      "description": "The Form (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "origin": {
      "description": "The point the scale and the turns are about; left out: the selection's center",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "preview": {
      "default": false,
      "description": "Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag",
      "type": "boolean"
    },
    "vertices": {
      "description": "Vertices: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
      "items": {
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "form"
  ],
  "title": "form.transform",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Form: one edit that turns and moves

| Command | Fields | Result |
|---|---|---|
| `form.transform` | `form`, `vertices`, `edges`, `faces` (ids in the whole cage, as `form.move`), `factors` [x, y, z] (default 1 each), `angles` [x, y, z] (radians, right-handed, default 0 each), `by` [x, y, z] (mm, default 0 each), `origin` (default: the selection's centre), `preview` | `moved`: the stored vertices that moved; undo step `Transform in Form1` |

## Form: one edit that turns and moves

`form.transform` scales a Form's picked cage vertices, edges and faces
along x, y and z, turns them and then moves them, as one undo step
`Transform in Form1` (Edit Form's Transform, whose handles do all three):

| Command | Fields | Result |
|---|---|---|
| `form.transform` | `form`, `vertices`, `edges`, `faces` (ids in the whole cage, as `form.move`), `factors` [x, y, z] (default 1 each), `angles` [x, y, z] (radians, right-handed, default 0 each), `by` [x, y, z] (mm, default 0 each), `origin` (default: the selection's centre), `preview` | `moved`: the stored vertices that moved; undo step `Transform in Form1` |

```json
{"cmd": "form.transform", "form": "F1", "faces": [3], "factors": [2, 1, 1], "angles": [0, 0, 0.785398], "by": [0, 0, 5]}
```

Code: `Motion::Turn` in `core/subdiv/src/edit.rs` (`transform`), the
command in `core/model-api/src/form.rs`. Tests:
`core/model-tests/api/src/form_tests.rs`
(`a_transform_turns_and_moves_as_one_step`: the top of a box cage turned
a quarter about z and moved, the preview equal to the result and
changing nothing, one undo step taken back whole, nothing picked refused;
`a_transform_scales_before_it_turns_and_moves`: the order scale, turn,
move, a zero factor refused)
and `a_turn_then_a_move_in_one_motion` in `core/subdiv` (the order x,
then y).
