{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch_blocks",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sketch_blocks.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sketch_blocks.json)

Sketch queries

## Native reference text

Sketch queries

| Query | Fields | Result |
|---|---|---|
| `sketch_blocks` | | `blocks`: `id`, `name`, `instances` (in sketches and blocks), `holds` (the blocks it holds), `entities`, `outline` (its curves as polylines in its frame, for a preview), `bounds` [x0, y0, x1, y1]; `open`: `sketch`, `instance`, `block` while a block is being edited; see [Sketch blocks](#sketch-blocks) |

### Sketch commands > Sketch blocks

A sketch block is sketch geometry saved as a named block of the design;
instances of it go into any sketch of the design, each a rigid copy
placed and turned by the sketch's constraints and dimensions, and an
edit of the block remakes every instance. The commands (`add_sketch_block`,
`rename_sketch_block`, `remove_sketch_block`, `edit_sketch_block`,
`finish_sketch_block`, `sketch.insert_block`, `sketch.explode_block`) and
the `sketch_blocks` query: their rows above and in [Sketch
queries](#sketch-queries); each command is one undo step.

- **The block** (the design file's `sketch_blocks`): its `name` (unique),
  and its `content`, a copied fragment ([Copy and paste of sketch
  geometry](#copy-and-paste-of-sketch-geometry)) in the block's own
  frame: the base point at the origin, the base direction along +x; its
  points and curves, the constraints and dimensions between them (a
  dimension keeps its value and, where it uses other parameters, its
  expression). Its `instances` are instances of other blocks inside it
  (nested blocks), in the content's ids; a block holding itself, directly
  or through others, is refused. Projected and intersected geometry,
  texts and [airfoils](#airfoils-in-a-sketch) cannot go into a block
  (refused in words); the sketch's origin and axes are not taken.
