{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "paste_new",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/paste_new.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/paste_new.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/paste_new.json)

## Native command JSON Schema

An independent copy of an occurrence's component (Paste New) as a new component with one occurrence. Result: component, occurrence, name. Its reference: model\_reference \{"command": "paste\_new"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "paste_new" ` | Yes |  |  |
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
  "title": "paste_new",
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
| `paste_new` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `component`, `occurrence`, `name` |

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

## Properties

The design file keeps the own types as `property_types` and the stored
properties as `properties`, one entry per owner (`owner`, `sets`: `name`,
`properties`: `key`, `type`, `value`, `source` unless `user`, `imported`,
`unit`, `decimals`), only for owners the design has (a deleted
component's are left out). Copies of components, and a design placed as a
component, bring their components', occurrences' and bodies' properties
(another design's root's become the new component's) with the own types
they use. A component that `paste_new` copies as its bodies keeps them
too, each body's on the body that stands for it, and its values refer to
the same parameters.

### Properties > Values that refer to other values

- **Copies.** A component copied into another design (`insert_component`
  with `link` false, `save_component_as_design`) brings the parameters
  that its properties, its occurrences' and its bodies' refer to, also
  those nothing else reads. One whose name that design has for another
  parameter takes a free name (`Length_1`), and the copied values refer to
  it. In a copy within the design (`paste_new`, making an occurrence
  unique) a reference to a dimension of the component names the copy's
  own dimension, and a user parameter is shared as before; the
  occurrence made unique follows with its own values too.

### Parameters and properties in drawings > Parameters in drawings' texts

- **Copied** with the drawing's component into another design
  (`insert_component` with `link` false, `save_component_as_design`): the
  parameters the texts name come along. One whose name that design has for
  another takes a free name (`Length_1`), and the copied texts name it. In
  a copy within the design (`paste_new`, `make_unique`) they name the
  copied features' own parameters, and the shared ones as before.

#### Geometry of other components > Sketch profiles of another component > Profile links through copies, moves, saves and replacements

A profile reference's `link` is kept, or rewritten as the other occurrence
links are, by every edit that moves occurrences, features or components,
in every feature that takes profiles (the list above). The body stays where
the design shows the regions:

- **A copy of a component** (`paste_new`, a copy inserted from the
  design): a feature of the copy whose sketch is outside the copied
  component keeps that sketch and the occurrence it was picked at, and is
  seen from the copy's occurrence; a sketch copied with it (a component
  holding both copied) is replaced by its copy, seen at the copy's
  occurrence.

## Mass property overrides

- **Copies without the link.** `paste_new`, `paste_components` and
  `insert_component` or a library insert with `link` false make components
  without a link. What a link gave them is written into `mass_overrides` as
  the copy's own, this design's own override of the same target first. The
  override of a component that came in flat is then the component's when
  the component holds no other bodies, else the body's when it stands for one;
  one of several of its bodies is left out, and `link_messages` says so.
  The same is done when the linked component is deleted and components of
  its design stay placed, shared by a `paste_new` of it.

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

### Joints > Joint commands and queries

- **Deleted and copied.** `delete_occurrence` deletes the joints,
  as-built joints and rigid groups that name an occurrence that is gone,
  with what depends on them; they are in its `deleted`. Copies of
  components (`paste_new`, an inserted copy) take their joints along,
  naming the copies' occurrences.

## Component links in copies and moves

- **Copies** (`paste_new`, `make_unique`, `insert_component` without
  `link`): geometry in the copied component, or in a component placed in
  it, is the copy's own, seen at the copy's occurrence. Geometry outside it
  stays the original's, seen where it was picked, and only the link's
  `target` is the copy's. A link whose two paths lead through another
  placement of the copied component is the copy's own as well: the feature
  refers to a part of its own assembly, whichever placement it was picked
  in. A Pocket Insert in the component seats the copied part in the copied
  target.

- **A copied component's drawings** (`paste_new`, `make_unique`) name the
  copy's bodies, occurrences and edges in their views and annotations, in
  what local sections' depths are measured to, in the sheets' hatch choices,
  in the links between views and in the parts of cut sheets with the
  sketches marked on them. The drawings of other components do so where they
  show the occurrence made unique.

```json
{"cmd": "paste_new", "occurrence": "O1"}
{"query": "feature", "uid": "F12"}
→ {"def": {"type": "shaft_spline", "mate": "F9",
           "mate_link": {"source": "O4/O5", "target": "O4/O6"}, …}, …}
```

Code: `core/model/src/features/feature_links.rs` (`FeatureDef::links`,
`links_mut`: one match over every feature type), `document/copy.rs`,
`document/copy/patterns.rs`, `document/copy/unique.rs`,
`document/copy/elsewhere.rs`, `document/copy/brought.rs` and
`document/copy/beside.rs` with `document/copy/beside/joints.rs`,
`document/follow_paths.rs`, `document/follow_placed.rs`,
`document/taken_in.rs`, `document/taken_in/picks.rs`,
`document/analysis_references.rs`,
`document/follow_studies.rs`, `document/held_analyses.rs`,
`document/selectable.rs`, `document/occurrence_origins.rs`,
`document/sketch_places.rs`, `placed_references.rs`, `cam/references.rs`,
`document/spatial_links.rs`. Tests: `copied_links_6459_tests`,
`moved_links_6459_tests`, `unique_links_6485_tests`,
`unique_inside_6502_tests`, `unique_beside_6505_tests`,
`placed_stores_6507_tests`, `display_states_follow_6508_tests`,
`replaced_stores_6512_tests`, `studies_follow_6512_tests`,
`taken_in_parts_6653_tests`,
`moved_analyses_6520_tests`, `display_follows_6520_tests`,
`moved_annotations_6523_tests`, `sketch_places_follow_6523_tests` and
`taken_in_placements_6659_tests` (`core/model-tests/assembly`),
`unique_flexible_6507_tests` (`core/model-tests/joints`),
`placed_picks_6507_tests`, `nest_moved_6512_tests`,
`taken_in_picks_6669_tests` and `taken_in_points_6681_tests`
(`core/model-tests/cam`),
`copied_hatches_links_6507_tests`, `moved_hatches_links_6508_tests` and
`model_refs_6460_tests` (`core/model-tests/drawing`),
`component_pattern_copy_6459_tests` (`core/model-tests/parts`), the mock
kernel.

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

## Convert to Features

**What is lost.** The component no longer follows its library: its BUILD
record, its library record and its link (of a part linked with options)
go, so library updates and configuration rows no longer change it, and the
BUILD tools that need a member (spacing, fitting fasteners by section,
Timber Frame membership, `build_edit`) no longer treat it as one; it is
listed with the other parts. What its lists showed is kept as properties
of the component in the `Library` set (source `library`): `Designation`,
`Supplier`, `Part number`, `Material`, `Grade` (a member's), `Section`
(`45 x 95 mm`) and `Length`; the parts list reads a stored `Designation`
and `Supplier` for a component that is no library part. The cut list
keeps its row as it was listed (the component's `listed`, saved with it:
its row for itself, the section's area and its source's stock), counted
with the part's quantity, and cuts its stock as before the conversion. A
copy of the component made with `paste_new` keeps the row and the stock too,
also when a body was moved into it and it is copied as its bodies. The
component keeps the source's purchased items as the part's values gave
them ([Purchased items of a design](#purchased-items-of-a-design)). A
source no derived part uses any more goes with the last one.

## Visibility and display

- **Sketches and construction features.** By default a sketch is hidden
  while a feature uses it and shown while none does
  ([Sketches hidden while features use them](#sketches-hidden-while-features-use-them));
  construction geometry, curve features, coordinate systems and joint
  origins are shown. A light bulb set with `set_feature_visible` wins; it
  is kept and saved with the feature (`"visible": true` or `false`) only
  where it differs from the default, so showing a hidden sketch that no
  feature uses forgets it. The `timeline` query gives a sketch's or
  construction feature's `visible` and `visible_set` (its light bulb was
  set). Deleting a feature forgets its visibility; `paste_new` and copied
  designs start with the defaults. Code: `document/browser.rs`
  (`has_visibility`).

### Visibility and display > New content under hidden parents

A component that only hidden occurrences place cannot be seen, whatever
its own light bulb and its occurrence's say. A command that adds content
to such a component, `add_feature` (a new body), `create_component`,
`insert_component` (Insert Component, Insert from Library), `import_file`
and `paste_new`, shows those occurrences again as part of its own undo
step, so that what it added can be seen.

### Materials > A body's appearance and its material

- **A component's appearance:** `set_component_material`'s
  `appearance_id` is the appearance that its bodies without one of their
  own show and print with; the design file keeps it in the component's
  `component_materials` entry (`appearance`). A copy of the component
  (`paste_new`, `make_unique`) keeps the default material and this
  appearance, also when `paste_new` copies it as its bodies (a linked
  component, one made from bodies).
