{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "move_to_component",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/move_to_component.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/move_to_component.json)

Moving features into components

## Native reference text

Moving features into components

| Query | Fields | Result |
|---|---|---|
| `move_to_component` | as the command, without the top-level `name` and `names` | `component`, `name`, `everything`, `bodies` (the component's at the marker: `uid`, `name`), `hybrid_assembly`, `groups` (`bodies` with names, `features` with `uid`, `name`, `type`), `conflicts` (`feature`, `name`, `groups` (indices), `staying` bodies, `message`), `together` (the expanded groups, or null), `problems`, `destinations`, `keep_together` (the requested boolean) |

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
