{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "save_component_as_design",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/save_component_as_design.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/save_component_as_design.json)

Saving a component as a design

## Native reference text

Saving a component as a design

| Query | Fields | Result |
|---|---|---|
| `save_component_as_design` | `component` | `component`, `name`, `references`, `blocked` (why it cannot be saved, or null) |

## Saving a component as a design

| Command | Fields | Result |
|---|---|---|
| `save_component_as_design` | `component` (uid or name), `path` (the design file to write), `replace` (default false), `base` (the folder of this design's file, for link paths; the folder it was read from or saved to when left out) | `component`, `path` (absolute), `references` (below), `replaced`, `link` (the path this design records for the new file, with `replace`; else null) |

## Save as Component: a Move/Copy frame's own references stay parametric

Follow-up of "Move/Copy frames in other components, offset and angle"
(mitcad#3432). `save_component_as_design` (and its query) handles a
frame of `frame_to_frame` that has a reference picked outside the saved
component this way:

- **Nothing of it inside** (a `coordinate_system` picked outside, or a
  point and axes all outside, or a point outside with its axes left
  out): the frame is fixed whole where it is at the timeline marker, as
  before: a fixed plane with its X, its flips folded in, its `offset`
  and `angle` kept.

- **A point and axes partly inside**: only the references outside are
  fixed, in the feature's component's coordinates, without their
  occurrence paths: the `origin` as a fixed point (`{"point"}`) where it
  is now, a `z_axis` or `x_axis` as a fixed axis (`{"origin",
  "direction"}`) along the direction it gives the frame now (a straight
  edge pointing away from the frame's origin as it is now), before the
  flips. The references inside, the flips, the offset and the angle stay
  as they are, so the frame still turns and moves with the saved
  component's own geometry in the new design.

- **Listed** in `references`: each reference outside once, `kind`
  `point` for a coordinate system or an origin and `axis` for an axis,
  `frozen` true (false, and the reference left as it is, when it cannot
  be found at the timeline marker).
