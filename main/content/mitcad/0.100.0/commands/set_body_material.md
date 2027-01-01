{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_body_material",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_body_material.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_body_material.json)

Materials

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_body_material.json)

## Native command JSON Schema

Sets a body's material, from the design or a library, with its appearance or keeping the body's. Its reference: model\_reference \{"command": "set\_body\_material"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_body_material" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The body | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` appearance ` | ` string ` | No | replace: the material's appearance becomes the body's; keep: the body keeps its own; left out: replace unless set by hand | enum: ` ["replace", "keep"] ` |
| ` appearance_id ` | ` string ` | No | Instead of appearance: one of the material's appearances for the body (one it does not offer yet joins its list) |  |
| ` expression ` | ` string ` | No | Instead of material: an expression whose text names it, which it then follows (model\_reference \{"section": "Bindings: values from expressions"\}); "" removes it |  |
| ` library ` | ` string ` | No | The material is that library's item, copied into the design (or its copy reused) in the same undo step | enum: ` ["base", "user", "project"] ` |
| ` material ` | ` string \| null ` | No | A built-in or design material's id (with library: that library's item); null: its component's default |  |
| ` project ` | ` string ` | No | The project's folder, when the design is in one (the project library's place) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_body_material",
    "material": "pla",
    "uid": "F2.b0"
  },
  {
    "appearance": "keep",
    "cmd": "set_body_material",
    "material": null,
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a body's material, from the design or a library, with its appearance or keeping the body's. Its reference: model_reference {\"command\": \"set_body_material\"}.",
  "examples": [
    {
      "cmd": "set_body_material",
      "material": "pla",
      "uid": "F2.b0"
    },
    {
      "appearance": "keep",
      "cmd": "set_body_material",
      "material": null,
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "appearance": {
      "description": "replace: the material's appearance becomes the body's; keep: the body keeps its own; left out: replace unless set by hand",
      "enum": [
        "replace",
        "keep"
      ],
      "type": "string"
    },
    "appearance_id": {
      "description": "Instead of appearance: one of the material's appearances for the body (one it does not offer yet joins its list)",
      "type": "string"
    },
    "cmd": {
      "const": "set_body_material"
    },
    "expression": {
      "description": "Instead of material: an expression whose text names it, which it then follows (model_reference {\"section\": \"Bindings: values from expressions\"}); \"\" removes it",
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
      "description": "A built-in or design material's id (with library: that library's item); null: its component's default",
      "type": [
        "string",
        "null"
      ]
    },
    "project": {
      "description": "The project's folder, when the design is in one (the project library's place)",
      "type": "string"
    },
    "uid": {
      "description": "The body",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_body_material",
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
| `set_body_material` | `uid`, `material` (a built-in id below or one of the design's materials; with `library` that library's item; null: none of its own), `appearance` (`replace`: the material's appearance becomes the body's; `keep`: the body keeps its own; left out: replace unless the body's appearance was set by hand), or `appearance_id` (instead of `appearance`, refused together: the appearance for the body, one the material offers or one that joins its list), `library` (`base`, `user`, `project`), `project`, or `expression` (a text: a material id, else the name of one material; [Bindings](core.md#bindings-values-from-expressions)) | `{}`; undo step `Set Material of Body1` (material, appearance and the material's grown list together; a library's item copied in, or the design's copy of it reused, in the same step); nothing recomputed; the body must exist at the marker |

## Bindings: values from expressions

| Set by | `expression` | Undo step |
|---|---|---|
| `set_body_appearance` | a text: an appearance id, else the name of one appearance (`switch(Color; 'Black'; 'paint_black'; 'White'; 'Paint - White'; 'plastic_white')`) | `Set Appearance of Body1` |
| `set_face_appearance` | as above, for the faces given | `Set Appearance of Face of Body1` |
| `set_body_material` | a text: a material id, else the name of one material | `Set Material of Body1` |
| `set_body_visible` | a condition: shown while it holds | `Show Body1 When` |

### Bodies > Material and appearance of new bodies

Until it gets one of its own, such a body takes the material and the
appearance of the body it was made from, each on its own and live: a copy
of a copy follows the chain back, a later change of the source changes the
copies, and nothing is written into the copies' attributes, so undo,
saving and reopening keep only what the user set. Everything that reads a
body's material or look follows it: `body_material` (its `source` is
`body`, with `made_from`: the body whose material it is), the shaded and
rendered views, the picture, the 3MF, glTF, USDZ and URDF colours, the
print settings, the masses, Center of Mass and the lists. The `bodies`
query gives such a body's `material` and `appearance` as it takes them,
with `made_from` (the body it was made from) while it takes either from
there, and also: `material_from` (the body whose material `material` is,
when the body has none of its own and takes its source's);
`default_material` and `default_material_from` (the material the body
takes once its own is cleared, `set_body_material` with no material, and
the body it comes from, when a body it was made from names one; left out
otherwise: it then takes its component's default); `appearance_from` and
`default_appearance_from` (the same of its appearance; left out: its
material's look). The Material tool reads them: a body with
`material_from` has no material of its own (the picker starts on
**Default**), and when every picked body has the same `default_material`,
the picker's **Default** entry names that material (**Default (Wood -
Oak)**), its line the body it comes from, in the place of the root's
default; the Appearance tool likewise with `appearance_from` and
`default_appearance_from`.

A copy's own material or appearance (`set_body_material`,
`set_body_appearance`) stays its own through edits of the pattern and
reopening; a copy the pattern makes anew (a larger count) takes the
source's. `set_body_material` with no material and the material's
appearance (`replace`, or left out on an appearance not set by hand) on
such a body clears its appearance too, so that it takes its source's
material and look again. An [envelope](#envelope) takes its source's
appearance once, when it is added, and finds a copy's appearance through
its source.

### Wing Structure: ribs and spars > Bodies, components and materials

- **Materials**: the body's own (`set_body_material`), else the override's,
  else the group's or the spar's, else what any body has. A design that links
  this one gives its ribs and spars the same. The built-in ones
  have typical densities ([Built-in materials](app-and-agents.md#built-in-materials)).

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Linked:** each body of the base feature takes its source's material
  and appearance as its own (`material`, `appearance` in the `bodies`
  query), and its entry of the base feature's `bodies` records them.
  When the link is read again (`update_links`, `update_link`,
  `update_library_parts` with another version or row), a body whose
  material is still the one its source gave takes the source's new one;
  a material set on the inserted body by hand (`set_body_material`) or
  by a material binding (`set_body_material` with `expression`) stays.
  Appearances follow the same rule. The bodies of a component replaced by
  a link to its saved design (`save_component_as_design` with `replace`)
  record the material and appearance they have of their own as given by
  the file, and follow it alike. So do those made of the default material
  of a component inside the replaced one: that material, and the
  appearance chosen with it, become the linked body's. A link shown by its
  envelope keeps its bodies' materials as they are.

#### Import and export > .f3d import with the timeline > Appearances and materials of an .f3d file

The import gives the replayed bodies the file's appearances and
materials, after the replay (part of its undo step):

- A body gets MitCad's material (`set_body_material`) where the file's
  is one of MitCad's: the same name (its description up to the first
  comma, or the last part of its classification; also with a grade after
  it, `Aluminum 6061`; ABS written out) and its density within 2 %.
  Every material is listed in the report.

## CAM: the stock is a material of the design

Example: a setup of the body's material, then stock of another alloy on
purpose:

```json
[
  {"cmd": "set_body_material", "uid": "F1.b0", "material": "aluminum"},
  {"cmd": "cam_setup_add", "setup": {"machine": "mill"}},
  {"cmd": "cam_setup_edit", "setup": 1, "changes": {"stock_material": {"material": "aluminum_7075"}}}
]
```

## A filament's colour is its appearance

- **A body's appearance.** A body has a material and one of its
  appearances: `set_body_material` takes `appearance_id`, the appearance
  for the body (Material ▸ PLA Basic ▸ Black), in the place of
  `appearance` (`replace` or `keep`, refused together). Without it,
  `replace` (and the default unless the body's appearance was set by
  hand) keeps the body's appearance when the new material offers it, else
  gives the material's default. An appearance is set by hand when the
  material the body is made of does not offer it; `material_conflicts`
  lists the bodies whose appearance was set by hand and the new material
  does not offer.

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

## Casework

| Command | Fields | Result |
| --- | --- | --- |
| `add_casework` | `type` (`cabinet`, `box` or `drawer`), `width`, `depth`, `height` (outside; along x, y front to back, z), `thickness` (the panels'; default 18 mm a cabinet's, 10 mm a box's, 12 mm a drawer's), `joint_depth` (the dados', rabbets' and grooves'; default a third of the thickness), `name` (its component's; default `Cabinet`, `Box` or `Drawer`, made free with ` (2)`), `component` (default true: in a component of its own, placed in the active one; false: in the active component), `material` (every panel's, as `set_body_material` takes it: `plywood_birch`, `wood_oak`, `mdf_raw`, ...), and the type's fields below; each size a number in mm or an expression | `type`, `component`, `occurrence` (null without a component of its own), `name`, `group`, `parameters` (field: the parameter's name), `panels` (`[{name, feature, body}]`), `joints` (`[{feature, kind, panel, into}]`), `grooves` (`[{feature, name}]`), `pins` (a cabinet's shelf-pin pattern), `slides` (a drawer's slide planes), `features` (every feature made, in order); undo step `Casework Cabinet` (`Box`, `Drawer`) |

## Appearances

- A body without an appearance, or with an id in neither list (an
  imported one), has the default look. A material carries appearances:
  setting a body's material sets the body's appearance to the material's,
  unless the body's appearance was set by hand or `set_body_material`
  says `keep` ([A body's appearance and its material](#a-bodys-appearance-and-its-material)).

### Materials > What a body is made of

- **A body made from another body** (a pattern's or a mirror's copy, a
  split's piece) takes, until it gets one of its own, the material and
  the appearance of the body it was made from, live
  ([Material and appearance of new bodies](solid-features.md#material-and-appearance-of-new-bodies));
  `set_body_material` with no material and the material's appearance
  (`replace`, or left out on an appearance not set by hand) on such a
  body clears its appearance too, so that it takes its source's material
  and look again.

### Materials > A body's appearance and its material

- **Outside the list:** an appearance a body gets outside the list of the
  design's material it is made of joins that list, in the same undo step:
  `set_body_appearance` (the Appearance command; not an `expression`),
  `set_body_material` and `set_component_material` with an
  `appearance_id`. A built-in material cannot change in a design: its
  list stays, and the body's appearance counts as set by hand. The
  model's own `set_body_appearance` (imports) adds nothing.

### Materials > Material targets

A Material pick on such a component is the bodies' `set_body_material`
commands as one undo step (the application's `merge_undo`); Undo brings
back every earlier assignment and binding. The component's default stays
as it was. A drawing of the component names the materials of the bodies
its views show in the MATERIAL field and `{material}` (`drawing`'s title
fields), so it follows the pick without retyping; a `Material` property
stays the field's override.
