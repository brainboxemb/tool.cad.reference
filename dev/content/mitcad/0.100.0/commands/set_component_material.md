{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_component_material",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_component_material.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_component_material.json)

Materials

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_component_material.json)

## Native command JSON Schema

Sets a component's default material for its bodies without one of their own. Its reference: model\_reference \{"command": "set\_component\_material"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_component_material" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component by uid (C0 the root) or name |  |
| ` appearance_id ` | ` string ` | No | One of the material's appearances for its bodies without one of their own; left out: the material's default |  |
| ` library ` | ` string ` | No | The material is that library's item, copied into the design (or its copy reused) in the same undo step | enum: ` ["base", "user", "project"] ` |
| ` material ` | ` string \| null ` | No | A material's id (with library: that library's item); null or left out: none of its own |  |
| ` project ` | ` string ` | No | The project's folder, when the design is in one (the project library's place) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_component_material",
    "component": "C0",
    "material": "pla"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a component's default material for its bodies without one of their own. Its reference: model_reference {\"command\": \"set_component_material\"}.",
  "examples": [
    {
      "cmd": "set_component_material",
      "component": "C0",
      "material": "pla"
    }
  ],
  "properties": {
    "appearance_id": {
      "description": "One of the material's appearances for its bodies without one of their own; left out: the material's default",
      "type": "string"
    },
    "cmd": {
      "const": "set_component_material"
    },
    "component": {
      "description": "The component by uid (C0 the root) or name",
      "type": "string"
    },
    "library": {
      "description": "The material is that library's item, copied into the design (or its copy reused) in the same undo step",
      "enum": [
        "base",
        "user",
        "project"
      ],
      "type": "string"
    },
    "material": {
      "description": "A material's id (with library: that library's item); null or left out: none of its own",
      "type": [
        "string",
        "null"
      ]
    },
    "project": {
      "description": "The project's folder, when the design is in one (the project library's place)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "component"
  ],
  "title": "set_component_material",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP refuses its library form: library given as a library's name (or based_on as an object) reads or writes that library's folder; leave them out to work on the design's own items.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Materials

| Command | Fields | Result |
|---|---|---|
| `set_component_material` | `component` (uid, `C0` the root, or name), `material` (an id, or null: none of its own), `appearance_id` (one of the material's appearances for the component's bodies without one of their own; left out: the material's default; refused without a material), `library` (`base`, `user`, `project`: `material` is that library's item), `project` | `{}`; undo step `Set Default Material of Arm` unless nothing changes; a library's item is copied in first (or the design's copy of it reused) in the same step |

## Discard History

