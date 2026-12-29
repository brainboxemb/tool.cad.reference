{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "save_component_as_design",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/save_component_as_design.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/save_component_as_design.json)

Saving a component as a design

## Upstream example (not replay-verified)

```json
{
  "component": "C2",
  "query": "save_component_as_design"
}
```

## Native reference text

Saving a component as a design

| Query | Fields | Result |
|---|---|---|
| `save_component_as_design` | `component` | `component`, `name`, `references`, `blocked` (why it cannot be saved, or null) |

### Properties > Values that refer to other values

- **Copies.** A component copied into another design (`insert_component`
  with `link` false, `save_component_as_design`) brings the parameters
  that its properties, its occurrences' and its bodies' refer to, also
  those nothing else reads. One whose name that design has for another
  parameter takes a free name (`Length_1`), and the copied values refer to
  it. In a copy within the design (`paste_new`, making an occurrence
  unique) a reference to a dimension of the component names the copy's
  own dimension, and a user parameter is shared as before; the
  occurrence made unique follows with its own values too.

### Parameters and properties in drawings' texts > Parameters in drawings' texts

- **Copied** with the drawing's component into another design
  (`insert_component` with `link` false, `save_component_as_design`): the
  parameters the texts name come along. One whose name that design has for
  another takes a free name (`Length_1`), and the copied texts name it. In
  a copy within the design (`paste_new`, `make_unique`) they name the
  copied features' own parameters, and the shared ones as before.

#### Geometry of other components > Sketch profiles of another component > Profile links through copies, moves, saves and replacements

A profile reference's `link` is kept, or rewritten as the other occurrence
links are, by every edit that moves occurrences, features or components,
in every feature that takes profiles (the list above). The body stays where
the design shows the regions:

- **Save Component as Design** (`save_component_as_design`), and a design
  edited in place: a sketch outside the saved component whose profiles a
  feature of it takes is copied into the new design as a sketch of the
  feature's component, right before it, on a fixed frame where the link
  shows the sketch then (its linked projections as fixed curves, its own
  dimensions copied); the feature takes the copy, without a link, and the
  references list it as `{"kind": "profile", "frozen": true, …}`
  ("Extrude1: its profiles of Support:1, frozen at its current geometry").
  A Loft's sections of one sketch picked at two occurrences each take a
  copy of their own. A sketch on a curved face, a 3D sketch, or one without
  a result, cannot be copied so: the save is refused, as with other
  references it cannot carry, and the refusal names the feature, the
  occurrence and the reason ("Extrude1: its profiles of Support:1, left
  out: a sketch on a curved face cannot be copied"). What a Sweep or a
  Loft takes of a sketch its path runs along is copied with it ([Paths
  along other components'
  curves](linked-designs.md#paths-along-curves-of-another-component)).
  Regions bounded by the face the sketch lies on are not carried by the
  copy. A sketch inside the saved component keeps its link, by the new
  design's paths.

## Links between components in copies and moves

- **Replace with a link** (`save_component_as_design` with `replace`) is
  refused while a feature outside is on a sketch, a curve or construction
  geometry of the component, or a Shaft Spline mates with one in it: a
  linked component keeps none of them for it.

## Saving a component as a design

| Command | Fields | Result |
|---|---|---|
| `save_component_as_design` | `component` (uid or name), `path` (the design file to write), `replace` (default false), `base` (the folder of this design's file, for link paths; the folder it was read from or saved to when left out) | `component`, `path` (absolute), `references` (below), `replaced`, `link` (the path this design records for the new file, with `replace`; else null) |

## Simulation studies in copies and moves

A study names bodies with the occurrences they are studied at, and faces,
edges and vertices without one. All of it follows the commands that change
those, so that the study goes on being about the same parts of the design:

- **Replace with a link** (`save_component_as_design` with `replace`) and
  **Discard History** (`discard_history`): the study names the component's
  new bodies and their faces. A direction, an axis or a liquid's surface taken from
  an origin, a sketch line or construction geometry that goes is fixed
  where it was, also when only the placement it was read at goes and its part
  is placed elsewhere too. A coordinate system that goes, or whose
  component's first placement does, is given up for the axes of
  the component's occurrence, or the design's when the component is the
  design itself, and the load's or support's numbers are turned into those,
  so that it acts as before. A load on an area whose sketch goes keeps the
  exact curves of its profiles as the area's `outline`, where they were,
  so it acts on the same part of the same body.
