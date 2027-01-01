{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form.fill_hole",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/form.fill_hole.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/form.fill_hole.json)

Feature definitions \> form \> Form commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/form.fill_hole.json)

## Native command JSON Schema

Fills the opening a boundary edge of the cage lies on, so that the cage closes there: one face, or with quads and an even number of edges round it a grid of quads. On a symmetric cage the mirrored opening is filled too; an opening across the symmetry plane is refused. Result: faces, vertices (the new ones), closed; undo step Fill Hole in \<Form\>. Its reference: model\_reference \{"command": "form.fill\_hole"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.fill_hole" ` | Yes |  |  |
| ` edge ` | ` array ` of (` integer `) | Yes | An edge of the opening (boundary true in form\_cage): \[a, b\], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |
| ` quads ` | ` boolean ` | No | A grid of quads, as edge loops across one face would leave, when the opening has an even number of edges | default: ` false ` |


### Structure: ` edge `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "form.fill_hole",
    "edge": [
      5,
      6
    ],
    "form": "F1"
  },
  {
    "cmd": "form.fill_hole",
    "edge": [
      5,
      6
    ],
    "form": "F1",
    "quads": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Fills the opening a boundary edge of the cage lies on, so that the cage closes there: one face, or with quads and an even number of edges round it a grid of quads. On a symmetric cage the mirrored opening is filled too; an opening across the symmetry plane is refused. Result: faces, vertices (the new ones), closed; undo step Fill Hole in <Form>. Its reference: model_reference {\"command\": \"form.fill_hole\"}.",
  "examples": [
    {
      "cmd": "form.fill_hole",
      "edge": [
        5,
        6
      ],
      "form": "F1"
    },
    {
      "cmd": "form.fill_hole",
      "edge": [
        5,
        6
      ],
      "form": "F1",
      "quads": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "form.fill_hole"
    },
    "edge": {
      "description": "An edge of the opening (boundary true in form_cage): [a, b], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
      "items": {
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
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
    "quads": {
      "default": false,
      "description": "A grid of quads, as edge loops across one face would leave, when the opening has an even number of edges",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "form",
    "edge"
  ],
  "title": "form.fill_hole",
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
| `form.fill_hole` | `form`, `edge` [a, b] (an edge of the opening: `boundary` in `form_cage`), `quads` (default false), `preview` | `faces`, `vertices` (the new ones), `closed` (whether the whole cage is closed after the fill); undo step `Fill Hole in Form1`. The opening the edge lies on (the loop of boundary edges through it) is filled with one face, or with `quads` and an even number `n` of edges round it with a grid of `a` x `b` quads (`a + b = n / 2`, `a` = `n / 4` rounded down; the corners where the opening turns most; the inner vertices on the Coons patch of its sides), as edge loops across one face would leave; an odd number of edges takes one face. The new faces run as the faces round the opening do. On a symmetric cage the mirrored opening is filled too; an opening across the symmetry plane (a face beside the plane taken out) is refused (`the opening crosses the symmetry plane: take the symmetry away to fill it`), as is an edge with a face on both sides (`a picked edge is not on an opening of the cage: ...`) and an opening that meets another at a vertex |

#### Feature definitions > form > Form commands

```json
{"cmd": "form.create", "primitive": {"type": "box", "size": [40, 30, 20], "segments": [2, 2, 1]}}
{"cmd": "form.extrude", "form": "F1", "faces": [3], "distance": 10}
{"cmd": "form.fill_hole", "form": "F1", "edge": [5, 6], "quads": true}
```

Every edit but `form.create` names its Form (`"form": "F3"`) and the
vertices, edges and faces by their ids in the whole cage. On a symmetric
cage an edit keeps the halves equal: a mirrored vertex moves its stored
one by the mirror image of the motion, a vertex on the plane moves along
the plane only, and extrusions and edge loops are made on the whole cage
with their mirror images and the stored half cut from the result. An
edit is one undo step (`Extrude in Form1`, `Insert Edge Loop in Form1`,
...); one that is refused (an id the cage does not have, a cage the edit
would leave invalid) or whose Form would then fail to evaluate leaves the
document as it was. With `preview` nothing changes: the answer has
`preview`, the edited `cage` (as `form_cage` gives it) and its `limit`
mesh (as `form_limit` gives it, 3 steps), for an editor's drag.
