{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "copy_occurrence",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/copy_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/copy_occurrence.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/copy_occurrence.json)

## Native command JSON Schema

Another occurrence of the same component (a linked copy). Result: occurrence, name. Its reference: model\_reference \{"command": "copy\_occurrence"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "copy_occurrence" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` transform ` | ` array ` of (` array ` of (` number `)) \| ` object ` | No | Where the copy is placed; default where the original is: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or \{"translation": \[x, y, z\] (mm, default 0), "rotation": \{"axis": \[x, y, z\], "angle": a number in radians or a text with an angle unit ("90 deg"), right-handed\}\} (the rotation about an axis through the origin, applied first) |  |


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
    "cmd": "copy_occurrence",
    "occurrence": "O1",
    "transform": {
      "translation": [
        40,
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
  "description": "Another occurrence of the same component (a linked copy). Result: occurrence, name. Its reference: model_reference {\"command\": \"copy_occurrence\"}.",
  "examples": [
    {
      "cmd": "copy_occurrence",
      "occurrence": "O1",
      "transform": {
        "translation": [
          40,
          0,
          0
        ]
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "copy_occurrence"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    },
    "transform": {
      "description": "Where the copy is placed; default where the original is: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or {\"translation\": [x, y, z] (mm, default 0), \"rotation\": {\"axis\": [x, y, z], \"angle\": a number in radians or a text with an angle unit (\"90 deg\"), right-handed}} (the rotation about an axis through the origin, applied first)",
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
    "occurrence"
  ],
  "title": "copy_occurrence",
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
| `copy_occurrence` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `occurrence`, `name` |

## Copied features keep their names

- Other names: `copy_occurrence` (Paste) places the same definition and
  copies nothing; components are named with a number (`Part (1)`), an
  Envelope's body after its feature (`Envelope1 (2)` when a body already
  has that name); the mount frames of an inserted part
  are named `mount:<name>` apart from the frames already there; Save
  Component as Design keeps the source's names; a copy of bodies only (a
  component made from bodies, a linked one) is a base feature with a
  generated name.

## Components and occurrences

- **Copies.** `copy_occurrence` places the same component again (one
  definition). `paste_new` makes a new component, a copy of the
  definition with its history: its features (new ids, their source's
  names, see [Copied features keep their names](core.md#copied-features-keep-their-names);
  references among them follow), their own parameters (copied with their
  expressions; other parameters are shared), the components placed in it
  and, for a component a new-component operation made, that feature. A
  component made from bodies, or linked, is copied as its bodies (a base
  feature), retaining body material, visibility and appearance assignments;
  face overrides follow the snapshot's new face names. The stored
  [properties](parameters.md#properties) of the component, of its bodies
  and of the occurrences placed in it are kept too, each body's on the body
  that stands for it. Both go into the
  active component, which must not be in the copied one.

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- A `transform` is 3 or 4 rows of 4 numbers (a 4x4 matrix ends with `[0,
  0, 0, 1]`), or `{"translation": [x, y, z], "rotation": {"axis": [x, y,
  z], "angle": a}}` (both optional; the rotation about the origin comes
  first). The same in `create_component`, `set_occurrence_transform`,
  `copy_occurrence`, `paste_new`, `insert_component`, `insert_board` and
  `pose_occurrence`'s `by`.

- **Copies.** `copy_occurrence` and `paste_new` go into the active
  component (`Paste Plate:2`, `Paste New Plate (1)`). A copy of a flexible
  occurrence is flexible, with its own joint values. What the copied
  features refer to in other components follows as [Links between
  components](#component-links-in-copies-and-moves) says.

### Assembly constraints > Constraint rows moved off later

A constraint set places the occurrences where it is in the timeline. A
feature after it that places them again, a `move_occurrence` or a
`capture_position` (with the occurrences rigid groups take along), is not
followed by it: the feature keeps its effect and nothing is moved back.
The recompute checks, after each such feature, the rows in effect that it
moves a side of (an occurrence on a row's path past the part its two
paths share, at any depth: a Move inside a sub-assembly moves the
occurrence there, for every placement of that sub-assembly). A row that
held where its set is and does not hold where the feature leaves the
occurrences is recorded with that feature, the first after which it did
not hold; a later feature after which it holds again takes the record
away. At the marker, each recorded row that does not hold:

- **What leaves the set healthy.** A move along a direction the row
  leaves free, a move of an occurrence both sides are in (the
  sub-assembly that holds both), a move that puts the side back, and a
  copy of an occurrence (`copy_occurrence`, which is not on the row).
  Undo, suppressing the feature, moving it before the set (the set then
  places the occurrences after it) and reopening the design follow, as
  each recompute checks again.

### Flexible subassemblies > Making an occurrence flexible

- **Copies keep them.** A copy and paste of a flexible occurrence
  (`copy_occurrence`) is flexible with the same values. A copy of its
  component with new feature uids (Paste New, an unlinked insert, Save
  Component as Design) keeps the flexible occurrences placed in it and
  the one pasted flexible, their values renamed to the copied joints; the
  values of joints the copy leaves out (after the timeline marker) are
  left out.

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

```json
{"cmd": "copy_occurrence", "occurrence": "O1"}
{"cmd": "copy_occurrence", "occurrence": "O1"}
{"query": "timeline"}
→ {"marker": 3, "marker_entries": 3, "entries": [
     {"occurrence": "O1", "kind": "new_component", "name": "Bolt:1", "component": "C1",
      "parent": "C0", "position": 3, "before_marker": true},
     {"occurrence": "O2", "kind": "paste", "name": "Bolt:2", …},
     {"occurrence": "O3", "kind": "paste", "name": "Bolt:3", …}], "features": […]}
{"cmd": "set_marker", "position": 3, "entries": 2}
{"cmd": "sketch.create"}
```

The new sketch is after Bolt:2's entry and before Bolt:3's.

### Component libraries > Library designs of several parts

- **Paste New of a part.** A linked component is copied as its bodies (a
  base feature) without its library record, so a copy of a part's
  occurrence joins no options group: Edit Options on the parts inserted
  together leaves it as it is, and it has no options of its own
  (`set_component_parameters` on it is refused). Copy and Paste
  (`copy_occurrence`) places the same component again, which stays in its
  group as every occurrence of it does.
