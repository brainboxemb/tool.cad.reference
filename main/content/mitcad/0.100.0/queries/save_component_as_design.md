{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "save_component_as_design",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/save_component_as_design.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/save_component_as_design.json)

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

### Parameters and properties in drawings > Parameters in drawings' texts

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
  curves](linked-designs.md#paths-on-another-component)).
  Regions bounded by the face the sketch lies on are not carried by the
  copy. A sketch inside the saved component keeps its link, by the new
  design's paths.

## Directions of a moved body

| What turns the body | The directions |
|---|---|
| [`move`](#move) without `copy` | turn with it |
| [`align`](#align) | turn with it |
| [`body_transfer`](assemblies.md#body-transfers-body_transfer) | are converted with it into the other component's coordinates |
| [`reorient_design`](#what-reorient-design-rewrites) | turn with it, also those of an imported body |
| [`scale`](#scale), and what changes a body without moving it | stay |
| a `move` with `copy`, a pattern, a mirror | stay on the body; the copies have none of their own |
| a move of its component (`move_occurrence`, a joint) | stay, as the body does in its component |
| `move_to_component` into an existing component placed otherwise | are converted with the body into that component's coordinates |
| `discard_history` with `flatten`, `save_component_as_design` with `replace`, of a part placed turned | the new body's are turned as its shape is |

## Component links in copies and moves

- **Replace with a link** (`save_component_as_design` with `replace`) is
  refused while a feature outside is on a sketch, a curve or construction
  geometry of the component, or a Shaft Spline mates with one in it: a
  linked component keeps none of them for it. A face, an edge or a vertex
  that a feature outside names with its body is that body's own on the
  link's: both halves of a split body have a cut face of the same name. One
  named on a body made from the component's (a Derive's copy, a Combine's
  result) gets the name that its face has there afterwards. What such a body
  keeps for its faces (appearances and their expressions, filament materials,
  the print bed face, the faces of its print appearance) stays on the same
  faces.

## Saving a component as a design

| Command | Fields | Result |
|---|---|---|
| `save_component_as_design` | `component` (uid or name), `path` (the design file to write), `replace` (default false), `base` (the folder of this design's file, for link paths; the folder it was read from or saved to when left out) | `component`, `path` (absolute), `references` (below), `replaced`, `link` (the path this design records for the new file, with `replace`; else null) |

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Linked:** each body of the base feature takes its source's material
  and appearance as its own (`material`, `appearance` in the `bodies`
  query), and its entry of the base feature's `bodies` records them.
  When the link is read again (`update_links`, `update_link`,
  `update_library_parts` with another version or row), a body whose
  material is still the one its source gave takes the source's new one;
  a material set on the inserted body by hand (`set_body_material`) or
  by a material binding (`set_body_material` with `expression`) stays.
  Appearances follow the same rule. The bodies of a component replaced by
  a link to its saved design (`save_component_as_design` with `replace`)
  record the material and appearance they have of their own as given by
  the file, and follow it alike. So do those made of the default material
  of a component inside the replaced one: that material, and the
  appearance chosen with it, become the linked body's. A link shown by its
  envelope keeps its bodies' materials as they are.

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
