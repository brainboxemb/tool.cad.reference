{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "create_component",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/create_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/create_component.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/create_component.json)

## Native command JSON Schema

Makes a new empty component with one occurrence in the active component. Result: component, occurrence, name; placed\_in, instead\_of and placement\_warning when it went beside an active component that takes no components. Its reference: model\_reference \{"command": "create\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "create_component" ` | Yes |  |  |
| ` activate ` | ` boolean ` | No | Activate the new component | default: ` true ` |
| ` name ` | ` string ` | No | Its name; default the next Component\<n\> |  |
| ` policy ` | ` string \| object ` | No | Its design policy: a preset (hybrid, part or assembly) or an object of settings (true or false) over the general defaults: sketches, features, components, attach\_to\_others, attachments\_from\_others, first\_sketch\_attaches, first\_sketch\_attachments\_from\_others, reference\_others, references\_from\_others; the general defaults when left out |  |
| ` transform ` | ` array ` of (` array ` of (` number `)) \| ` object ` | No | Where its occurrence is placed; default where it is: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or \{"translation": \[x, y, z\] (mm, default 0), "rotation": \{"axis": \[x, y, z\], "angle": radians, right-handed\}\} (the rotation about an axis through the origin, applied first) |  |


### Structure: ` transform `

- ` oneOf 1 ` — ` array ` of (` array ` of (` number `)): minItems: ` 3 `; maxItems: ` 4 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` number `
- ` oneOf 2 ` — ` object `
    - ` rotation ` — ` object `
        - ` angle ` — ` number ` (required in this object)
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
      "description": "Its design policy: a preset (hybrid, part or assembly) or an object of settings (true or false) over the general defaults: sketches, features, components, attach_to_others, attachments_from_others, first_sketch_attaches, first_sketch_attachments_from_others, reference_others, references_from_others; the general defaults when left out",
      "type": [
        "string",
        "object"
      ]
    },
    "transform": {
      "description": "Where its occurrence is placed; default where it is: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or {\"translation\": [x, y, z] (mm, default 0), \"rotation\": {\"axis\": [x, y, z], \"angle\": radians, right-handed}} (the rotation about an axis through the origin, applied first)",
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
                  "type": "number"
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
| `create_component` | `name` (optional), `transform` (optional), `activate` (default true), `policy` (optional: a preset name or settings, [Design policy](commands-2.md#design-policy)) | `component`, `occurrence`, `name`; `placed_in`, `instead_of`, `placement_warning` when it went beside an active component that takes no components ([Design policy](commands-2.md#design-policy)) |

## Components and occurrences

- **New components.** `create_component` makes an empty one placed in the
  active component. The operation `new_component` of extrude, revolve,
  the primitives and base features, and combine's `new_component`, make a
  component placed in the feature's component (identity; beside it when
  its design policy takes no components, [Design policy](commands-2.md#design-policy)), named
  `Component<n>`, holding the bodies the feature creates (a combine: its
  target); editing the operation away removes it (refused while something
  was added to it), and deleting the feature deletes it unless something
  else is in it. `components_from_bodies` adds, per body, a
  `component_from_bodies` feature in the body's component: the body moves
  into a new component named after it, where it is, keeping its id and
  name; later features on it belong to that component. The features
  that made a body can move into a component with it instead
  ([Moving features into components](commands-2.md#moving-features-into-components)).

## Gear Drive

| Command | Fields | Result |
|---|---|---|
| `add_gear_drive` | `drive` (above), `name` (the drive's component; after its type without it, `Planetary Drive`, `Gear Train`, `Rack and Pinion`, `Bevel Pair`, `Worm Drive`, `Crown Drive`), `transform` (its placement in the active component, as `create_component`'s) | `component`, `occurrence`, `name`, `feature` (the first gear), `members` (`name`, `component`, `occurrence`, `feature`), `joints` and `links` (`name`, `uid`), `input` (the joint to drive: the sun's with the ring fixed or the carrier fixed, the ring's with the sun fixed, the first shaft's, the pinion's, the first bevel gear's, the worm's, a crown drive's pinion's), `contact_set`, `made`, `values` (as `gear_drive_values`); one undo step `Add Gear Drive` |
| `edit_gear_drive` | `component` (the drive's component or one of its members, uid or name), `drive` | as `add_gear_drive`; one undo step `Edit Gear Drive` |

## Joints inside a library design

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A whole design linked with
its components](#a-whole-design-linked-with-its-components-mitcad2209),
extended to library parts:

- **Script-built designs.** A library's generator makes such a design
  with commands alone, in a script (`run_script`, `mitcad-cli run`):
  `create_component` for each part (with its `transform`), the part's
  features while it is active, `activate_component` of `C0`,
  `ground_occurrence`, and `add_joint` with its `kind`, origins on the
  parts (`{"occurrence": "Lid:1", "geometry": {"point": [0, 0, 0]}}`) and
  `limits`; an `expect` of the `joints` query checks that it holds.

## Design presets of new and closed designs

A new design's preset (`DesignPreset`, `core/model/src/policy.rs`; the
ids `hybrid`, `assembly`, `part`) sets its first layout and policies
(`DocState::new_design_with_preset`, `core/model/src/document/policy.rs`;
the same for `Document::new_design_from_preset`, the bridge's
`new_design_document_from_preset` and a project's `new_design` with
`preset`):

- **Component** (since mitcad#3547): the root alone, active, with the
  Component policy (`Policy::PART`), no component definition and no
  occurrence. The first sketches, features and bodies are the root's own,
  and the root takes no components: `create_component` and other new
  components there are refused with the policy's reason. Its file stores
  the root's policy only (`root_policy`). Like any new design it is
  empty for an import (`has_content` false: a STEP file comes in
  unwrapped). Designs saved with the earlier Component start (a Hybrid
  root and `Component1` with the Component policy, active) open as saved:
  their active owner, contents and policies do not change.

## Assembly Pose

- `pose_occurrence` `{occurrence, by}`: an unjoined occurrence moved by
  `by` (a transform in the design's coordinates, rows or `{translation,
  rotation}` as `create_component`'s) from where it is shown: its pose,
  its Assembly Pose on. The pose is where a recompute starts it, in place
  of its own placement: a Move of it in the timeline moves it on from
  there. Refused for a joined occurrence (`a component that joints or
  constraints hold is not posed: drag it to move it along them`), a
  grounded one, one a pattern places and one of a linked design.

## Design policy

**New designs** (`Document::new_design`, the bridge's
`new_design_document`, File > New, MCP's `document_create` and the live
`document_new`, a project's `new_design`) start with the root and an empty component `Component1`,
active, both with the general defaults (mitcad#421): the first sketch or
feature goes into Component1, Component1 takes components, and a
component's sketches may lie on Component1's faces. Component1 is named
as any new component is (`Component1`, `Component2`, …; mitcad#711):
designs made before keep their `Part1`, as the name is stored in the
file. Neither policy is stored, as they are the defaults. They are in
millimetres unless made in another unit (`Document::new_design_in`,
[New designs in other units](#new-designs-in-other-units)). That is the
Hybrid preset's start; the Assembly and Component presets start
otherwise ([Design presets of new and closed designs](commands.md#design-presets-of-new-and-closed-designs-mitcad3547)). `Document::new`
(and so the importers and `mitcad-cli`) has the
general defaults everywhere. Components get the general defaults when
made (`create_component` takes `policy`, a preset name or settings; the
application's New Component, the command and the browser's, gives none);
copies (Paste New, Make Unique, an unlinked insert) keep their source's
policy and an inserted design brings its root's; a new component that Move Features
into a Component makes keeps the link settings of the owner the features
came from, with containment allowed.

**A new component beside a part** (mitcad#292). A new component that would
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
the command is refused as before, with that reason. Commands run without
policy checks (importers) place it where asked. Under the general
defaults every owner takes components, so this happens only below an
owner set to `part` or with `components` turned off (mitcad#421).

## New content under hidden parents is shown

A component that only hidden occurrences place cannot be seen, whatever
its own light bulb and its occurrence's say. A command that adds content
to such a component, `add_feature` (a new body), `create_component`,
`insert_component` (Insert Component, Insert from Library),
`import_file` and `paste_new`, shows those occurrences again as part of
its own undo step, so that what it added can be seen (GitHub
mitcad/Mitcad#430: a part inserted from the web into a component under
a hidden parent stayed invisible with no word why).
