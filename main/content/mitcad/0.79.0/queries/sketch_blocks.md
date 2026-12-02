{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch_blocks",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/sketch_blocks.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/sketch_blocks.json)

Sketch blocks

## Native reference text

Sketch blocks

| Query | Fields | Notes |
|---|---|---|
| `sketch_blocks` | | `blocks`: `id`, `name`, `instances` (in sketches and blocks), `holds` (the blocks it holds), `entities`, `outline` (its curves as polylines in its frame, for a preview), `bounds` [x0, y0, x1, y1]; `open`: `sketch`, `instance`, `block` while a block is being edited |

## Sketch blocks

- **The block** (the design file's `sketch_blocks`): its `name` (unique),
  and its `content`, a copied fragment (*Copy and paste of sketch
  geometry*) in the block's own frame: the base point at the origin, the
  base direction along +x; its points and curves, the constraints and
  dimensions between them (a dimension keeps its value and, where it uses
  other parameters, its expression). Its `instances` are instances of
  other blocks inside it (nested blocks), in the content's ids; a block
  holding itself, directly or through others, is refused. Projected and
  intersected geometry and texts cannot go into a block (refused in
  words); the sketch's origin and axes are not taken.
