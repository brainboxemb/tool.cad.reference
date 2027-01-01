{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_occurrence_transform",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_occurrence_transform.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_occurrence_transform.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_occurrence_transform.json)

## Native command JSON Schema

Places an occurrence. Result: feature (the position captured on the timeline, or null). Its reference: model\_reference \{"command": "set\_occurrence\_transform"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_occurrence_transform" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` transform ` | ` array ` of (` array ` of (` number `)) \| ` object ` | Yes | Its placement: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or \{"translation": \[x, y, z\] (mm, default 0), "rotation": \{"axis": \[x, y, z\], "angle": a number in radians or a text with an angle unit ("90 deg"), right-handed\}\} (the rotation about an axis through the origin, applied first) |  |
| ` capture ` | ` boolean ` | No | Capture the position as a feature on the timeline | default: ` false ` |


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
    "cmd": "set_occurrence_transform",
    "occurrence": "O1",
    "transform": {
      "rotation": {
        "angle": 1.5,
        "axis": [
          0,
          0,
          1
        ]
      },
      "translation": [
        0,
        0,
        20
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
  "description": "Places an occurrence. Result: feature (the position captured on the timeline, or null). Its reference: model_reference {\"command\": \"set_occurrence_transform\"}.",
  "examples": [
    {
      "cmd": "set_occurrence_transform",
      "occurrence": "O1",
      "transform": {
        "rotation": {
          "angle": 1.5,
          "axis": [
            0,
            0,
            1
          ]
        },
        "translation": [
          0,
          0,
          20
        ]
      }
    }
  ],
  "properties": {
    "capture": {
      "default": false,
      "description": "Capture the position as a feature on the timeline",
      "type": "boolean"
    },
    "cmd": {
      "const": "set_occurrence_transform"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    },
    "transform": {
      "description": "Its placement: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or {\"translation\": [x, y, z] (mm, default 0), \"rotation\": {\"axis\": [x, y, z], \"angle\": a number in radians or a text with an angle unit (\"90 deg\"), right-handed}} (the rotation about an axis through the origin, applied first)",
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
    "cmd",
    "occurrence",
    "transform"
  ],
  "title": "set_occurrence_transform",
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
| `set_occurrence_transform` | `occurrence`, `transform`, `capture` (default false: its own placement; true: a `capture_position` feature at the marker) | `feature`: the capture, or null |

## Components and occurrences

- **Placements.** An occurrence's transform is rigid (rows of a rotation
  and a translation, `[[r00, r01, r02, tx], …]`, in its parent's
  coordinates). Timeline features place occurrences of their own
  component: `move_occurrence` moves them, `capture_position` puts them
  at captured placements ([Component features](#component-features-component_from_bodies-capture_position)).
  `set_occurrence_transform` sets an occurrence's own placement while no
  feature before the marker places it, or with `"capture": true` adds a
  `capture_position` feature. A grounded occurrence does not move: the
  command is refused and a feature that would move it fails (`Plate:2 is
  grounded`), except a `move_occurrence` that lists it itself (the
  application's Move/Copy of a grounded BUILD part): it moves there and
  stays grounded at the new place, fixed for the joints after it. The
  occurrences jointed to it before the move stay where those joints put
  them, as with any `move_occurrence`; a grounded member a rigid group
  would take along still fails the move.

### Components and occurrences > Component features: component_from_bodies, capture_position

- `capture_position`: `positions`, each `occurrence` (an occurrence of the
  feature's component) and `transform` (3 or 4 rows of 4 numbers, in the
  occurrence's parent's coordinates). It puts each occurrence at its
  captured placement and is named `Position<n>`; `set_occurrence_transform`
  with `"capture": true` adds one at the marker.

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- A `transform` is 3 or 4 rows of 4 numbers (a 4x4 matrix ends with `[0,
  0, 0, 1]`), or `{"translation": [x, y, z], "rotation": {"axis": [x, y,
  z], "angle": a}}` (both optional; the rotation about the origin comes
  first). The same in `create_component`, `set_occurrence_transform`,
  `copy_occurrence`, `paste_new`, `insert_component`, `insert_board` and
  `pose_occurrence`'s `by`.

- **Placing by `set_occurrence_transform`.** Without `capture` it sets the
  occurrence's own placement, one undo step (`Move Plate:1`); the
  occurrences a rigid group holds with it move along by the same motion.
  Refused: a grounded occurrence (`Plate:2 is grounded`), one a timeline
  feature before the marker places (`Plate:2 is placed by Move1 in the
  timeline; capture the position instead, or edit that feature`), one
  held in a rigid group with a grounded one (`Plate:2 is in a rigid group
  with Base:1, which is grounded`) and a part of a linked design. With
  `capture` a grounded occurrence and a part of a linked design are
  refused too.

## Rigid groups

A rigid group joins its members into one unit for the joints after it:
a **unit** is a top-level occurrence of the joint's component with those
its rigid groups join to it, and it moves as one rigid body; a unit with
a grounded member is fixed ([What recompute does](#what-recompute-does)).
The group records where its members are and holds them there wherever it
is in the timeline, also when joints before it place its members.
Members are occurrences placed in its component, parts of Flexible
placements in it, or both (a group across levels). Code:
`core/model/src/features/joint.rs` (`RigidGroupDef`: `occurrences`,
`relative`, `within`, `placed`, `own`, `levels`, `across_levels`,
`joined_in_component`, `of_members`), `core/model/src/joints.rs`
(`apply`, `hold_group`, `hold_group_flexed`, `hold_levels`,
`check_still`, `rigid_group_members`, `with_groups`, `carry_levels`,
`flex_unit`, `group_within`, `joined_in`), `core/model/src/document/joints.rs`
(`with_group_placements`), `core/model/src/document.rs`,
`document/insert.rs` and `document/feature_edits.rs` (where the record is
made), `core/model/src/document/components.rs` (`held_group_mates`,
`set_occurrence_transform`), `core/model/src/reorient.rs`,
`core/model/src/document/reparent.rs`, `build/follow.rs`,
`document/joint_holder_reach.rs`.

### Rigid groups > How rigid groups hold

- **Moved together.** `set_occurrence_transform` of a member moves the
  other members of the groups before the marker that hold it (and of the
  groups that share members with those) by the same motion; a grounded
  one refuses the move (`Arm:1 is in a rigid group with Base:1, which is
  grounded`). Patterned members stay where their pattern puts them.

### Flexible subassemblies > Placements kept rigid

An occurrence's own placement is always a rotation and a translation,
also after many drags:

- Every other command that stores occurrence placements does the same
  for the placements it changes, keeping one off by at most 1e-9 as it
  is (`Arm:1 would be placed by a transform that is not a rotation and a
  translation` refuses it). Commands that take a transform
  (`set_occurrence_transform` and the rest) refuse one that is not a
  rotation and a translation within 1e-6.

## Movement levels of components

**What is refused** (a model check, not a policy violation, so
`new_violations` does not list it):

- with `joints` or `play`: a new Move/Copy (`MoveOccurrence`) or Capture
  Position of a component that was placed before the step, an edit of an
  existing one (its definition or the values of its parameters),
  `set_occurrence_transform` of such a component (one at a time in
  `set_occurrence_transforms`), and a `drag_occurrence` that would write
  the placement of a component that no joint, assembly constraint or
  rigid group holds;

Code: `core/model/src/policy.rs` (`Movement`, `movement_violations`),
`core/model/src/project_policy.rs` (`movement_beyond`, `within`),
`core/model/src/document/movement.rs`, the checks in `check_policy`,
`set_occurrence_transform`, `drive_joint` and `drag_occurrence_toward`;
`core/model-api/src/movement_levels.rs`. Tests:
`movement_levels_5279_tests` (`core/model-tests/joints`, the mock
kernel).

## Asking before moves off constraints

**Which changes.** Every change that is computed and kept goes through
the same check after the movement level and the design policies
([Movement levels of components](#movement-levels-of-components)), which
refuse first: a new or edited Move of occurrences, a parameter edit a
Move's value follows, Capture Position, `set_occurrence_transform`,
moves of nested occurrences (a row of the root on parts of a
subassembly) and the members a rigid group takes along. A row is asked
about when it holds before the change at the marker, does not hold after
it, a later placement moved it off (its `moved_off_by`), and its set's
definition is the same in both. Never asked: a move along a direction the
row leaves free or of both sides together (the row still holds), a row
that did not hold before (moved off already, failed) or one the change
puts back, a set the change adds or edits, a placement kept before that
the change only brings back (the marker rolled forward past it, the
feature no longer suppressed), a copy, a pose, a preview, `drive_joint`
(motion along a joint), undo, redo and reopening.

## A design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or `config`
too, [Options](#options-of-a-linked-tree)) keeps the design's structure,
read only, so that its occurrence can be made Flexible
([Flexible subassemblies](assemblies.md#flexible-subassemblies))
and moves as a flexible copy does:

- **Read only.** Every one of these components is refused as the linked
  component is ("Key is part of Slider, which is linked from
  slider.mitcad; it changes only with that file"): activating it, adding
  or editing its features, `drive_joint` of their joints,
  `set_occurrence_transform`, `set_occurrence_grounded`, deleting an
  occurrence in it, and making an occurrence in it flexible. A drag moves
  a part of it only inside a flexible occurrence of the linked component,
  for that occurrence alone; otherwise it is refused. Shown and
  see-through stay this design's own. A sub-assembly of it is edited in
  place through its design ([Edit in Place](#edit-in-place)).

### Import and export > Design files of other formats as components

An `.ipt` part, an `.iam` assembly, an `.f3d`/`.f3z` design or a FreeCAD
document is imported with its history by the application's import
process into a design of its own (`import_ipt`, `import_f3d`,
`import_fcstd`, ...). Brought into the open design instead of opening as
a new one (the app's **Where to Import**, `app/COMMANDS.md`), that design
becomes a component through existing commands, with no command of its
own:

- Several files at once: each after the first moved along X with
  `set_occurrence_transform` so that its placed bodies' boxes (the
  `instances` query's `bbox`) start 10 mm past those of the files placed
  earlier.
