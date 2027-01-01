{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "finish_sketch_block",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/finish_sketch_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/finish_sketch_block.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/finish_sketch_block.json)

## Native command JSON Schema

Finish Block: the open block's geometry becomes the block and every instance follows (constraints on removed geometry are reported in warnings), or with cancel the block stays as it was. A sketch made for the edit goes. Its reference: model\_reference \{"command": "finish\_sketch\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "finish_sketch_block" ` | Yes |  |  |
| ` cancel ` | ` boolean ` | No | Leave the block as it was | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "finish_sketch_block"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Finish Block: the open block's geometry becomes the block and every instance follows (constraints on removed geometry are reported in warnings), or with cancel the block stays as it was. A sketch made for the edit goes. Its reference: model_reference {\"command\": \"finish_sketch_block\"}.",
  "examples": [
    {
      "cmd": "finish_sketch_block"
    }
  ],
  "properties": {
    "cancel": {
      "default": false,
      "description": "Leave the block as it was",
      "type": "boolean"
    },
    "cmd": {
      "const": "finish_sketch_block"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "finish_sketch_block",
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
| `finish_sketch_block` | `cancel` (default false) | Finish Block: the open block taken (every instance follows; `warnings` count lost constraints) or left as it was |

### Sketch commands > Sketch blocks

A sketch block is sketch geometry saved as a named block of the design;
instances of it go into any sketch of the design, each a rigid copy
placed and turned by the sketch's constraints and dimensions, and an
edit of the block remakes every instance. The commands (`add_sketch_block`,
`rename_sketch_block`, `remove_sketch_block`, `edit_sketch_block`,
`finish_sketch_block`, `sketch.insert_block`, `sketch.explode_block`) and
the `sketch_blocks` query: their rows above and in [Sketch
queries](#sketch-queries); each command is one undo step.

- **Edit Block** (`edit_sketch_block`) opens the block: in place
  (`sketch` and `instance`), its geometry free, the block's constraints
  and dimensions in the sketch (a turned instance has the block's
  horizontals and verticals parallel and perpendicular to its direction
  line; its horizontal and vertical alignments and distances are left
  out, said in a warning), or, without them, in a sketch made for the
  edit ("Block Slot", on XY, the base point at the origin). Everything
  drawn while it is open joins the block (its numbers are never below the
  open instance's `since`, also after the sketch's newest curve or text was
  deleted meanwhile); `finish_sketch_block` takes the
  open geometry, with the constraints and dimensions between it, as the
  block (instances of other blocks among it nest), and every instance
  follows (a text among it is refused: "a text cannot go into a block:
  delete it, or finish the block without it"; so is an airfoil drawn while
  the block is open: "an airfoil cannot go into a block: delete it, or make
  it ordinary geometry first (Convert to Unlinked Sketch Geometry)", which
  is `sketch.convert_projected` with one of its curves; the block stays
  open, and an airfoil that the sketch had before stays the sketch's);
  `cancel` leaves the block as it was. A sketch made for the edit goes when
  it ends. One block is open at a time.

- **A curve on a point outside the open block:** a curve drawn while the
  block is open may use a point that the sketch has outside it (`"p3"` as
  an end; also the sketch's origin, a projected point or a point of
  another instance). `finish_sketch_block` gives the block a point of its
  own at that place, so every instance has the whole curve. The sketch's
  own geometry keeps its point, and a new `coincident` constraint holds
  the instance's point to it (left out where the sketch's other
  constraints hold the two together already). The constraints and
  dimensions between that point and the block's geometry go into the
  block, as those of a selection's points do in Create Block. A curve on
  the instance's base point takes the base point itself into the block.

- **Cancel Block** (`finish_sketch_block` with `cancel`) also removes what
  was drawn while the block was open, an airfoil too. An
  [airfoil](#airfoils-in-a-sketch) that the sketch had before stays whole
  with the values it has now, also when `sketch.edit_airfoil` changed it
  while the block was open.

- **What `finish_sketch_block` with `cancel` leaves beside the block:**
  points, curves and texts numbered from the opening on go, a text with the
  values made for it. A curve that the sketch had before and that is not the
  block's stays as it is now, with the points it uses: a line trimmed
  meanwhile (`sketch.trim`) keeps its new end, and both pieces of a line
  trimmed in its middle or broken (`sketch.break`) stay, and so does the arc
  or line of a fillet or chamfer between two such curves
  (`sketch.fillet`, `sketch.chamfer`). A pattern made while
  the block was open goes with its copies; what it copied stays. A constraint
  or dimension between such a new point and the block's geometry stays only
  where the block's geometry did not change, so that the curve is not pulled
  after the block that was put back.

- **What `finish_sketch_block` leaves beside the block:** the pieces that a
  trim or a break made of a curve that is not the block's, the arc or line of
  a fillet or chamfer between two such curves with the corner point it keeps,
  the copies that an older pattern got meanwhile, the curves that an older
  offset was made again with, and the new points of such curves. They stay
  ordinary geometry of the sketch and do not go into the block. A point that
  a curve drawn in the block uses too goes into the block with that curve.
  The `sketch` query lists them while the block is open: `beside` of the open
  instance in `blocks` (`["p12", "c14"]`; null for a closed one). The open
  instance's record keeps `constraints_since` (the constraints and patterns
  numbered from it on were made meanwhile) and `beside` (the pieces, the
  fillets and chamfers, and what a freed older pattern or offset had made)
  beside `since`.

- **Patterns and offsets when `finish_sketch_block` closes the block:** none
  of the sketch computes geometry that went into the block. A pattern made
  while the block was open goes, with its parameters, and its copies are
  plain curves of the block. An older pattern leaves out only the copy that
  shares a point with the block's geometry (its `skipped`). An offset made
  meanwhile goes too: when its source went into the block with it, its
  distance stays there as dimensions of the block, also when the source uses
  a point that the sketch has outside the block (a circle about the end of a
  line beside it; the block gets a point of its own there, as above). A
  derived one (of a spline or an ellipse) has no such dimensions: its curves
  are plain curves of the block. When the source is beside
  the block, its curves are plain curves of the block, no longer tied to the
  source. An older offset goes as well when a curve of the block shares an
  end with one of its curves. The answer's `notes` say of each pattern that
  went, and of each offset untied from its source, that it is plain geometry
  now.

- **`add_sketch_block` while another block is open in place:** when any of
  `items` is geometry of the sketch beside the open block, the new instance
  is the sketch's, whole: its base point, direction line and tip, and what
  `items` has from the edit, are in the open instance's `beside`, and
  `finish_sketch_block` leaves the instance as it is, with `cancel` or
  without. An instance made only of what was drawn in the open block goes
  into that block, and goes with `cancel`. A curve of the open block that
  uses a point of an instance that stays the sketch's gets a point of its
  own there when the block is finished, with a Coincident between the two.