- **`flatten`:** the bodies of every visible occurrence inside the
  component (at its first placement in the design), placed as they are now
  (the evaluated placements; rigid moves by location, `Kernel::move_shape`),
  become bodies of the new base feature, each named `<occurrence> <body>`
  (`Bolt:3 Body1`). The occurrences placed in it go, and the components
  only they placed with their features (`occurrences`, `components`); its
  joints, rigid groups and patterns of components go
  (`assembly_features`). Linked, library and BUILD components, those with
  sheet metal bodies and those with a sketch that a member has its section
  from stay placed where they are, directly in the
  component (re-parented from deeper down, out of their patterns:
  `kept_components`, one for each placement). One in a sub-assembly that
  the component holds several times stays at each of them: the first is the
  occurrence it was, the others are new occurrences with its properties,
  its Show When and its joint values there. A sub-assembly placed outside
  the component too keeps its own there. One in a hidden occurrence is
  hidden afterwards. A body's material that a component inside gave it is
  written as its own, and so is the appearance chosen with it
  (`set_component_material`'s `appearance_id`) when the body has none of
  its own; a body without an appearance keeps the colour its import gave
  it. References through a flattened placement follow
  that placement's new body: an occurrence path and the body, face, edge
  and vertex names held with it (in one JSON object or list, or a link's
  `source`) are read together; the path ends at the component's
  occurrence. A feature with picks in several places (`from` with
  `from_occurrence` and `to` with `to_occurrence`, the two bodies of a
  Mortise and Tenon or a wood joint) has each pick follow by the path of its
  own. A feature outside that changed a body inside (a Mortise and Tenon of
  the design) stays and changes the new body, which is the body as it was
  before that feature, so its result is in the design once. Refused, as for
  the component's own bodies, where it cannot: a cut across components
  (`cut_scope`), a feature that made the body in the component, one that names a
  sketch or construction geometry that goes, a component changed or moved inside
  after that feature or placed outside the component too, and, with
  `one_body_per_component`, a body that
  would become one with others.
  `one_body_per_component`: each placement's bodies of one kind
  (solids, surfaces, meshes) become one compound body named after the
  placement. It has the first body's appearance, and the faces of the
  bodies that look different get theirs as per-face appearances; when one
  of the bodies has no appearance, neither has the compound body, and the
  faces of all the others get theirs.

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **No material in the source:** a body whose source design names no
  material for it gets none of its own. It is made of the design's
  default material, named as the body's component's or the root's
  (`set_component_material`), and of no material where the design names
  none: no density and no mass, never a silent steel.

## A filament's colour is its appearance

- **A component's appearance.** `set_component_material` takes
  `appearance_id` too: the appearance of the component's default material
  that its bodies without one of their own print with (left out: the
  material's default; refused without a material). The design file keeps
  it in the component's `component_materials` entry (`appearance`). A
  file whose entry names an appearance neither the design nor the library
  has (edited by hand) opens all the same: that appearance is dropped, the
  component keeps its material and shows the material's appearance, and
  `load_warnings` says so (`component_materials[0]: there is no
  appearance no_such_look; the component shows its material's`). The
  `materials` query gives a material's `component_appearances`
  (`{"C2": "plastic_black"}`, only the components that chose one).

- **Outside the list.** An appearance a body gets outside the list of the
  design's material it is made of joins that list for the design, in the
  same undo step: `set_body_appearance` (the Appearance command; not an
  `expression`), `set_body_material` and `set_component_material` with an
  `appearance_id`. A built-in material cannot change in a design: its list
  stays, and the body's appearance counts as set by hand. The model's own
  `set_body_appearance` (imports) adds nothing.

- **A library's material** (`print_library.rs`,
  `document/print_library.rs`, `document/library_items.rs`) keeps its
  whole list: its file carries every appearance of the list that is not
  the library's, the default's in `appearance` and the others
  in `appearances` (in the list's order; left out when there are none, so
  a material of one appearance is written with `appearance` alone).
  `save_to_print_library`,
  `create_material` and `edit_material` with a `library` carry them from
  the design (or from the item duplicated). Inserting the item into a
  design (`copy_from_print_library`, a `library` named by
  `set_body_material` or `set_component_material`,
  `update_from_print_library`, `create_material` based on it) brings the
  whole list: a carried appearance the design does not have is added; one
  the design has of the same id and look is used; one of the same id and
  another look comes under a free id (`translucent_blue_1`) in its place of
  the list, and counts as the same when a newer version is compared.
  Another of the list that is neither the library's nor carried nor the
  design's is left out. A *default* that is none of these (an item file
  without it, such as one a slicer import wrote) refuses
  only a change that names it (`appearance`): `edit_material` and
  `create_material` with a `library` (a rename, a density, print
  settings, a Duplicate of the item) and `merge_materials` go on. When
  it is the material's own color, `<id>_colour` of its id or of the one
  it was copied from (`based_on`), its `-` and `/` as `_`
  (`generic-tpu-bbl-a1m` → `generic_tpu_bbl_a1m_colour`), it is made
  again as an import makes it (the library's white plastic in the
  material's filament color: its own `filament_colour`, else a slicer's
  `default_filament_colour` it keeps, else the neutral gray `#BFBFBF`;
  named `<name> color`, an FDM plastic's look) and the file carries it
  afterwards (a design copy showing it gets it too); another id stays
  the default, carried by none, and the answer's `warnings` names it
  (`material generic-tpu: there is no appearance lost_look; kept as its
  default`). `library_items` gives a library material row's
  `carried_appearances` ([Print libraries](#print-libraries)).

### Materials > A body's appearance and its material

- **Outside the list:** an appearance a body gets outside the list of the
  design's material it is made of joins that list, in the same undo step:
  `set_body_appearance` (the Appearance command; not an `expression`),
  `set_body_material` and `set_component_material` with an
  `appearance_id`. A built-in material cannot change in a design: its
  list stays, and the body's appearance counts as set by hand. The
  model's own `set_body_appearance` (imports) adds nothing.

- **A component's appearance:** `set_component_material`'s
  `appearance_id` is the appearance that its bodies without one of their
  own show and print with; the design file keeps it in the component's
  `component_materials` entry (`appearance`). A copy of the component
  (`paste_new`, `make_unique`) keeps the default material and this
  appearance, also when `paste_new` copies it as its bodies (a linked
  component, one made from bodies).

### Materials > Material targets

- `default`: the component's own default material
  (`set_component_material`), null without one or for `bodies`.

## The material new designs start with

The application's preference Default material (Preferences › Design; Steel
by default) is the default material of a new design's root (`C0`,
`set_component_material`), set as the design is made.

- **The key** is `mitcad/<id>` (a built-in material, else one of MitCad's
  library) or `user/<id>` (My library). A built-in material is named by its
  id; a library's one is copied into the design with its appearances and its
  `origin`, as `set_component_material` with `library` copies it. Empty and
  `mitcad/steel` add nothing: the design is as without the preference.

- **`component_appearance`** in a row of the `bodies` query: the appearance
  a body shows from the component whose default material it is made of, when
  one was chosen with it (`set_component_material`'s `appearance_id`, or a
  new design's default material). Left out for a body with an appearance or
  a material of its own, and where none was chosen. The design's pictures,
  shaded drawing views and STEP, IGES, OBJ, USDZ and URDF files show the
  body in it too (`Document::shown_appearance`).
