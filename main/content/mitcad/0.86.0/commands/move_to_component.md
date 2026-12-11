{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "move_to_component",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/move_to_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/move_to_component.json)

Moving features into components

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/move_to_component.json)

## Native command JSON Schema

Move Features into a Component: bodies (with the features that make them) or features go into one new component, or each group into its own. Result: components (component, occurrence, name, bodies, features each; created with an explicit destination). The move\_to\_component query previews it. Its reference: model\_reference \{"command": "move\_to\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "move_to_component" ` | Yes |  |  |
| ` bodies ` | ` array ` of (` string `) | No | The bodies to move (body uids, F2.b0) |  |
| ` component ` | ` string ` | No | The component: its uid (C2; C0 the root) or name |  |
| ` destination ` | ` object ` \| ` object ` | No | An explicit destination: an existing component seen at an occurrence path, or a new component under a parent seen at its occurrence path |  |
| ` features ` | ` array ` of (` string `) | No | Instead of bodies: the features to move (F3) |  |
| ` groups ` | ` array ` of (` array ` of (` string `)) | No | Instead: groups of bodies, a component of each |  |
| ` name ` | ` string ` | No | The new component's name (one component) |  |
| ` names ` | ` array ` of (` string `) | No | The components' names, one per group |  |
| ` source_occurrence ` | ` string ` | No | Where the bodies are seen; default the first path to their component: occurrence ids from the root, "O1/O4"; "" the root itself |  |
| ` together ` | ` boolean ` | No | Bodies a feature ties go into one component | default: ` false ` |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` destination `

- ` oneOf 1 ` — ` object `
    - ` component ` — ` string ` (required in this object): pattern: ` "^C[0-9]+$" `
    - ` kind ` — ` "existing" ` (required in this object)
    - ` occurrence ` — ` string ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` kind ` — ` "new" ` (required in this object)
    - ` name ` — ` string `
    - ` parent ` — ` string ` (required in this object): pattern: ` "^C[0-9]+$" `
    - ` parent_occurrence ` — ` string ` (required in this object)

### Structure: ` features `

- ` Array item ` — ` string `

### Structure: ` groups `

- ` Array item ` — ` array ` of (` string `)
    - ` Array item ` — ` string `

### Structure: ` names `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "bodies": [
      "F2.b0"
    ],
    "cmd": "move_to_component",
    "name": "Bracket"
  },
  {
    "cmd": "move_to_component",
    "groups": [
      [
        "F2.b0"
      ],
      [
        "F4.b0"
      ]
    ],
    "names": [
      "Base",
      "Lid"
    ]
  },
  {
    "bodies": [
      "F2.b0"
    ],
    "cmd": "move_to_component",
    "destination": {
      "kind": "new",
      "name": "Pin",
      "parent": "C1",
      "parent_occurrence": "O1"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move Features into a Component: bodies (with the features that make them) or features go into one new component, or each group into its own. Result: components (component, occurrence, name, bodies, features each; created with an explicit destination). The move_to_component query previews it. Its reference: model_reference {\"command\": \"move_to_component\"}.",
  "examples": [
    {
      "bodies": [
        "F2.b0"
      ],
      "cmd": "move_to_component",
      "name": "Bracket"
    },
    {
      "cmd": "move_to_component",
      "groups": [
        [
          "F2.b0"
        ],
        [
          "F4.b0"
        ]
      ],
      "names": [
        "Base",
        "Lid"
      ]
    },
    {
      "bodies": [
        "F2.b0"
      ],
      "cmd": "move_to_component",
      "destination": {
        "kind": "new",
        "name": "Pin",
        "parent": "C1",
        "parent_occurrence": "O1"
      }
    }
  ],
  "properties": {
    "bodies": {
      "description": "The bodies to move (body uids, F2.b0)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "cmd": {
      "const": "move_to_component"
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    },
    "destination": {
      "description": "An explicit destination: an existing component seen at an occurrence path, or a new component under a parent seen at its occurrence path",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "component": {
              "pattern": "^C[0-9]+$",
              "type": "string"
            },
            "kind": {
              "const": "existing"
            },
            "occurrence": {
              "type": "string"
            }
          },
          "required": [
            "kind",
            "component",
            "occurrence"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "new"
            },
            "name": {
              "type": "string"
            },
            "parent": {
              "pattern": "^C[0-9]+$",
              "type": "string"
            },
            "parent_occurrence": {
              "type": "string"
            }
          },
          "required": [
            "kind",
            "parent",
            "parent_occurrence"
          ],
          "type": "object"
        }
      ]
    },
    "features": {
      "description": "Instead of bodies: the features to move (F3)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "groups": {
      "description": "Instead: groups of bodies, a component of each",
      "items": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "type": "array"
    },
    "name": {
      "description": "The new component's name (one component)",
      "type": "string"
    },
    "names": {
      "description": "The components' names, one per group",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "source_occurrence": {
      "description": "Where the bodies are seen; default the first path to their component: occurrence ids from the root, \"O1/O4\"; \"\" the root itself",
      "type": "string"
    },
    "together": {
      "default": false,
      "description": "Bodies a feature ties go into one component",
      "type": "boolean"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "move_to_component",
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

Moving features into components

| Command | Fields | Result |
|---|---|---|
| `move_to_component` | `component` (default the root), `bodies`, `features`, or `groups`; `name` or `names`; `together` (default false); optional `source_occurrence` and `destination` below | `components`: `component`, `occurrence`, `name`, `bodies`, `features`; explicit destinations also return `created` |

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

## Decals

- **Its face** is a face reference (`{"body", "face"}`, see [References
  to geometry](#references-to-geometry)) with an optional `occurrence`
  (the body's UID path from the design root). Planar, cylindrical and
  conical faces take a decal. The face is found again by its topological
  name at the timeline marker each time the decal is asked for (a face
  renamed by a sketch change is followed, as references are), so the
  decal follows it when the model changes; one whose face is gone keeps
  its settings and says why (`error`) until it is put on another face.
  The `occurrence` follows the edits that move the body's occurrence or
  the body (mitcad#2527): Reparent Occurrence, `move_to_component` (also
  with an explicit `destination`, mitcad#2555) and
  `move_history_into_component`, a linked design that comes back with
  its root (mitcad#2441) and Save Component as Design with Replace.

- **The face's coordinates** (mm): on a planar face its plane's frame (the
  model origin projected onto the plane is the origin, the default x
  axis, as a sketch on the face has it), turned so that its normal points
  out of the material; on a cylindrical or conical face its development,
  as a sketch on such a face has it ([sketches on curved
  faces](#sketches-on-cylindrical-and-conical-faces)): `x` around the
  axis from the reference direction across it (the model X axis, else Y),
  to the right seen from outside, and `y` along the axis counted towards
  +Z (else +Y, else +X) from the face's low end (a cone's other end when
  the low end is its apex). On a curved face the decal is wrapped: its
  width is measured along the developed face. These are the coordinates
  of the face's component, so `move_to_component` into an existing
  component placed elsewhere (an explicit `destination`, mitcad#2555),
  which rebuilds the moved bodies in the destination's coordinates,
  rewrites the `center` and `angle` of the decals on their faces in the
  same undo step: the decals lie where they lay, the same way round.

## Construction sets

- **A deleted item leaves its set** in the step that deletes it, and so
  does an item moved into another component (`move_to_component`,
  `move_history_into_component`); a deleted component takes its sets
  along. Undo brings them back with the item. A body that a later feature
  consumes or that the marker rolls back stays a member, inactive.

## Construction planes moved into a component placed differently

`move_to_component` with an existing `destination` (see "Choosing an
existing or new destination" in [commands-2.md](commands-2.md)) also
takes construction planes when the destination is placed differently from
the source: the plane is made again in the destination's coordinates and
keeps its place and orientation in the design, its definition (an Offset
Plane's distance, a plane through points or lines) and its parameters. Its
origin datums (`"xy"`, `"x"`, `"origin"`, …) and fixed planes, axes and
points become fixed ones where they were (`{"origin", "normal",
"x_axis"}`, `{"origin", "direction"}`, `{"point"}`), a fixed plane's frame
is moved along; construction features, faces, edges and sketches it is
made from go with it (the move's dependency plan) or, held by other
components, are read through its links as before. A sketch on such a
plane moves with it and keeps its frame on the plane.

## Sketch profiles of other components through copies, moves, saves and replacements

Follows *Sketch profiles of another component*. A profile reference's
`link` (the occurrence a region of another component's sketch was picked
at, and the one the feature's component is seen at) is kept, or rewritten
as the other occurrence links are, by every edit that moves occurrences,
features or components, in every feature that takes profiles (Extrude,
Revolve, Sweep, Patch, Emboss, Helix, Cell Grid, Sheet Face with its panel
slots, Sheet Cut, Perforate's outline, a Flex item's profile and a Loft's
profile sections). The body stays where the design shows the regions:

- **Move Features into a Component** (`move_to_component`, into a new
  component or an existing one with `destination`): a moved sketch is
  read through its new occurrence; a moved feature sees the regions from
  its new component. An Extrude with a distance extent moves into an
  existing component placed elsewhere and keeps its body where it was.

## Moving features into components

A design often starts in the root: sketches, extrudes and fillets made
there, and components only later. The root then holds modelled bodies
and components (a hybrid assembly), and Create Components from Bodies
moves a body into a component without the features that made it.
`move_to_component` (mitcad#171, `document/move_features.rs`) moves the
features themselves into new components placed where they were, as if
they had been made there:

- **Everything** (no `bodies`, `features` or `groups`): every modelled
  feature of `component` (default the root) goes into one new component,
  placed in it at the identity and grounded; the component keeps only
  components and the features that place or relate them (Move and
  Position of occurrences, joints, rigid groups, assembly constraints).
  A feature that makes a component (a new-component operation, Component
  from Bodies) goes too when it uses what goes; the component it made
  stays placed where it is.

- **Bodies, features, groups:** `bodies` and `features` go into one new
  component with the features that made those bodies; `groups` (lists of
  bodies) into a component each, named after the body when it is one
  (otherwise `Component<n>`; `name` or `names` choose). Which features go
  follows the last recompute (the bodies each feature set, removed or
  read) and the references (for features after the marker, suppressed or
  failed): a feature goes with the features it refers to, those that
  refer to it and those that work on the same bodies.

- **Conflicts:** a feature that would belong to two components, or
  works on a body that stays (a combine or a cut through bodies of two
  groups, a sketch on a face of a body that stays, a sketch two groups
  use), refuses the move with the reason (`Combine1 ties Body1, Body2,
  which would go into different components; …`), unless `"together":
  true` keeps such bodies in one component (a body that would stay goes
  along). A feature that stays and uses what would go, which no
  occurrence path can follow (a Move of occurrences about an edge of a
  moving body), refuses it in every case.

- **Nothing moves:** features keep their uids, timeline order,
  parameters and the topological names of what they make. References
  from elsewhere take the new occurrence into their paths: sketch planes
  and projections of other components and combines' tools
  ([Geometry of other components](#geometry-of-other-components)),
  joint and constraint origins, Isolate, comments on the moved bodies and
  the drawings' recorded view bodies and picks of them (mitcad#1318); a
  moved feature's own links are
  seen from the new occurrence. The move is refused when a feature that
  worked fails after it, or a definition that checked no longer does.

- **Cut scopes follow** (mitcad#859): a moved extrusion's `cut_scope`
  (also a saved one of an extrusion that does not cut) takes the
  destination as its `context` (the component and its occurrence path)
  and so do its targets in the component it left; any scope's
  `excluded_bodies` of the bodies that went name their new place. What
  the component keeps stays named where it is: an automatic scope's
  exclusion of it, and another component's cut into it, then name both
  places. The same holds for an explicit `destination` and for
  `move_history_into_component`.

- `move_history_into_component` with `feature`, a `component_from_bodies`:
  the features that made its bodies go into the component it made, which
  then has their history (Paste New copies it), and the feature goes.
  Refused when one of them also works on a body that stays.

- Each command is one undo step (`Move Features of Root into Component1`,
  `Move History into Body1`).

| Command | Fields | Result |
|---|---|---|
| `move_to_component` | `component` (default the root), `bodies`, `features`, or `groups`; `name` or `names`; `together` (default false); optional `source_occurrence` and `destination` below | `components`: `component`, `occurrence`, `name`, `bodies`, `features`; explicit destinations also return `created` |
| `move_history_into_component` | `feature` | `component`, `name`, `features` |
| `set_hybrid_assembly` | `allowed` (default true) | |

| Query | Fields | Result |
|---|---|---|
| `move_to_component` | as the command, without the top-level `name` and `names` | `component`, `name`, `everything`, `bodies` (the component's at the marker: `uid`, `name`), `hybrid_assembly`, `groups` (`bodies` with names, `features` with `uid`, `name`, `type`), `conflicts` (`feature`, `name`, `groups` (indices), `staying` bodies, `message`), `together` (the expanded groups, or null), `problems`, `destinations`, `keep_together` (the requested boolean) |
| `feature_references` | `def` (a definition as `add_feature` takes it) | `features` it refers to, `components` they are in |

### Moving features into components > Choosing an existing or new destination

An existing component is identified by its UID and its full occurrence
path from the root:

```json
{"cmd":"move_to_component","component":"C1","features":["F5"],
 "source_occurrence":"O1",
 "destination":{"kind":"existing","component":"C3","occurrence":"O2/O4"}}
```

To create the component in the same atomic move, specify its parent and
optionally its name:

```json
{"cmd":"move_to_component","features":["F1"],
 "destination":{"kind":"new","parent":"C0","parent_occurrence":"","name":"Housing"}}
```

The empty occurrence path is the root. `source_occurrence` may be omitted
when there is exactly one placement of the source. Both source and target
(or a new component's parent) must have one placement in the whole design;
this includes repetitions through an ancestor. A repeated or unplaced
component is refused rather than selecting an arbitrary instance of its
shared definition. Source and destination paths are checked again when the
command executes.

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

## Body transfers

| Query | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` | `component`, `name` (the bodies' component), `source_occurrence`, `bodies` (`uid`, `name`), `destinations`: every placed component by occurrence path, the root first, as `move_to_component`'s rows (`component`, `name`, `occurrence`, `path`, `parent_occurrence`, `eligible`, `reason`) |
