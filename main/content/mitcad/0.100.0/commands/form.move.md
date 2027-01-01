{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form.move",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/form.move.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/form.move.json)

Feature definitions \> form \> Form commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/form.move.json)

## Native command JSON Schema

Moves cage vertices, edges and faces by an offset. Result: moved (the stored vertices that moved); undo step Move in \<Form\>. Its reference: model\_reference \{"command": "form.move"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by ` | ` array ` of (` number `) | Yes | The offset \[x, y, z\], mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` cmd ` | ` "form.move" ` | Yes |  |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` edges ` | ` array ` of (` array ` of (` integer `)) | No | Edges |  |
| ` faces ` | ` array ` of (` integer `) | No | Faces: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) |  |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |
| ` vertices ` | ` array ` of (` integer `) | No | Vertices: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) |  |


### Structure: ` by `

- ` Array item ` — ` number `

### Structure: ` edges `

- ` Array item ` — ` array ` of (` integer `): An edge: \[a, b\], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them); minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `

### Structure: ` faces `

- ` Array item ` — ` integer `

### Structure: ` vertices `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "by": [
      0,
      0,
      5
    ],
    "cmd": "form.move",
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
  "description": "Moves cage vertices, edges and faces by an offset. Result: moved (the stored vertices that moved); undo step Move in <Form>. Its reference: model_reference {\"command\": \"form.move\"}.",
  "examples": [
    {
      "by": [
        0,
        0,
        5
      ],
      "cmd": "form.move",
      "faces": [
        3
      ],
      "form": "F1"
    }
  ],
  "properties": {
    "by": {
      "description": "The offset [x, y, z], mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "form.move"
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
    "form": {
      "description": "The Form (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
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
    "form",
    "by"
  ],
  "title": "form.move",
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

Feature definitions > form > Form commands

| Command | Fields | Result |
|---|---|---|
| `form.move` | `form`, `vertices`, `edges` ([a, b]), `faces` (ids in the whole cage), `by` [x, y, z], `preview` | `moved`: the stored vertices that moved; undo step `Move in Form1` |

## Form: one edit that turns and moves

`form.transform` scales a Form's picked cage vertices, edges and faces
along x, y and z, turns them and then moves them, as one undo step
`Transform in Form1` (Edit Form's Transform, whose handles do all three):

| Command | Fields | Result |
|---|---|---|
| `form.transform` | `form`, `vertices`, `edges`, `faces` (ids in the whole cage, as `form.move`), `factors` [x, y, z] (default 1 each), `angles` [x, y, z] (radians, right-handed, default 0 each), `by` [x, y, z] (mm, default 0 each), `origin` (default: the selection's centre), `preview` | `moved`: the stored vertices that moved; undo step `Transform in Form1` |
