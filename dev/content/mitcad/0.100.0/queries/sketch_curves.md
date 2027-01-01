{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch_curves",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sketch_curves.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sketch_curves.json)

A sketch's curves, listed alone

## Native reference text

A sketch's curves, listed alone

| Query | Fields | Result |
|---|---|---|
| `sketch_curves` | `uid` (a 2D sketch) | `uid`, `curves`: each `{"id": "c5", "type": "line"}`, with `"construction": true` for a construction curve and `"centerline": true` for a centre line; the curves the sketch's last evaluation solved, in the order of its definition, without its points and the lines that stand for its axes; none for a sketch that is not evaluated. A 3D sketch is refused (the `sketch3d` query lists its curves) |

## A sketch's curves, listed alone

The `sketch_curves` query lists a sketch's curves and nothing else: what
the Browser shows under a sketch's row while a command's input takes
sketch curves. The `sketch` query answers far more (the sketch solved,
its regions and dimensions); a sketch with projections is solved again
for it, which takes long for a dense sketch.

```json
{"query": "sketch_curves", "uid": "F3"}
```

## Copies placed by their parameter steps

- **A Pipe** along a sketch's curves (`path` of `sketch` and `curves`, a
  `sketch_curve` or `sketch_curves`) is built again along the copy's
  solved curves where a pattern's copy steps its values or a Table
  Pattern's row sets them (`PipeDef::placed_tool`): parallel arches whose
  feet the sketch holds on a base circle (the arch's radius an expression
  of the circle's and of the stepped row offset) change span copy by copy,
  the section the same; the warning `Pipe1 cannot be built again with
  stepped values` is gone for them. A path of edges, of a 3D sketch, of a
  curve feature or of another component's sketch, and a mirror's
  reflection, move the finished pipe as before.

### Feature definitions > patch

- `sketch_curves`: sketch curves in the loop beside `edges` and
  `openings`, each entry `{"sketch", "curves"}` (curves of a planar or a 3D
  sketch, projected ones too, as a boundary surface takes them; `chain`
  adds the curves joined to them; not
  `reversed`), so that a line across an opening closes part of it with
  free edges (the last example: two top free edges of an open tube 20 x 10
  and a sketch line from corner to corner across its top, a triangle).
  Their order does not matter; each curve's ends must meet the ends of the
  loop's edges or of another curve within 0.01 mm (the kernel joins them
  there). The patch only passes through them (G0, as `edge_continuity`
  cannot name them); `continuity` is for the edges. The kernel gets them
  in model space as `PatchLoopSpec::curves`; the patch depends on their
  sketches.

- Refused when added, in words: neither regions nor a loop (`a patch needs
  sketch regions or a loop of edges`); `opening` with `edges` or
  `openings` (`a patch fills its edges or an opening, not both`); a loop
  without `edges`, `openings` or `opening`, also `sketch_curves` alone (`no
  edges or opening to fill selected`); `sketch_curves` with `opening` (`a
  whole opening is a loop by itself; sketch curves close a loop with
  single edges`); `reversed` curves (`the sketch curves of a patch have no
  direction`); curves their sketch does not have; points `at` without an
  `opening`; a continuity of an edge not in `edges` (`edge … has a
  continuity of its own but is not an edge of the loop`) or two
  continuities of one edge; a point that is not finite.
