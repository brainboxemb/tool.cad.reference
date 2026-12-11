{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "reparent_occurrence",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/reparent_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/reparent_occurrence.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/reparent_occurrence.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `reparent_occurrence` | `occurrence` (path from the root), `parent` (path; empty: the root), `with` (more paths of the same parent that go along, mitcad#1847) | see [Moving an occurrence to another parent](commands-2.md#moving-an-occurrence-to-another-parent) |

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

## Interference checks kept in the document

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
until it is edited or the body comes back (an undo). A body's occurrence
that is gone (deleted, or placing another component since) is said the
same way, after the gone bodies: "the occurrence of one of its bodies is
not in the design at the timeline marker: edit the check to choose its
bodies again", "the occurrences of 2 of its bodies …". Moving an
occurrence into another component (`reparent_occurrence`) takes the paths
through it along.

## Sketch profiles of other components through copies, moves, saves and replacements

Follows *Sketch profiles of another component*. A profile reference's
`link` (the occurrence a region of another component's sketch was picked
at, and the one the feature's component is seen at) is kept, or rewritten
as the other occurrence links are, by every edit that moves occurrences,
features or components, in every feature that takes profiles (Extrude,
Revolve, Sweep, Patch, Emboss, Helix, Cell Grid, Sheet Face with its panel
slots, Sheet Cut, Perforate's outline, a Flex item's profile and a Loft's
profile sections). The body stays where the design shows the regions:

- **An occurrence moved into another component**
  (`reparent_occurrence`, where it stays in the design): the links
  through it take its new path, on either side. Before, a Patch, an
  Emboss, a Helix, a Cell Grid, a Loft or a sheet feature with such a
  link refused the move, and an Extrude's link was left at the old path.

## Moving an occurrence to another parent

`reparent_occurrence` (mitcad#219, `document/reparent.rs`) moves one
occurrence, with its component and everything placed in it, under another
parent: the root or a placed component. It is a hierarchy move, not a copy:
the occurrence keeps its uid, number, name, light bulb and grounding, its
component keeps its uid, features, bodies, parameters and history. Only its
parent changes, and its own placement, to
`inverse(new_parent_world) * old_parent_world * placement` so that it stays
where it is in the design at the timeline marker (through the parents the
old and the new way do not share; translated and rotated parents alike).

```json
{"cmd":"reparent_occurrence","occurrence":"O1/O2","parent":""}
```

`occurrence` is the occurrence's path from the root and `parent` the path
of the new parent's occurrence (empty: the root), by uids (`O1/O4`) or
names (`Assembly:1/Part:1`). The result has `occurrence`, `component`,
`path` (the new uid path), `path_name`, `parent` (the component),
`updated` (the references that followed it) and `features` (the features
that place it and went with it, below). One undo step, `Move Part:1 to
Root`; undo and redo restore or reapply the hierarchy, the placement, the
references and the carried features together.

**Several occurrences together** (mitcad#1847): `with` lists more
occurrences of the same parent (paths from the root) that go into the new
parent in the same step, as Move to Component does for the selected rows
or a rigid group's members:

```json
{"cmd":"reparent_occurrence","occurrence":"O2","with":["O3","O1"],"parent":"O4"}
```

Each keeps its place in the design as one would. A feature that places
only moved occurrences (a rigid group of them, a joint between two of
them) goes into the new parent whole, its paths as they were; one that
also places occurrences that stay is carried or split as below. The
result adds `moved` (each occurrence's `occurrence`, `component`, `path`
and `path_name`, the first one first; the other fields are the first
one's), the undo step is `Move Bearing:1, Tube:1 to Holder`, and
occurrences of different parents are refused (`Bearing:1 and Plate:1 are
in different components; …`).

## Folders of a component's occurrences

- **Reparenting** an occurrence (`reparent_occurrence`, Move to
  Component) leaves its folder: it comes into its new parent in none.

## Linked parts of a design

A linked insert takes the whole design (as before), or only chosen
parts of it: occurrences of the design, each by its path from the
design's root (the form `reparent_occurrence` uses: `O1/O4`, or names:
`Arm:1/Pin:2`), and bodies of the design's root by their uids.
