{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "transfer_bodies",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/transfer_bodies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/transfer_bodies.json)

Body transfers

## Native reference text

Body transfers

| Query | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` | `component`, `name` (the bodies' component), `source_occurrence`, `bodies` (`uid`, `name`), `destinations`: every placed component by occurrence path, the root first, as `move_to_component`'s rows (`component`, `name`, `occurrence`, `path`, `parent_occurrence`, `eligible`, `reason`) |

## Selection sets

- **A moved item takes its members along** (mitcad#2219), in the undo
  step that moves it: the features (and the bodies they made) that
  `move_to_component` (into new components or a `destination`) or
  `move_history_into_component` puts into another component are placed by
  the occurrence path that leads there now, and so are the bodies a
  `transfer_bodies` moves (seen at its source's path: at its
  destination's); an occurrence reparented (`reparent_occurrence`) takes
  the paths through it along (the occurrence's own member and what it
  places); Save Component as Design with Replace renames the members'
  references as it renames the comments'. A member that becomes one the
  set has already is kept once. Undo puts them back with the move. Deleting
  or rolling back a body transfer later does not take its bodies' members
  back to the source.

## Body transfers

A `body_transfer` feature (mitcad#465, `features/body_transfer.rs`) moves
bodies of another component into its own component, an existing one, at
its point of the timeline. [Moving features into
components](#moving-features-into-components) moves the features that made
the bodies, as if they had been made in the destination; Create Components
from Bodies makes a new component of each body. A body transfer moves only
the bodies, from where it is on the timeline:

| Command | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` (optional: where they are seen, the first path to their component by default), `destination`: `{"component": "C2" or a name, "occurrence": "O2/O4"}` (the occurrence path optional, as `source_occurrence`), `name` (optional) | `uid`, `name`, `component`, `component_name`, `bodies` |

`transfer_bodies` adds the feature at the marker in the destination, one
undo step `Move Body1 into Bracket` (`Move 2 bodies into Bracket`).
Refused, changing nothing, when the bodies are not of one component at
the marker, the destination is their component, a linked component or a
library part, the policy refuses it, or the transfer (or a feature that
worked before) would fail. Features after the marker are not computed:
one of the source that works on a moved body later fails when the marker
passes it, with the reason above.
