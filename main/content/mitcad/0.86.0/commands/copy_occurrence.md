{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "copy_occurrence",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/copy_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/copy_occurrence.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/copy_occurrence.json)

## Native command JSON Schema

Another occurrence of the same component (a linked copy). Result: occurrence, name. Its reference: model\_reference \{"command": "copy\_occurrence"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "copy_occurrence" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` transform ` | ` array ` of (` array ` of (` number `)) \| ` object ` | No | Where the copy is placed; default where the original is: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or \{"translation": \[x, y, z\] (mm, default 0), "rotation": \{"axis": \[x, y, z\], "angle": radians, right-handed\}\} (the rotation about an axis through the origin, applied first) |  |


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
      "description": "Where the copy is placed; default where the original is: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or {\"translation\": [x, y, z] (mm, default 0), \"rotation\": {\"axis\": [x, y, z], \"angle\": radians, right-handed}} (the rotation about an axis through the origin, applied first)",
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
    "occurrence"
  ],
  "title": "copy_occurrence",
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
| `copy_occurrence` | `occurrence`, `transform` (optional) | `occurrence`, `name` |

## Components and occurrences

- **Copies.** `copy_occurrence` places the same component again (one
  definition). `paste_new` makes a new component, a copy of the
  definition with its history: its features (new ids, their source's
  names, see [Copied features keep their names](#copied-features-keep-their-names-mitcad3831);
  references among them follow), their own parameters (copied with their
  expressions; other parameters are shared), the components placed in it
  and, for a component a new-component operation made, that feature. A
  component made from bodies, or linked, is copied as its bodies (a base
  feature), retaining body material, visibility and appearance assignments;
  face overrides follow the snapshot's new face names. Both go into the
  active component, which must not be in the copied one.

### Joints > Flexible subassemblies

- **Copies keep them** (mitcad#1805). A copy and paste of a flexible
  occurrence (`copy_occurrence`) is flexible with the same values. A copy
  of its component with new feature uids (Paste New, an unlinked insert,
  Save Component as Design) keeps the flexible occurrences placed in it
  and the one pasted flexible, their values renamed to the copied
  joints; the values of joints the copy leaves out (after the timeline
  marker) are left out.

## One part of a library design inserted alone

- **Paste New of a part.** A linked component is copied as its bodies (a
  base feature) without its library record, so a copy of a part's
  occurrence joins no options group: Edit Options on the parts inserted
  together leaves it as it is, and it has no options of its own
  (`set_component_parameters` on it is refused). Copy and Paste
  (`copy_occurrence`) places the same component again, which stays in its
  group as every occurrence of it does.

## Constraint rows a later Move moves off

A move along a direction the row leaves free, a move of an occurrence
both sides are in (the sub-assembly that holds both), a move that puts
the side back, and a copy of an occurrence (`copy_occurrence`, which is
not on the row) leave the set healthy. Undo, suppressing the feature,
moving it before the set (the set then places the occurrences after it)
and reopening the design follow, as each recompute checks again. A drag
(`drag_occurrence`) is not such a feature and is unchanged: it keeps the
joints and constraint sets or is refused. Joints have their own warning
for an occurrence a later Move or captured position places again
(`… is placed again by a move later in the timeline …`); rows brought
into a flexible occurrence's solve are not checked here.

## Copied features keep their names

- Unchanged: `copy_occurrence` (Paste) places the same definition and
  copies nothing; components are named as before (`Part (1)`), bodies as
  before (an Envelope's body after its feature, `Envelope1 (2)` when a
  body already has that name); the mount frames of an inserted part are
  named `mount:<name>` apart from the frames already there, as before;
  Save Component as Design keeps the source's names, as before; a copy
  of bodies only (a component made from bodies, a linked one) is a base
  feature with a generated name, as before.
