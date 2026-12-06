{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "set_occurrence_transform",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/set_occurrence_transform.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/set_occurrence_transform.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/set_occurrence_transform.json)

## Native command JSON Schema

Places an occurrence. Result: feature (the position captured on the timeline, or null). Its reference: model\_reference \{"command": "set\_occurrence\_transform"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_occurrence_transform" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` transform ` | ` array ` of (` array ` of (` number `)) \| ` object ` | Yes | Its placement: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or \{"translation": \[x, y, z\] (mm, default 0), "rotation": \{"axis": \[x, y, z\], "angle": radians, right-handed\}\} (the rotation about an axis through the origin, applied first) |  |
| ` capture ` | ` boolean ` | No | Capture the position as a feature on the timeline | default: ` false ` |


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
      "description": "Its placement: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or {\"translation\": [x, y, z] (mm, default 0), \"rotation\": {\"axis\": [x, y, z], \"angle\": radians, right-handed}} (the rotation about an axis through the origin, applied first)",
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
    "cmd",
    "occurrence",
    "transform"
  ],
  "title": "set_occurrence_transform",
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
| `set_occurrence_transform` | `occurrence`, `transform`, `capture` (default false) | `feature`: the capture, or null |

## Components and occurrences

- **Placements.** An occurrence's transform is rigid (rows of a rotation
  and a translation, `[[r00, r01, r02, tx], …]`, in its parent's
  coordinates). Timeline features place occurrences of their own
  component: `move_occurrence` moves them, `capture_position` puts them
  at captured placements. `set_occurrence_transform` sets an occurrence's
  own placement while no feature before the marker places it, or with
  `"capture": true` adds a `capture_position` feature. A grounded
  occurrence does not move: the command is refused and a feature that
  would move it fails (`Plate:2 is grounded`), except a `move_occurrence`
  that lists it itself (mitcad#1196: the app's Move/Copy of a grounded
  BUILD part): it moves there and stays grounded at the new place, fixed
  for the joints after it. The occurrences jointed to it before the move
  stay where those joints put them, as with any `move_occurrence`; a
  grounded member a rigid group would take along still fails the move.

### Joints > Placements kept rigid

(mitcad#1664.) An occurrence's own placement is always a rotation and a
translation, also after many drags:

- Every other command that stores occurrence placements does the same
  for the placements it changes, keeping one off by at most 1e-9 as it
  is (`Arm:1 would be placed by a transform that is not a rotation and a
  translation` refuses it). Commands that
  take a transform (`set_occurrence_transform` and the rest) still refuse
  one that is not a rotation and a translation within 1e-6.

### Import and export > Design files of other formats as components

An `.ipt` part, an `.iam` assembly, an `.f3d`/`.f3z` design or a FreeCAD
document is imported with its history by the application's import
process into a design of its own (`import_ipt`, `import_f3d`,
`import_fcstd`, ...). Brought into the open design instead of opening as
a new one (the app's **Where to Import**, `app/COMMANDS.md`), that design
becomes a component through the commands that already exist, no command
of its own:

- Several files at once: each after the first moved along X with
  `set_occurrence_transform` so that its placed bodies' boxes (the
  `instances` query's `bbox`) start 10 mm past the ones before.

## A whole design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or
`config` too, see Options below) keeps the design's structure, read only, so that its occurrence can be made
Flexible ([Flexible subassemblies](#flexible-subassemblies-mitcad1793))
and moves as a flexible copy does:

- **Read only.** Every one of these components is refused as the linked
  component is ("Key is part of Slider, which is linked from
  slider.mitcad; it changes only with that file"): activating it, adding
  or editing its features, `drive_joint` of their joints,
  `set_occurrence_transform`, `set_occurrence_grounded`, deleting an
  occurrence in it, and making an occurrence in it flexible. A drag moves
  a part of it only inside a flexible occurrence of the linked component,
  for that occurrence alone; otherwise it is refused. Shown and
  see-through stay this design's own.

## Rigid Groups hold where they were made

A rigid group joins its members into one unit for the joints after it
(see [What recompute does](#what-recompute-does)). Made after the joints
that place its members, as a group made in a grown assembly usually is
(GitHub mitcad/Mitcad#929), it held nothing: a drive, a drag or an
animation of such a joint re-solved it at its own point of the timeline,
where the group was not yet in effect, so the joint moved its member and
left the others behind. Now the group records where its members are and
holds them there wherever it is in the timeline:

- **Moved together.** `set_occurrence_transform` of a member moves the
  other members of the groups before the marker that hold it (and of
  the groups that share members with those) by the same motion; a
  grounded one refuses the move (`Arm:1 is in a rigid group with
  Base:1, which is grounded`). Patterned members stay where their
  pattern puts them.

Code: `core/model/src/features/joint.rs` (`RigidGroupDef::relative`,
`of_members`), `core/model/src/joints.rs` (`apply`, `hold_group`,
`check_still`), `core/model/src/document/joints.rs`
(`with_group_placements`), `core/model/src/document.rs` and
`document/insert.rs`, `document/feature_edits.rs` (where it is called),
`core/model/src/document/components.rs` (`held_group_mates`,
`set_occurrence_transform`), `core/model/src/reorient.rs`,
`core/model/src/document/reparent.rs`. Tests:
`core/model-tests/joints/src/rigid_group_2946_tests.rs` (a group made
after the joint that places one member: a drive moves both, as a group
made before the joint does; the record kept on an edit and written to
the file; a grounded member fails in words; a member's own placement
moves the other; a group without the record as before) and
`core/model-tests/links/src/rigid_group_links_2946_tests.rs` (a parent
with one and with seven linked subassemblies, each with its own joint:
a new group made last holds its members for an earlier joint, and a
group made before the joints keeps working).
