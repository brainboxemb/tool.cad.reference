{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "move_to_component",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/move_to_component.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/move_to_component.json)

Moving items between components \> Moving features into components

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "query": "move_to_component"
}
```

## Native reference text

Moving items between components > Moving features into components

| Query | Fields | Result |
|---|---|---|
| `move_to_component` | as the command, without the top-level `name` and `names`: `component`, `bodies`, `features`, `groups`, `together`, `source_occurrence`, `destination` | `component`, `name`, `everything`, `bodies` (the component's at the marker: `uid`, `name`), `hybrid_assembly`, `groups` (`bodies` with names, `features` with `uid`, `name`, `type`), `conflicts` (`feature`, `name`, `groups` (indices), `staying` bodies, `message`), `together` (the expanded groups, or null), `problems` (with `destination`, also its refusal reason), `destinations` (one row per placed component context, the root included: `component`, `name`, `occurrence`, `path`, `parent_occurrence`, `eligible`, `reason`, `can_create`, `create_reason`), `keep_together` (the requested boolean) |

## Design policy

**Enforcement.** Every JSON command and preview (`Document::command`,
`run_script`, `preview`, the bridge's `add_base_feature`) is checked:
the change is computed on a copy of the definition and refused, with the
reason, when it adds a violation, before anything is evaluated or
committed. Violations are counted per owner, setting, object and owner on
the other side, so editing an existing sketch or feature that breaks a
setting is allowed, a new link of it that breaks one is not, and removing
violations always is. Moves (`move_to_component`, also into an existing
component), pastes, inserts and new components are covered by the same
check: a move that would put a sketch where sketches are refused, or
change which owner an existing link reaches into one that refuses it, is
refused atomically. Importers that call the model directly replay a file
as it is and are not checked (`Document::without_policy_checks` around
commands they run). Activating an owner is always allowed; nothing is
redirected into another component, except a new component (below).

#### Geometry of other components > Sketch profiles of another component > Profile links through copies, moves, saves and replacements

A profile reference's `link` is kept, or rewritten as the other occurrence
links are, by every edit that moves occurrences, features or components,
in every feature that takes profiles (the list above). The body stays where
the design shows the regions:

- **Move Features into a Component** (`move_to_component`, into a new
  component or an existing one with `destination`): a moved sketch is read
  through its new occurrence; a moved feature sees the regions from its new
  component. An Extrude with a distance extent moves into an existing
  component placed elsewhere and keeps its body where it was.

#### Feature definitions > curve_on_face > Curve on Face carried through copies, moves, saves and replacements

`face`, every entry of `faces`, the links and the points go through the
edits of the design together, so the curve keeps lying on its faces and a
Sweep, Loft or Pipe along it still builds:

- **Move Features into a Component** (`move_to_component`, a new
  component or an existing one placed the same way): the faces keep
  their names; a body moved along stays the curve's own, a linked one is
  seen from the new component. An existing destination placed
  differently is refused, saying that the curve cannot keep its geometry
  between placements.

#### Feature definitions > construction_plane, construction_axis, construction_point > Construction planes moved into a component placed differently

`move_to_component` with an existing `destination` ([Choosing an
existing or new destination](assemblies.md#choosing-an-existing-or-new-destination)) also
takes construction planes when the destination is placed differently from
the source: the plane is made again in the destination's coordinates and
keeps its place and orientation in the design, its definition (an Offset
Plane's distance, a plane through points or lines) and its parameters. Its
origin datums (`"xy"`, `"x"`, `"origin"`, …) and fixed planes, axes and
points become fixed ones where they were (`{"origin", "normal",
"x_axis"}`, `{"origin", "direction"}`, `{"point"}`), a fixed plane's frame
is moved along; construction features, faces, edges and sketches it is
made from go with it (the move's dependency plan) or, held by other
components, are read through its links. A sketch on such a plane moves
with it and keeps its frame on the plane.

## Construction sets

- **A deleted item leaves its set** in the step that deletes it, and so
  does an item moved into another component (`move_to_component`,
  `move_history_into_component`); a deleted component takes its sets
  along. Undo brings them back with the item. A body that a later feature
  consumes or that the marker rolls back stays a member, inactive.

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

### Moving items between components > Moving features into components

A design often starts in the root: sketches, extrudes and fillets made
there, and components only later. The root then holds modelled bodies
and components (a hybrid assembly). `move_to_component`
(`document/move_features.rs`) moves the features themselves into new
components placed where they were, as if they had been made there, or
into an existing component ([Choosing an existing or new
destination](#choosing-an-existing-or-new-destination)).

| Command | Fields | Result |
|---|---|---|
| `move_to_component` | `component` (uid or name; default the root); `bodies` and `features` (one new component), or `groups` (lists of bodies, a component each; not with `bodies` or `features`); none of them: everything; `name` (one component) or `names` (one per group; not both, and neither with `destination`); `together` (default false); `source_occurrence` (only with `destination`: the source's occurrence path from the root, checked against its one placement); `destination` (optional: `{"kind": "existing", "component": "C3", "occurrence": "O2/O4"}` or `{"kind": "new", "parent": "C0", "parent_occurrence": "", "name": "Housing"}`, the name optional) | `components`: per new component `component`, `occurrence`, `name`, `bodies`, `features`; with `destination` one entry, its `occurrence` the full occurrence path from the root (empty for the root), and `created` |
| `move_history_into_component` | `feature`: a `component_from_bodies` | `component`, `name`, `features` |
| `set_hybrid_assembly` | `allowed` (default true; false asks again) | |

### Moving items between components > Body transfers: body_transfer

A `body_transfer` feature (`features/body_transfer.rs`) moves bodies of
another component into its own component, an existing one, at its point
of the timeline. [Moving features into
components](#moving-features-into-components) moves the features that
made the bodies, as if they had been made in the destination; Create
Components from Bodies makes a new component of each body. A body
transfer moves only the bodies, from where it is on the timeline:

| Query | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` (optional) | `component`, `name` (the bodies' component), `source_occurrence`, `bodies` (`uid`, `name`), `destinations`: every placed component by occurrence path, the root first, as `move_to_component`'s rows (`component`, `name`, `occurrence`, `path`, `parent_occurrence`, `eligible`, `reason`) |

## Component links in copies and moves

- **Moves** (`move_to_component`, `reparent_occurrence`): the links lead to
  where the geometry is now, also those a feature only remembers: a
  projection's with Projection Link off, and a detached reference's. Image
  references, the direction of gravity, mass overrides, View › Show per
  occurrence and the picks of CAM setups and nests lead there too, and the
  items through other placements stay. In an existing destination placed
  otherwise than the source, an image keeps its place and turn in the
  design, and a body's measured center and inertia, its own grain direction
  and its direction down onto the print bed are rewritten in the
  destination's coordinates. A drawing's hatch choices and the leaders and
  offsets between its views stay on the bodies that moved, and Isolate, the
  display's and each Display State's, on the items it showed. A hatch
  choice never keeps an occurrence from leaving the drawing's component; it
  then has no effect. Simulation studies follow, and the copies of a moved
  body on a nest's sheets stay where they are, also in a destination placed
  otherwise. `updated` of `reparent_occurrence` names the images,
  setups, nests and studies that followed, and `Gravity`, `Mass overrides`,
  `View › Show`, `Isolate`, `Selectable` and `Origins`.
  Analyses show what they showed: a section, a minimum distance, an
  interference check and every other analysis of what moved finds it at
  its new occurrence. In a destination placed otherwise, a section through
  the axis of a round face or edge gets the `angle` (and where needed the
  `flip` and `offset`) that keeps its plane, and a draft's or an
  accessibility analysis' `flip` keeps its side; a section through such an
  axis that turns about another one is kept as a fixed plane.
  Annotations on a body, a face, a sketch or construction geometry that
  moved show what they showed too. In a destination placed otherwise, the
  point a note was picked at (`at`) and the directions of an annotation's
  `plane` are rewritten in the destination's coordinates. A sketch is drawn
  where it was made: its place (`set_sketch_place`) leads to its component
  there, and a sketch that goes into the root has none.
  Unselectable bodies, sketches and occurrences stay so, and the origins of
  occurrences shown by their eyes stay shown. What leaves an occurrence
  that is unselectable whole gets an entry of its own, so that the view
  does not pick it where it went either. A joint that a motion study or an Assembly Position
  moved for a flexible occurrence alone, and that the move took out of it,
  is moved in the flexible occurrence that holds it now, or as itself when
  none does.

## When components were made and copied

The `timeline` query, when the design has any:

- `entries`, in timeline order, each with
  - `occurrence`: the occurrence the operation placed (one entry each);
  - `kind`: `new_component` (`create_component`), `paste`
    (`copy_occurrence`), `paste_new`, `move_features` and
    `move_to_component` (`move_to_component` without and with a new
    `destination`; `move_history_into_component` is `move_features`, in the
    place of the feature it takes away), `insert_component` and
    `insert_from_library` (`insert_component` with `link` false, or of a
    component the design has already in the same values);
  - `name`: the occurrence's name now (`Bolt:2`); `component`: what it
    places; `parent`: the component it is placed in;
  - `position`: the number of features before it. Several entries can have
    the same one; `paste_new` is right before the features it copied;
  - `before_marker`: whether it is before the timeline marker.

## Decals

- **Its face** is a face reference (`{"body", "face"}`, see
  [References to geometry](core.md#references-to-geometry)) with an
  optional `occurrence` (the body's UID path from the design root). A
  face that unrolls flat takes a decal: a planar, cylindrical or conical
  face, and a general cylinder or cone (a face whose straight lines run
  side by side or meet in one point). The face is found again by its
  topological name at the timeline marker each time the decal is asked
  for (a face renamed by a sketch change is followed, as references
  are), so the decal follows it when the model changes; one whose face is
  gone keeps its settings and says why (`error`) until it is put on
  another face. The `occurrence` follows the edits that move the body's
  occurrence or the body: Reparent Occurrence, `move_to_component` (also
  with an explicit `destination`) and `move_history_into_component`, a
  linked design that comes back with its root and Save Component as
  Design with Replace.

- **The face's coordinates** (mm): on a planar face its plane's frame
  (the model origin projected onto the plane is the origin, the default
  x axis, as a sketch on the face has it), turned so that its normal
  points out of the material; on a cylindrical or conical face its
  development, as a sketch on such a face has it
  ([sketches on curved faces](sketch-geometry.md#sketches-on-round-faces)):
  `x` around the axis from the reference direction across it (the model
  X axis, else Y), to the right seen from outside, and `y` along the axis
  counted towards +Z (else +Y, else +X) from the face's low end (a cone's
  other end when the low end is its apex); on a general cone or cylinder
  its development with the origin at the face's middle
  ([Tapers, Emboss offsets and decals on general cones and cylinders](sweeps-surfaces.md#sketches-on-general-cones-and-cylinders)).
  On a curved face the decal is wrapped: its width is measured along the
  developed face. These are the coordinates of the face's component, so
  `move_to_component` into an existing component placed elsewhere (an
  explicit `destination`), which rebuilds the moved bodies in the
  destination's coordinates, rewrites the `center` and `angle` of the
  decals on their faces in the same undo step: the decals lie where they
  lay, the same way round.

## Simulation studies in copies and moves

A study names bodies with the occurrences they are studied at, and faces,
edges and vertices without one. All of it follows the commands that change
those, so that the study goes on being about the same parts of the design:

- **Moves** (`reparent_occurrence`, `move_to_component`): the occurrences
  lead to where the bodies, the geometry and the coordinate systems are now.
  `updated` of `reparent_occurrence` names the studies that followed.
