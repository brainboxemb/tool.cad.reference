{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "explode_view",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/explode_view.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/explode_view.json)

Exploded views \> Explode view commands and queries

## Upstream example (not replay-verified)

```json
{
  "name": "Explode1",
  "query": "explode_view",
  "time": 1.5
}
```

## Native reference text

Exploded views > Explode view commands and queries

| Query | Fields | Result |
|---|---|---|
| `explode_view` | `name`, `time` (seconds into its animation; every step done when left out), `placements` (also where the bodies are in the design) | `name`, `component`, `seconds`, `time`; `steps`: each with `fraction` (how far it has gone at the time), `distance` (mm), `direction`, `angle` (radians) and `angle_degrees`, `axis` (`point`, `direction`), `translation`, and `offsets` (each part it moves with the step's motion as a 4 x 4 `transform`); `parts`: each part the steps move with its whole offset (`translation`, `transform`), in the component's coordinates; `trails` (`step`, the part, `from`, `to`); `warnings`; with `placements`: `placements` (`path` from the root, `transform` in the design) of the occurrences that move, `body_placements` (`path`, `body`, `transform`) of the bodies that move by themselves (the component's own, and single placed ones: theirs goes before their occurrence's entry in `placements`), and `design_trails` (`[from, to]` in the design), at each placement of the component |

### Exploded views > Explode view commands and queries

- **A step that cannot be worked out:** a step whose value or geometry
  cannot be read, or whose parts are all gone, moves nothing, and the
  `explode_view` query says why in its `warnings` (`Explode1, Step 2: its
  direction cannot be found (…)`).

### Exploded views > Explode views and edits of the design

- **Deleted occurrences.** An occurrence (or a component) deleted leaves
  the views' steps in the undo step that deletes it, and the command's
  result says so in words among its `warnings`: `Lid:1 was removed: the
  explode view Explode1 no longer moves it`; a view of a deleted
  component goes with it (`the explode view Explode1 was removed with its
  component`). Undo puts them back. A step whose direction or axis is
  taken from geometry of the deleted occurrence (or of one that leaves the
  view's component, below) stays: it no longer moves along it or turns
  about it, and `explode_view` says that its geometry is gone, also after
  the design is saved and opened again.
