{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "create_component",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/create_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/create_component.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/create_component.json)

## Native command JSON Schema

Makes a new empty component with one occurrence in the active component. Result: component, occurrence, name; placed\_in, instead\_of and placement\_warning when it went beside an active component that takes no components. Its reference: model\_reference \{"command": "create\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "create_component" ` | Yes |  |  |
| ` activate ` | ` boolean ` | No | Activate the new component | default: ` true ` |
| ` name ` | ` string ` | No | Its name; default the next Component\<n\> |  |
| ` policy ` | ` string \| object ` | No | Its design policy: a preset (hybrid, part or assembly) or an object of settings (true or false) over the general defaults: sketches, features, components, attach\_to\_others, attachments\_from\_others, first\_sketch\_attaches, first\_sketch\_attachments\_from\_others, reference\_others, references\_from\_others, and movement (free, joints or play); the general defaults when left out |  |
| ` transform ` | ` array ` of (` array ` of (` number `)) \| ` object ` | No | Where its occurrence is placed; default where it is: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or \{"translation": \[x, y, z\] (mm, default 0), "rotation": \{"axis": \[x, y, z\], "angle": a number in radians or a text with an angle unit ("90 deg"), right-handed\}\} (the rotation about an axis through the origin, applied first) |  |


### Structure: ` transform `

- ` oneOf 1 ` — ` array ` of (` array ` of (` number `)): minItems: ` 3 `; maxItems: ` 4 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` number `
- ` oneOf 2 ` — ` object `
    - ` rotation ` — ` object `
        - ` angle ` — ` number \| string ` (required in this object): Radians, or a text with an angle unit ("90 deg", "1.5 rad"), read once
        - ` axis ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
    - ` translation ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "create_component",
    "name": "Bracket"
  },
  {
    "activate": false,
    "cmd": "create_component",
    "name": "Arm",
    "policy": "part",
    "transform": {
      "translation": [
        50,
        0,
        0
      ]
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a new empty component with one occurrence in the active component. Result: component, occurrence, name; placed_in, instead_of and placement_warning when it went beside an active component that takes no components. Its reference: model_reference {\"command\": \"create_component\"}.",
  "examples": [
    {
      "cmd": "create_component",
      "name": "Bracket"
    },
    {
      "activate": false,
      "cmd": "create_component",
      "name": "Arm",
      "policy": "part",
      "transform": {
        "translation": [
          50,
          0,
          0
        ]
      }
    }
  ],
  "properties": {
    "activate": {
      "default": true,
      "description": "Activate the new component",
      "type": "boolean"
    },
    "cmd": {
      "const": "create_component"
    },
    "name": {
      "description": "Its name; default the next Component<n>",
      "type": "string"
    },
    "policy": {
      "description": "Its design policy: a preset (hybrid, part or assembly) or an object of settings (true or false) over the general defaults: sketches, features, components, attach_to_others, attachments_from_others, first_sketch_attaches, first_sketch_attachments_from_others, reference_others, references_from_others, and movement (free, joints or play); the general defaults when left out",
      "type": [
        "string",
        "object"
      ]
    },
    "transform": {
      "description": "Where its occurrence is placed; default where it is: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or {\"translation\": [x, y, z] (mm, default 0), \"rotation\": {\"axis\": [x, y, z], \"angle\": a number in radians or a text with an angle unit (\"90 deg\"), right-handed}} (the rotation about an axis through the origin, applied first)",
      "oneOf": [
        {
          "items": {
            "items": {
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "maxItems": 4,
          "minItems": 3,
          "type": "array"
        },
        {
          "additionalProperties": false,
          "properties": {
            "rotation": {
              "additionalProperties": false,
              "properties": {
                "angle": {
                  "description": "Radians, or a text with an angle unit (\"90 deg\", \"1.5 rad\"), read once",
                  "type": [
                    "number",
                    "string"
                  ]
                },
                "axis": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              },
              "required": [
                "axis",
                "angle"
              ],
              "type": "object"
            },
            "translation": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "type": "object"
        }
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "create_component",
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

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `create_component` | `name` (optional; default the next `Component<n>`), `transform` (optional; default the identity), `activate` (default true), `policy` (optional: a preset name, built in (`hybrid`, `part`, `assembly`), stored by the project's design policy or the user's own, or an object of settings over the general defaults; the general defaults when left out; [Design policy](core.md#design-policy)) | `component`, `occurrence`, `name`; `placed_in`, `instead_of`, `placement_warning` when it went beside an active component that takes no components ([Design policy](core.md#design-policy)); `first` (true) when it is the only occurrence of the component it went into ([The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) |

## Design policy

**New designs** (`Document::new_design`, the bridge's
`new_design_document`, File > New, MCP's `document_create` and the live
`document_new`, a project's `new_design`) start with the root and an empty component `Component1`,
active, both with the general defaults: the first sketch or
feature goes into Component1, Component1 takes components, and a
component's sketches may lie on Component1's faces. Component1 is named
as any new component is (`Component1`, `Component2`, …); a design file
keeps the name it stores (`Part1` in older designs). Neither policy is stored, as they are the defaults. They are in
millimetres unless made in another unit (`Document::new_design_in`,
[New designs in other units](#new-designs-in-other-units)). That is the
Hybrid preset's start; the Assembly and Component presets start
otherwise ([Presets of new and closed designs](#presets-of-new-and-closed-designs)). `Document::new`
(and so the importers and `mitcad-cli`) has the
general defaults everywhere. Components get the general defaults when
made (`create_component` takes `policy`, a preset name or settings; the
application's New Component, the command and the browser's, gives none);
copies (Paste New, Make Unique, an unlinked insert) keep their source's
policy and an inserted design brings its root's; a new component that Move Features
into a Component makes keeps the link settings of the owner the features
came from, with containment allowed.

**A new component beside a part**. A new component that would
go under an owner whose policy has `components` false, from
`create_component` (New Component, also the browser's on a part) or from a
feature's new-component operation (`add_feature`, and `edit_feature` when
the edit makes the component), is placed instead in the nearest owner
above it that takes components: along the owner's first occurrence path
from the root, its parent, then that one's parent, up to the root. The
new occurrence's transform composes the owner's placement in that owner
(at the marker) with the one asked for, so nothing moves; a feature
itself stays in its own component, with the same geometry, and only its
component's parent changes. The reply names where it went: `placed_in`
(that owner), `instead_of` (the refusing owner) and `placement_warning`,
the text the application shows as a hint (`Bracket does not take
components (its policy): New Component made in Assembly instead`, or
`…: Extrude3's new component made in …`). It is one undo step, and the
active component follows the usual rule (the new component when
`create_component` activates it). When no owner above takes components,
the command is refused, with that reason. Commands run without
policy checks (importers) place it where asked. Under the general
defaults every owner takes components, so this happens only below an
owner set to `part` or with `components` turned off.

### Design policy > Presets of new and closed designs

A new design's preset (`DesignPreset`, `core/model/src/policy.rs`; the
ids `hybrid`, `assembly`, `part` and `drawing`, the last one
[Drawing Only](#drawing-only-designs)) sets its first layout and policies
(`DocState::new_design_with_preset`, `core/model/src/document/policy.rs`;
the same for `Document::new_design_from_preset`, the bridge's
`new_design_document_from_preset` and a project's `new_design` with
`preset`):

- **Component**: the root alone, active, with the
  Component policy (`Policy::PART`), no component definition and no
  occurrence. The first sketches, features and bodies are the root's own,
  and the root takes no components: `create_component` and other new
  components there are refused with the policy's reason. Its file stores
  the root's policy only (`root_policy`). Like any new design it is
  empty for an import (`has_content` false: a STEP file comes in
  unwrapped). A design of the other Component layout of older designs (a
  Hybrid root and `Component1` with the Component policy, active) opens
  as saved: its active owner, contents and policies do not change.

### Design policy > A project's policy and presets

**Own presets.** An own preset is a set of the nine settings saved under a
name: at most 80 characters, no control characters, never a built-in
preset's id or label (`hybrid`, `assembly`, `part`, `defaults`, `Hybrid`,
`Assembly`, `Component`, `Custom`, in any case). The application keeps
them (the user's own) and hands them to the model for the whole process
(the bridge's `set_own_design_presets`, a JSON list of `{name, policy}`;
`project_policy::set_own_presets`). Wherever a preset is named, an own
preset's name (in any case) is taken too: `set_policy`'s and the `policy`
query's `preset`, `create_component`'s `policy`, the projects'
`new_design`'s `preset` and the bridge's `new_design_document_with`. The
project's stored presets are looked up first, then the user's. The
`policy` query's and `set_policy`'s `policy` gain `own_preset`: the name
of the own preset whose settings it has exactly, or null; the `policy`
query's `presets` lists the own presets after the built-in ones, each with
`own: true` and its `policy`. A new design of an own preset is the root
alone, active, with its settings (as Assembly and Component start); an own
preset with exactly a built-in preset's settings starts as that one.

**`create_component`'s `policy`** takes, besides the built-in presets and
the user's own, the presets the project's design policy stores by value,
by name in any case, as `set_policy` and `new_design` do; the
new component's policy is not held by the project's policy.

Tests: `project_policy_4973_tests` (`model-tests/assembly`: soft,
enforced, a design that does not match, own presets of the project and of
the user), `project_policy_5176_tests` (`model-tests/assembly`: an undo
and a redo refused where they would loosen an enforced root and taken
otherwise, a design that did not match going back to how it was, soft and
no policy, `create_component` with a preset the project stores),
`design_policy_4973` (`core/vcs`: `new_design` with and without a
preset, the version, the report, a reopened design, a clone).

## Gear Drive

| Command | Fields | Result |
|---|---|---|
| `add_gear_drive` | `drive` (above), `name` (the drive's component; after its type without it, `Planetary Drive`, `Gear Train`, `Rack and Pinion`, `Bevel Pair`, `Worm Drive`, `Crown Drive`), `transform` (its placement in the active component, as `create_component`'s) | `component`, `occurrence`, `name`, `feature` (the first gear), `members` (`name`, `component`, `occurrence`, `feature`), `joints` and `links` (`name`, `uid`), `input` (the joint to drive: the sun's with the ring fixed or the carrier fixed, the ring's with the sun fixed, the first shaft's, the pinion's, the first bevel gear's, the worm's, a crown drive's pinion's), `contact_set`, `made`, `values` (as `gear_drive_values`), `housing` with a housing ([Housing](#housing)); one undo step `Add Gear Drive` |
| `edit_gear_drive` | `component` (the drive's component or one of its members, uid or name), `drive` | as `add_gear_drive`; one undo step `Edit Gear Drive` ([Edit in place](#edit-in-place)) |

## Components and occurrences

- **New components.** `create_component` makes an empty one placed in the
  active component. `new_components` of [extrude and
  revolve](solid-features.md#new-bodies-and-new-components) makes one for
  each selected area. The operation `new_component` of extrude, revolve,
  the primitives and base features, and combine's `new_component`, make a
  component placed in the feature's component (identity; beside it when
  its design policy takes no components, [Design policy](core.md#design-policy)), named
  `Component<n>`, holding the bodies the feature creates (a combine: its
  target); editing the operation away removes it (refused while something
  was added to it), and deleting the feature deletes it unless something
  else is in it. `components_from_bodies` adds, per body, a
  `component_from_bodies` feature in the body's component: the body moves
  into a new component named after it, where it is, keeping its id and
  name; later features on it belong to that component. The features
  that made a body can move into a component with it instead
  ([Moving features into components](#moving-features-into-components)).

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- A `transform` is 3 or 4 rows of 4 numbers (a 4x4 matrix ends with `[0,
  0, 0, 1]`), or `{"translation": [x, y, z], "rotation": {"axis": [x, y,
  z], "angle": a}}` (both optional; the rotation about the origin comes
  first). The same in `create_component`, `set_occurrence_transform`,
  `copy_occurrence`, `paste_new`, `insert_component`, `insert_board` and
  `pose_occurrence`'s `by`.

### Joints > Joints in library designs

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A design linked with its
components](linked-designs.md#a-design-linked-with-its-components),
for library parts:

- **Script-built designs.** A library's generator makes such a design
  with commands alone, in a script (`run_script`, `mitcad-cli run`):
  `create_component` for each part (with its `transform`), the part's
  features while it is active, `activate_component` of `C0`,
  `ground_occurrence`, and `add_joint` with its `kind`, origins on the
  parts (`{"occurrence": "Lid:1", "geometry": {"point": [0, 0, 0]}}`) and
  `limits`; an `expect` of the `joints` query checks that it holds.

### Assembly poses and positions > Assembly Pose

| Command | Fields | Result |
|---|---|---|
| `set_assembly_pose` | `occurrence` (a path from the root, `O1/O3` or `Hinge:1/Arm:1`, or a uid or name), `on` (both required) | `occurrence` (its path of names), `assembly_pose` (`on`, `posed`, `joined`); the occurrence's Assembly Pose turned on or off: off, a posed occurrence shows where it is built (its pose kept for the next on), and a joined one where it was before the first joint, constraint set or rigid group placed it (`Recomputed::as_built`); on, its pose or where the joints place it |
| `pose_occurrence` | `occurrence` (as above), `by` (a transform in the design's coordinates, rows or `{translation, rotation}` as `create_component`'s, an angle with its unit too; a rotation and a translation only) (both required) | `occurrence`, `assembly_pose`; an unjoined occurrence moved by `by` from where it is shown: its pose, its Assembly Pose on |
| `reset_assembly_pose` | `occurrence` | `occurrence`, `assembly_pose`, `reset` (false when it had no pose); the pose taken away, the occurrence shown where it is built, its Assembly Pose still on |
| `pose_by_move` | `def` (a `move_occurrence` definition: `occurrences` and `transform`; required), `component` (the component the Move would be in, uid or name; the active one when left out) | `posed` (uids), `names`; Pose Component: the occurrences the definition moves, each posed where its preview puts them (as `pose_occurrence` poses it), without adding the Move; an occurrence the definition does not move is not posed. Its preview (`preview` with this command) is the Move's `add_feature` preview |

## Movement levels of components

**The policy's setting.** `movement` is a string beside the nine
booleans (`set_policy`, `create_component`'s `policy`, own presets, a
project's design policy): `{"movement": "joints"}`; `full` is read as
`free`, anything else is refused ("`movement` must be free, joints or
play"). A policy's JSON leaves it out while `free`; the `policy` query
always reports it (`"policy": {"movement": "free", …}`). The built-in
presets do not set it: `preset_name` ignores it (a Hybrid root with
`joints` is still `hybrid`), and `set_policy` with a built-in `preset`
keeps the component's movement; an own preset brings its own. A
project's design policy holds it as the other settings: `within` and
`beyond` order it (`free` allows more than `joints`, `joints` more than
`play`), and an enforced project policy refuses a looser movement for
the root in words ("components in the root moved freely").

## Ground first component

Preferences › Design › Ground first component (off by default) grounds the first component of a design, so that it is not
dragged away from the design origin by mistake. Two places use it:

- **Commands**: with `Document::set_ground_first_component(true)`, an
  edit that places a new occurrence in the root while the root held no
  occurrence before it grounds that occurrence (the first, by uid, when
  it places several) in the edit's own undo step: `create_component`
  (New Component, also the Browser's), a feature's New Component
  operation, `insert_component` (a file or a library component), and any
  other edit that places one there. One undo step takes back both. An occurrence
  the edit only moved into the root, one placed beside another occurrence
  of the root or inside another component, and every later one stay as
  they are. `ground_occurrence` frees it as any other.

## The first inserted occurrence grounded

- **Answer.** `first` (true) for a free placement into a component that
  had no occurrences, with or without `ground_first`; `grounded`
  (`occurrence`, `name`, the Browser's name such as `Base:1`) when
  `ground_first` asked for it and it is grounded: by that, or by the flag of
  [Ground first component](#ground-first-component), which grounds the
  root's first occurrence in the insert's own edit. An insert without
  `ground_first` and a mount's placement have no `grounded`, whatever the
  flag. `create_component` answers `first` too when the new component's
  occurrence is the only one where it went: Component from Web, which
  places a download with Move/Copy first, grounds it with
  `ground_occurrence` once it is placed and joins that to the insert's step
  when nothing came between. One the flag grounded is freed in that step
  before Move/Copy starts, so that its placement joins the step too.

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

### Visibility and display > New content under hidden parents

A component that only hidden occurrences place cannot be seen, whatever
its own light bulb and its occurrence's say. A command that adds content
to such a component, `add_feature` (a new body), `create_component`,
`insert_component` (Insert Component, Insert from Library), `import_file`
and `paste_new`, shows those occurrences again as part of its own undo
step, so that what it added can be seen.
