{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "paste_new",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/paste_new.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/paste_new.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/paste_new.json)

## Native command JSON Schema

An independent copy of an occurrence's component (Paste New) as a new component with one occurrence. Result: component, occurrence, name. Its reference: model\_reference \{"command": "paste\_new"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "paste_new" ` | Yes |  |  |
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
    "cmd": "paste_new",
    "occurrence": "Bracket:1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "An independent copy of an occurrence's component (Paste New) as a new component with one occurrence. Result: component, occurrence, name. Its reference: model_reference {\"command\": \"paste_new\"}.",
  "examples": [
    {
      "cmd": "paste_new",
      "occurrence": "Bracket:1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "paste_new"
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
  "title": "paste_new",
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
| `paste_new` | `occurrence`, `transform` (optional) | `component`, `occurrence`, `name` |

### Commands > Visibility and display

- The command that gives a sketch its first consumer or takes its last
  one away forgets the sketch's light bulb in its own undo step: the new
  extrusion's sketch hides, and shows again when that extrusion is
  deleted, even if it was hidden by hand meanwhile. A second consumer
  forgets a light bulb set by hand too, so the sketch hides again
  (mitcad#3605, see
  [A sketch shown again hides with its next consumer](#a-sketch-shown-again-hides-with-its-next-consumer-mitcad3605));
  an edit that keeps the consumers keeps it. Deleting a feature forgets its
  visibility; `paste_new` and copied designs start with the defaults.
  Code: `document/browser.rs`.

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

### Joints > Commands and queries

- `delete_occurrence` deletes the joints, as-built joints and rigid groups
  that name an occurrence that is gone, with what depends on them; they
  are in its `deleted`. Copies of components (`paste_new`, an inserted
  copy) take their joints along, naming the copies' occurrences.

## Sketch profiles of other components through copies, moves, saves and replacements

Follows *Sketch profiles of another component*. A profile reference's
`link` (the occurrence a region of another component's sketch was picked
at, and the one the feature's component is seen at) is kept, or rewritten
as the other occurrence links are, by every edit that moves occurrences,
features or components, in every feature that takes profiles (Extrude,
Revolve, Sweep, Patch, Emboss, Helix, Cell Grid, Sheet Face with its panel
slots, Sheet Cut, Perforate's outline, a Flex item's profile and a Loft's
profile sections). The body stays where the design shows the regions:

- **A copy of a component** (`paste_new`, a copy inserted from the
  design): a feature of the copy whose sketch is outside the copied
  component keeps that sketch and the occurrence it was picked at, and is
  seen from the copy's occurrence; a sketch copied with it (a component
  holding both copied) is replaced by its copy, seen at the copy's
  occurrence.

## Copied features keep their names

A component copied with its history gives each copied feature its
source's name as it is, a chosen name (`ex_cut_dovetail`) and a generated
one (`Extrude3`) alike: a feature's name carries no mark of having been
chosen, so the copier takes it verbatim instead of numbering the copy
afresh. This holds for every caller of the shared history copier:
`paste_new`, `make_unique`, `insert_component` and Insert from Library
with `"link": false` (a design copied with its history), and the imports'
component copies (`add_component_copy`, `fill_component_copy`). Convert
to Features (`convert_derived_part`) copies the same way.

## New content under hidden parents is shown

A component that only hidden occurrences place cannot be seen, whatever
its own light bulb and its occurrence's say. A command that adds content
to such a component, `add_feature` (a new body), `create_component`,
`insert_component` (Insert Component, Insert from Library),
`import_file` and `paste_new`, shows those occurrences again as part of
its own undo step, so that what it added can be seen (GitHub
mitcad/Mitcad#430: a part inserted from the web into a component under
a hidden parent stayed invisible with no word why).
