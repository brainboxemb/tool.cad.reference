{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "explode_view",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/explode_view.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/explode_view.json)

Exploded views

## Native reference text

Exploded views

| Query | Fields | Result |
|---|---|---|
| `explode_view` | `name`, `time` (seconds into its animation; every step done when left out), `placements` (also where the bodies are in the design) | `name`, `component`, `seconds`, `time`; `steps`: each with `fraction` (how far it has gone at the time), `distance` (mm), `direction`, `angle` (radians) and `angle_degrees`, `axis` (`point`, `direction`), `translation`, and `offsets` (each part it moves with the step's motion as a 4 x 4 `transform`); `parts`: each part the steps move with its whole offset (`translation`, `transform`), in the component's coordinates; `trails` (`step`, the part, `from`, `to`); `warnings`; with `placements`: `placements` (`path` from the root, `transform` in the design) of the occurrences that move, `body_placements` (`path`, `body`, `transform`) of the component's own bodies that move, and `design_trails` (`[from, to]` in the design), at each placement of the component |

## Exploded views

A step whose value or geometry cannot
be read, or whose parts are all gone, moves nothing, and the
`explode_view` query says why in its `warnings` (`Explode1, Step 2: its
direction cannot be found (…)`).
