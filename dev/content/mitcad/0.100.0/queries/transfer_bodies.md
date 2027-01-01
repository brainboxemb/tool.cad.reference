{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "transfer_bodies",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/transfer_bodies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/transfer_bodies.json)

Moving items between components \> Body transfers: body\_transfer

## Native reference text

Moving items between components > Body transfers: body_transfer

| Query | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` (optional) | `component`, `name` (the bodies' component), `source_occurrence`, `bodies` (`uid`, `name`), `destinations`: every placed component by occurrence path, the root first, as `move_to_component`'s rows (`component`, `name`, `occurrence`, `path`, `parent_occurrence`, `eligible`, `reason`) |

## Selection sets

- **A moved item takes its members along**, in the undo step that moves
  it: the features (and the bodies they made) that `move_to_component`
  (into new components or a `destination`) or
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

### Moving items between components > Body transfers: body_transfer

A `body_transfer` feature (`features/body_transfer.rs`) moves bodies of
another component into its own component, an existing one, at its point
of the timeline. [Moving features into
components](#moving-features-into-components) moves the features that
made the bodies, as if they had been made in the destination; Create
Components from Bodies makes a new component of each body. A body
transfer moves only the bodies, from where it is on the timeline:

```json
{"cmd": "transfer_bodies", "bodies": ["F2.b0"], "destination": {"component": "C2", "occurrence": "O1"}}
{"query": "transfer_bodies", "bodies": ["F2.b0"]}
```

| Command | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` (optional: where they are seen, the first path to their component by default), `destination`: `{"component": "C2" or a name, "occurrence": "O2/O4"}` (the occurrence path optional, as `source_occurrence`), `name` (optional: the feature's) | `uid`, `name` (the transfer feature's), `component`, `component_name`, `bodies` |

## Remove Component: remove_component

- **From the feature on** the placement is not in the `components` query's
  tree and counts, `instances`, bills of materials and other counts,
  interference and mass, what a link to the design brings, and the
  destinations of Move to Component and `transfer_bodies`. Whether the
  occurrence is `visible` does not matter. The bodies left in a component
  whose every placement is ended are in no query, print plate or file of the
  whole design (`properties`, the print checks, `export` without `bodies`);
  one named in `bodies` is still measured or written, in the component's own
  coordinates (`Document::removed_bodies`). An automatic cut scope passes the
  placement over; one that names it fails as for a component not placed there yet.
