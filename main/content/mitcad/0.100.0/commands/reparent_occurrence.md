{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "reparent_occurrence",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/reparent_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/reparent_occurrence.json)

Moving items between components \> Moving an occurrence to another parent

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/reparent_occurrence.json)

## Native command JSON Schema

Moves an occurrence (and others of the same parent) under another parent, staying where it is in space. Result: as model\_reference \{"section": "Moving an occurrence to another parent"\} says. Its reference: model\_reference \{"command": "reparent\_occurrence"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "reparent_occurrence" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: occurrence ids from the root, "O1/O4"; "" the root itself |  |
| ` parent ` | ` string ` | No | The new parent's occurrence path from the root ("O1/O4"); "" or left out: the root | default: ` "" ` |
| ` with ` | ` array ` of (` string `) | No | More occurrences of the same parent that go along, by their paths from the root | default: ` [] ` |


### Structure: ` with `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "reparent_occurrence",
    "occurrence": "O3",
    "parent": "O1"
  },
  {
    "cmd": "reparent_occurrence",
    "occurrence": "O1/O4",
    "with": [
      "O1/O5"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves an occurrence (and others of the same parent) under another parent, staying where it is in space. Result: as model_reference {\"section\": \"Moving an occurrence to another parent\"} says. Its reference: model_reference {\"command\": \"reparent_occurrence\"}.",
  "examples": [
    {
      "cmd": "reparent_occurrence",
      "occurrence": "O3",
      "parent": "O1"
    },
    {
      "cmd": "reparent_occurrence",
      "occurrence": "O1/O4",
      "with": [
        "O1/O5"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "reparent_occurrence"
    },
    "occurrence": {
      "description": "The occurrence: occurrence ids from the root, \"O1/O4\"; \"\" the root itself",
      "type": "string"
    },
    "parent": {
      "default": "",
      "description": "The new parent's occurrence path from the root (\"O1/O4\"); \"\" or left out: the root",
      "type": "string"
    },
    "with": {
      "default": [],
      "description": "More occurrences of the same parent that go along, by their paths from the root",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "reparent_occurrence",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Moving items between components > Moving an occurrence to another parent

| Command | Fields | Result |
|---|---|---|
| `reparent_occurrence` | `occurrence` (its path from the root, by uids `O1/O4` or names `Assembly:1/Part:1`), `parent` (the path of the new parent's occurrence, by uids or names; empty or left out: the root), `with` (default empty: more occurrences of the same parent that go along, by their paths from the root) | `occurrence`, `component`, `path` (the new uid path), `path_name` (the names below the root), `parent` (the component), `updated` (the references that followed it), `features` (the features that place it and went with it), `moved` (each moved occurrence's `occurrence`, `component`, `path` and `path_name`, the first one first; the other fields are the first one's) |

#### Geometry of other components > Sketch profiles of another component > Profile links through copies, moves, saves and replacements

A profile reference's `link` is kept, or rewritten as the other occurrence
links are, by every edit that moves occurrences, features or components,
in every feature that takes profiles (the list above). The body stays where
the design shows the regions:

- **An occurrence moved into another component** (`reparent_occurrence`,
  where it stays in the design): the links through it take its new path,
  on either side, in every feature that takes profiles.

#### Feature definitions > curve_on_face > Curve on Face carried through copies, moves, saves and replacements

`face`, every entry of `faces`, the links and the points go through the
edits of the design together, so the curve keeps lying on its faces and a
Sweep, Loft or Pipe along it still builds:

- **Reparent** (`reparent_occurrence`) of the body's or of the curve's
  occurrence: the link takes the new paths; the faces are unchanged.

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

### Interference > Kept interference checks

The `interference` query with `name` runs a kept check on its bodies and
answers as for `bodies` given; with both `name` and `bodies` it is refused,
as is a name that is no interference check. Other fields of the
definition, and a body listed twice, are refused in commands and in
design files. `add_analysis` and `edit_analysis` refuse a body that is not
there at the marker. While a kept check's body is gone (deleted, or past
the marker) the `analyses` query gives its `error` in words without the
body's id ("one of its bodies is not in the design at the timeline
marker: edit the check to choose its bodies again", "2 of its bodies …"),
the query by its name is refused with the same words, and the check stays
until it is edited or the body comes back (an undo). A body kept with its
occurrence counts as gone, with the same words and in the same count,
while that occurrence no longer places the body's component (deleted, or
placing another component since). Moving an occurrence into another
component (`reparent_occurrence`) takes the paths through it along.

#### Feature definitions > move > Free move by values and its pivot

- `axes` (optional, the rows of a rotation, the identity when left out)
  is written only when the coordinates under the feature are turned:
  Reorient Design and a move of the occurrence into another component
  (`reparent_occurrence`) turn the pivot and the axes and keep the values
  and their parameters, so the motion stays the one they gave.

- A `move_occurrence` of several occurrences by `free_values` is a Move
  by values and cannot be split by `reparent_occurrence`, as
  `translate_xyz` cannot.

## Components and occurrences

- **Elsewhere.** An occurrence moves to another parent with
  `reparent_occurrence` ([Moving an occurrence to another
  parent](#moving-an-occurrence-to-another-parent)); `set_occurrence_flexible`
  makes an occurrence flexible: its component's joints move in its parent
  for it alone, and its free parts are placed there by the parent's joints
  alone ([Flexible subassemblies](#flexible-subassemblies)).

### Components and occurrences > Free Move by values

- `axes` (optional, the rows of a rotation, the identity when left out)
  is written only when the coordinates under the feature are turned:
  Reorient Design and a move of the occurrence into another component
  (`reparent_occurrence`) turn the pivot and the axes and keep the values
  and their parameters, so the motion stays the one they gave. Axes that
  are not a rotation are refused: `a free move's axes must be a rotation`.

- A `free` matrix is read and kept (the `.f3d` import's moves, design
  files that hold one); the panel's edit gives the stored matrix back
  unchanged while its values are as loaded, and writes `free_values` once
  one changes. A `move_occurrence` of several occurrences by `free_values`
  is a Move by values and cannot be split by `reparent_occurrence`, as
  `translate_xyz` cannot.

### Folders and order of occurrences > Folders of a component's occurrences

- **Reparenting** an occurrence (`reparent_occurrence`, Move to
  Component) leaves its folder: it comes into its new parent in none.

## Moving items between components

Three operations move model content from one component to another
without changing where anything is in the design: Move to Component
moves features (and the bodies they make) into a new or an existing
component, `reparent_occurrence` moves an occurrence under another
parent, and a Body Transfer moves bodies alone, at its point of the
timeline. Create Components from Bodies (`components_from_bodies`)
moves a body into a new component without the features that made it.

### Moving items between components > Moving an occurrence to another parent

`reparent_occurrence` (`document/reparent.rs`) moves one occurrence, with
its component and everything placed in it, under another parent: the root
or a placed component. It is a hierarchy move, not a copy: the occurrence
keeps its uid, number, name, light bulb and grounding, its component keeps
its uid, features, bodies, parameters and history. Only its parent
changes, and its own placement, to
`inverse(new_parent_world) * old_parent_world * placement` so that it
stays where it is in the design at the timeline marker (through the
parents the old and the new way do not share; translated and rotated
parents alike).

```json
{"cmd":"reparent_occurrence","occurrence":"O1/O2","parent":""}
{"cmd":"reparent_occurrence","occurrence":"O2","with":["O3","O1"],"parent":"O4"}
{"query":"reparent_occurrence","occurrence":"O1/O2","parent":""}
```

| Query | Fields | Result |
|---|---|---|
| `reparent_occurrence` | `occurrence`; optionally `parent` and `with`, as the command's | `occurrence`, `name`, `path`, `path_name` (`Root/Assembly:1/Part:1`), `component`, `component_name`, `parent`, `parent_path`, `grounded` (of the first occurrence), `occurrences` (every occurrence that moves: `occurrence`, `name`, `path`, `path_name`), `rigid_group` (the other members of the rigid groups that hold them, and of the groups that hold those, in the same form), `contents` (`occurrences`: the paths placed in it below it, each from its moved occurrence when several move; `components`, `bodies`, `features`: counts), `problems` (why the occurrence cannot move at all), `destinations` (every placement of the root and of each component: `component`, `name`, `occurrence`, `path`, `parent_occurrence`, `current`, `eligible`, `reason`, `reasons`); with `parent` also `plan` |

### Interference checks > Interference checks kept as analyses

- **Reparenting.** Moving an occurrence into another component
  (`reparent_occurrence`) rewrites the kept paths through it.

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

## Simulation studies in copies and moves

A study names bodies with the occurrences they are studied at, and faces,
edges and vertices without one. All of it follows the commands that change
those, so that the study goes on being about the same parts of the design:

- **Moves** (`reparent_occurrence`, `move_to_component`): the occurrences
  lead to where the bodies, the geometry and the coordinate systems are now.
  `updated` of `reparent_occurrence` names the studies that followed.
