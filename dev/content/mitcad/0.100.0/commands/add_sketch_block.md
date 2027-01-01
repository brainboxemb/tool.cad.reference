{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_sketch_block",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_sketch_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_sketch_block.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_sketch_block.json)

## Native command JSON Schema

Create Block: a sketch's points and curves become a named block of the design and an instance of it in place (keeping their ids); the block's own constraints and dimensions leave the sketch. Projected geometry and texts are refused. Result: the sketch edit's fields, block, name, sketch, instance. Its reference: model\_reference \{"command": "add\_sketch\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_sketch_block" ` | Yes |  |  |
| ` items ` | ` array ` of (` string `) | Yes | Its points and curves (p3, c4) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` angle ` | ` number ` | No | Its base direction from the sketch's x axis, radians | default: ` 0 ` |
| ` base ` | ` array ` of (` number `) | No | Its base point, \[x, y\] in the sketch; the first item's first point when left out | minItems: ` 2 `; maxItems: ` 2 ` |
| ` name ` | ` string ` | No | Its name; Block\<n\> when left out |  |


### Structure: ` base `

- ` Array item ` — ` number `

### Structure: ` items `

- ` Array item ` — ` string `: pattern: ` "^[pc][0-9]+$" `

### Upstream examples (not replay-verified)

```json
[
  {
    "base": [
      10,
      0
    ],
    "cmd": "add_sketch_block",
    "items": [
      "c1",
      "c2",
      "c3",
      "c4"
    ],
    "name": "Slot",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Create Block: a sketch's points and curves become a named block of the design and an instance of it in place (keeping their ids); the block's own constraints and dimensions leave the sketch. Projected geometry and texts are refused. Result: the sketch edit's fields, block, name, sketch, instance. Its reference: model_reference {\"command\": \"add_sketch_block\"}.",
  "examples": [
    {
      "base": [
        10,
        0
      ],
      "cmd": "add_sketch_block",
      "items": [
        "c1",
        "c2",
        "c3",
        "c4"
      ],
      "name": "Slot",
      "sketch": "F1"
    }
  ],
  "properties": {
    "angle": {
      "default": 0,
      "description": "Its base direction from the sketch's x axis, radians",
      "type": "number"
    },
    "base": {
      "description": "Its base point, [x, y] in the sketch; the first item's first point when left out",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "add_sketch_block"
    },
    "items": {
      "description": "Its points and curves (p3, c4)",
      "items": {
        "pattern": "^[pc][0-9]+$",
        "type": "string"
      },
      "type": "array"
    },
    "name": {
      "description": "Its name; Block<n> when left out",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "items"
  ],
  "title": "add_sketch_block",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `add_sketch_block` | `sketch`, `items` (points and curves), `name` (default `Block<n>`), `base` [x, y] (default the first item's first point), `angle` (radians, default 0) | Create Block: the selection becomes block `name` and an instance of it in place, keeping its ids and the sketch's constraints that place it (dropped when the sketch would not solve with them); undo step `Create Block Slot`; result as a sketch edit, with `block`, `name`, `sketch`, `instance`; see [Sketch blocks](#sketch-blocks) |

### Sketch commands > Sketch blocks

A sketch block is sketch geometry saved as a named block of the design;
instances of it go into any sketch of the design, each a rigid copy
placed and turned by the sketch's constraints and dimensions, and an
edit of the block remakes every instance. The commands (`add_sketch_block`,
`rename_sketch_block`, `remove_sketch_block`, `edit_sketch_block`,
`finish_sketch_block`, `sketch.insert_block`, `sketch.explode_block`) and
the `sketch_blocks` query: their rows above and in [Sketch
queries](#sketch-queries); each command is one undo step.

- **Patterns and offsets when `add_sketch_block` takes their curves:** the
  same. Copies of a pattern in `items`, with or without their original,
  become plain curves of the block; the pattern leaves out those copies
  (its `skipped`) and goes, with its parameters, when none is left. A pattern
  whose originals alone are in `items` stays, and its copies follow the
  instance. An offset in `items` with all of its source keeps its distance as
  dimensions of the block, with its helper lines, which need not be in
  `items`; a derived one (of a spline or an ellipse) goes into the block as
  plain curves. Without its source, or with a part of it, the offset is untied
  from the source: its curves are plain curves, and a circle or arc of it gets
  a centre point of its own, which goes into the block in place of the
  source's. An offset whose source alone is in `items` stays. `notes` as
  above.

- **`add_sketch_block` while another block is open in place:** when any of
  `items` is geometry of the sketch beside the open block, the new instance
  is the sketch's, whole: its base point, direction line and tip, and what
  `items` has from the edit, are in the open instance's `beside`, and
  `finish_sketch_block` leaves the instance as it is, with `cancel` or
  without. An instance made only of what was drawn in the open block goes
  into that block, and goes with `cancel`. A curve of the open block that
  uses a point of an instance that stays the sketch's gets a point of its
  own there when the block is finished, with a Coincident between the two.
