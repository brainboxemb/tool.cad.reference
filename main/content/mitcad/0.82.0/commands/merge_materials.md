{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "merge_materials",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/merge_materials.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/merge_materials.json)

A filament's variants per printer and nozzle

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/merge_materials.json)

## Native command JSON Schema

Merges one filament's separate materials into one with variants: the first takes the others. Result: id, warnings. Its reference: model\_reference \{"command": "merge\_materials"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "merge_materials" ` | Yes |  |  |
| ` ids ` | ` array ` of (` string `) | Yes | The materials, two or more: the first takes the others | minItems: ` 2 ` |
| ` library ` | ` string ` | No | user or project: that library's items are merged | enum: ` ["user", "project"] ` |
| ` project ` | ` string ` | No | The project's folder, when the design is in one (the project library's place) |  |


### Structure: ` ids `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "merge_materials",
    "ids": [
      "custom1",
      "custom2"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Merges one filament's separate materials into one with variants: the first takes the others. Result: id, warnings. Its reference: model_reference {\"command\": \"merge_materials\"}.",
  "examples": [
    {
      "cmd": "merge_materials",
      "ids": [
        "custom1",
        "custom2"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "merge_materials"
    },
    "ids": {
      "description": "The materials, two or more: the first takes the others",
      "items": {
        "type": "string"
      },
      "minItems": 2,
      "type": "array"
    },
    "library": {
      "description": "user or project: that library's items are merged",
      "enum": [
        "user",
        "project"
      ],
      "type": "string"
    },
    "project": {
      "description": "The project's folder, when the design is in one (the project library's place)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "ids"
  ],
  "title": "merge_materials",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP refuses its library form: library given as a library's name (or based_on as an object) reads or writes that library's folder; leave them out to work on the design's own items.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

A filament's variants per printer and nozzle

| Command | Fields | Result |
|---|---|---|
| `merge_materials` | `ids` (two or more: the first takes the others), `library` (`user` or `project`: that library's items), `project` | `id` (the first's). In the design the first takes the merged values and the filament's name (unless another material shows it), the others go and the bodies and components that named them name it; one undo step `Merge Materials Shop PLA`. In a library the first item's file takes them (its next version) and the others' files go, one undo step; the design's copies of those that bodies use stay as the design's own. Refused for materials two of which are for any printer. A merged default appearance nothing has is kept (mitcad#1242, *A library's material* in [A filament's color is its appearance](#a-filaments-colour-is-its-appearance)): a material's own color made again, another id named in `warnings` |

## A filament's variants per printer and nozzle

- **Materials kept apart.** Designs and libraries from before have one
  material per preset ("Shop PLA @Bench X" and "Shop PLA @Bench Y"); they
  load unchanged, without variants. `slicer_presets`' `merge` lists the
  target's groups of them (two or more plastics of one filament and
  colour, one of them for a printer, that can be merged: `[{"name",
  "items": [{"id", "name"}]}]`), `import_slicer_presets` with
  `merge_separate` merges them first in the same undo step (`merged` in
  its answer; `presets` may then be empty), and `merge_materials` merges
  some by id.

## A filament's colour is its appearance

- **A library's material** (mitcad#1067; `print_library.rs`,
  `document/print_library.rs`, `document/library_items.rs`) keeps its
  whole list: its file carries every appearance of the list that is not
  the library's, the default's in `appearance` as before and the others
  in `appearances` (in the list's order; left out when there are none, so
  a material of one appearance is written as before). `save_to_print_library`,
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
  design's is left out. A *default* that is none of these (mitcad#1242:
  a slicer import or an older version wrote the item without it) refuses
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
  from then on (a design copy showing it gets it too); another id stays
  the default, carried by none, and the answer's `warnings` names it
  (`material generic-tpu: there is no appearance lost_look; kept as its
  default`). `library_items` gives a library material row's
  `carried_appearances` (`id`, `name`, `base_color`, `display_color`), so
  that its appearances are named and coloured before the design has them.
