{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "save_as_single_body",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/save_as_single_body.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/save_as_single_body.json)

Import and export \> Saving an assembly as a single body

## Upstream example (not replay-verified)

```json
{
  "occurrence": "O1",
  "query": "save_as_single_body"
}
```

## Native reference text

Import and export > Saving an assembly as a single body

| Query | Fields | Result |
|---|---|---|
| `save_as_single_body` | `occurrence` (as the command's) | `name`, `solids`, `surfaces`, `meshes`, `left_out`, `blocked` (why nothing can be saved, or null) |

### Wing Structure: ribs and spars made to a wing > Bodies, components and materials

- **The reference wing** is left out of `properties` without `bodies`, of
  parts lists, exports and prints that name no bodies; such an answer has
  `left_out`, each with `body`, `name`, `reason`, `"reference": true` and
  `reference_of`, the structure's name when it is in this design. An export of
  the visible bodies, or of an occurrence, lists a wing that is among those
  alone. `save_as_single_body` and a pack's component files list it too, and a
  URDF package in `skipped`. In `bodies` and `instances` it has `reference`
  and `reference_of`. Packs, title blocks, purge volumes, the build volume,
  analyses and CAM setups that name no bodies, contact sets and a cable's
  obstacles leave it out as well. A component picked as a whole stands for
  its other bodies, and for the wing when it places nothing else. Named, it
  is measured and written; a body item puts it
  on a print plate, where it is printed and analysed. A design that links
  this one takes it as a reference too. A copy of it (pasted, Move/Copy with
  Copy, a Mirror or a pattern of bodies) is a reference when the same command
  copies a body of its structure too, and a body as any other alone.

### Import and export > Saving an assembly as a single body

| Command | Fields | Result |
|---|---|---|
| `save_as_single_body` | `occurrence` (the occurrence path from the root, uids `O1/O4` or names `Arm:1/Pin:2`; empty or left out: the root), `path` (the design file to write), `name` (the body's name; left out: the design's root name, or the occurrence's component's name) | `path` (absolute), `occurrence`, `name`, `solids`, `surfaces`, `meshes`, `left_out` (below) |
