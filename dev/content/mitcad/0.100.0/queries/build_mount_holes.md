{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_mount_holes",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/build_mount_holes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/build_mount_holes.json)

Mount Component

## Upstream example (not replay-verified)

```json
{
  "component": "Bracket",
  "face": {
    "body": "F3.b0",
    "face": "F3:bottom"
  },
  "query": "build_mount_holes"
}
```

## Native reference text

Mount Component

| Query | Fields | Result |
|---|---|---|
| `build_mount_holes` | `component`, `face` (optional), `like` (optional, a hole pick) | `holes`: the round hole faces of the face whose axes cross it square and open on it, each once, with `centre` (the component's coordinates), `world` (where the component is first placed), `diameter`, `edge` (the rim on the face) and `face`; a slot once with `slot: true`, `face` one of its walls and no `edge`; with `like`, those of its diameter (within 0.01 mm): picking one hole offers all holes of its size. `count`; `setup` (whether the component has its mount setup: a face frame and a hole frame with a diameter); without `face` only `setup`, with no holes |

### Mount Component > Mount setup

`build_mount_setup` gives a component its mount face and holes, in the
format of [Mount frames](#mount-frames): a `face` mount frame and `hole`
mount frames with their `diameter` (`mount:<name>` joint origins):

- **A slot is one hole.** `build_mount_setup` and `build_mount_holes` take
  a slot (an oblong hole: two half round walls of the same radius joined
  by two straight edges on the face) by any of its edges, its arcs or its
  straight edges, or by either half round wall. It is one hole at the
  slot's centre (halfway between its arcs' centres), its width as its
  `diameter`; the edges of one slot picked together count once (a slot
  is not "a mount hole picked twice"). A straight edge that is no slot's
  is refused as a hole that is not round.
