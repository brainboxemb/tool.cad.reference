{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "edit_material",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/edit_material.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/edit_material.json)

A filament's variants per printer and nozzle

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/edit_material.json)

## Native command JSON Schema

Changes the given fields of the design's material (or, with library, that library's item). Result: \{\} (with library: version, path, warnings). Its reference: model\_reference \{"command": "edit\_material"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_material" ` | Yes |  |  |
| ` appearance ` | ` string \| null ` | No | Its default appearance's id (null: none) |  |
| ` appearances ` | ` array ` of (` string `) | No | Every appearance it offers, in order, in the place of its list |  |
| ` based_on ` | ` string ` \| ` object ` | No | create\_material only: the material whose fields it starts from: an id of the design's (or a built-in one), or a library's item \{"library": "base" \| "user" \| "project", "id"\} (Duplicate) |  |
| ` class ` | ` string ` | No | Its class | enum: ` ["metal", "plastic", "fdm_plastic", "resin", "wood", "other"] ` |
| ` dataset ` | ` string ` | No | create\_material only: the bundled material dataset's entry it starts from (aluminum/6061/t6) |  |
| ` density ` | ` number ` | No | Density, g/cm³ |  |
| ` filament ` | ` object ` | No | Print Filament values by key in the key map's JSON form (model\_reference \{"query": "print\_keys"\}); in edit\_material a key's null removes it |  |
| ` id ` | ` string ` | No | create: its id (the next free custom\<n\> when left out); edit: the material changed (needed: the API refuses an edit without it) |  |
| ` library ` | ` string ` | No | user or project: the command works on that library's item instead of the design's material (base is read-only) | enum: ` ["user", "project"] ` |
| ` name ` | ` string ` | No | Its name (Material \<n\> when left out on create) |  |
| ` origin ` | ` object \| null ` | No | The library item it was copied from, \{library, id, version, declined\} (null: none) |  |
| ` project ` | ` string ` | No | The project's folder, when the design is in one (the project library's place) |  |
| ` properties ` | ` object ` | No | Mechanical and thermal properties given (a null takes one away; model\_reference \{"section": "Material properties"\}) |  |
| ` reference ` | ` object \| null ` | No | Where its values came from (null takes it away) |  |
| ` sheet_process ` | ` string \| null ` | No | The sheet process its sheet parts default to (mitcad#1939); null: its class's | enum: ` ["metal", "board", "laser_sheet", null] ` |
| ` slicer ` | ` object ` | No | A slicer's own keys by slicer id (\{"\<slicer\>": \{"\<key\>": value\}\}); a key's null removes it |  |
| ` variant ` | ` object ` | No | One variant set (made when missing; a filament key's null removed) or removed (remove: true), after variants |  |
| ` variants ` | ` array ` of (` object `) | No | Every variant (values for one printer and nozzle), in the place of those it has |  |
| ` version ` | ` integer \| null ` | No | The library version it was copied at (null: none) | minimum: ` 0 ` |


### Structure: ` appearances `

- ` Array item ` — ` string `

### Structure: ` based_on `

- ` oneOf 1 ` — ` string `
- ` oneOf 2 ` — ` object `
    - ` id ` — ` string ` (required in this object)
    - ` library ` — ` string ` (required in this object)

### Structure: ` properties `

- ` max_service_temperature ` — ` number \| null `
- ` poissons_ratio ` — ` number \| null `
- ` stress_strain_curve ` — ` array \| null `: \[strain, true stress in MPa\] points from the yield point on; null or \[\] takes it away
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
- ` tensile_strength ` — ` number \| null `
- ` thermal_conductivity ` — ` number \| null `
- ` thermal_expansion ` — ` number \| null `
- ` yield_strength ` — ` number \| null `
- ` youngs_modulus ` — ` number \| null `

### Structure: ` reference `

- ` grade ` — ` string `
- ` material ` — ` string `
- ` revision ` — ` string `
- ` source ` — ` string ` (required in this object)

### Structure: ` variant `

- ` filament ` — ` object `
- ` nozzle ` — ` number `
- ` printer ` — ` string ` (required in this object)
- ` remove ` — ` boolean `

### Structure: ` variants `

- ` Array item ` — ` object `
    - ` filament ` — ` object `
    - ` nozzle ` — ` number `
    - ` printer ` — ` string ` (required in this object)
    - ` slicer ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "appearance": null,
    "cmd": "edit_material",
    "density": 1.24,
    "id": "custom1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes the given fields of the design's material (or, with library, that library's item). Result: {} (with library: version, path, warnings). Its reference: model_reference {\"command\": \"edit_material\"}.",
  "examples": [
    {
      "appearance": null,
      "cmd": "edit_material",
      "density": 1.24,
      "id": "custom1"
    }
  ],
  "properties": {
    "appearance": {
      "description": "Its default appearance's id (null: none)",
      "type": [
        "string",
        "null"
      ]
    },
    "appearances": {
      "description": "Every appearance it offers, in order, in the place of its list",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "based_on": {
      "description": "create_material only: the material whose fields it starts from: an id of the design's (or a built-in one), or a library's item {\"library\": \"base\" | \"user\" | \"project\", \"id\"} (Duplicate)",
      "oneOf": [
        {
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "id": {
              "type": "string"
            },
            "library": {
              "type": "string"
            }
          },
          "required": [
            "library",
            "id"
          ],
          "type": "object"
        }
      ]
    },
    "class": {
      "description": "Its class",
      "enum": [
        "metal",
        "plastic",
        "fdm_plastic",
        "resin",
        "wood",
        "other"
      ],
      "type": "string"
    },
    "cmd": {
      "const": "edit_material"
    },
    "dataset": {
      "description": "create_material only: the bundled material dataset's entry it starts from (aluminum/6061/t6)",
      "type": "string"
    },
    "density": {
      "description": "Density, g/cm³",
      "type": "number"
    },
    "filament": {
      "description": "Print Filament values by key in the key map's JSON form (model_reference {\"query\": \"print_keys\"}); in edit_material a key's null removes it",
      "type": "object"
    },
    "id": {
      "description": "create: its id (the next free custom<n> when left out); edit: the material changed (needed: the API refuses an edit without it)",
      "type": "string"
    },
    "library": {
      "description": "user or project: the command works on that library's item instead of the design's material (base is read-only)",
      "enum": [
        "user",
        "project"
      ],
      "type": "string"
    },
    "name": {
      "description": "Its name (Material <n> when left out on create)",
      "type": "string"
    },
    "origin": {
      "description": "The library item it was copied from, {library, id, version, declined} (null: none)",
      "type": [
        "object",
        "null"
      ]
    },
    "project": {
      "description": "The project's folder, when the design is in one (the project library's place)",
      "type": "string"
    },
    "properties": {
      "additionalProperties": false,
      "description": "Mechanical and thermal properties given (a null takes one away; model_reference {\"section\": \"Material properties\"})",
      "properties": {
        "max_service_temperature": {
          "type": [
            "number",
            "null"
          ]
        },
        "poissons_ratio": {
          "type": [
            "number",
            "null"
          ]
        },
        "stress_strain_curve": {
          "description": "[strain, true stress in MPa] points from the yield point on; null or [] takes it away",
          "items": {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "tensile_strength": {
          "type": [
            "number",
            "null"
          ]
        },
        "thermal_conductivity": {
          "type": [
            "number",
            "null"
          ]
        },
        "thermal_expansion": {
          "type": [
            "number",
            "null"
          ]
        },
        "yield_strength": {
          "type": [
            "number",
            "null"
          ]
        },
        "youngs_modulus": {
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "reference": {
      "description": "Where its values came from (null takes it away)",
      "properties": {
        "grade": {
          "type": "string"
        },
        "material": {
          "type": "string"
        },
        "revision": {
          "type": "string"
        },
        "source": {
          "type": "string"
        }
      },
      "required": [
        "source"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "sheet_process": {
      "description": "The sheet process its sheet parts default to (mitcad#1939); null: its class's",
      "enum": [
        "metal",
        "board",
        "laser_sheet",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "slicer": {
      "description": "A slicer's own keys by slicer id ({\"<slicer>\": {\"<key>\": value}}); a key's null removes it",
      "type": "object"
    },
    "variant": {
      "additionalProperties": false,
      "description": "One variant set (made when missing; a filament key's null removed) or removed (remove: true), after variants",
      "properties": {
        "filament": {
          "type": "object"
        },
        "nozzle": {
          "type": "number"
        },
        "printer": {
          "type": "string"
        },
        "remove": {
          "type": "boolean"
        }
      },
      "required": [
        "printer"
      ],
      "type": "object"
    },
    "variants": {
      "description": "Every variant (values for one printer and nozzle), in the place of those it has",
      "items": {
        "additionalProperties": false,
        "properties": {
          "filament": {
            "type": "object"
          },
          "nozzle": {
            "type": "number"
          },
          "printer": {
            "type": "string"
          },
          "slicer": {
            "type": "object"
          }
        },
        "required": [
          "printer"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "version": {
      "description": "The library version it was copied at (null: none)",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "edit_material",
  "type": "object",
  "x-mitcad-restrictions": [
    "id is needed; dataset and based_on are refused.",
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
| `edit_material` | as in [Materials](commands-2.md#materials), and `variants` (every variant, in the place of those it has), `variant` (one: `{"printer", "nozzle", "filament"}` sets its values, a key with null removed, and makes it when the material has none of that printer and nozzle; `{"printer", "nozzle", "remove": true}` removes it), `slicer` (a slicer's own keys by slicer id, a key with null removed); also with `library` | as `edit_material` |

A filament's colour is its appearance

| Command | Fields | Result |
|---|---|---|
| `create_material`, `edit_material` | as in [Materials](commands-2.md#materials), and `appearances` (every appearance it offers, in order) | as there |

Materials

| Command | Fields | Result |
|---|---|---|
| `edit_material` | `id`, and the fields that change: `name`, `density`, `appearance` (null: none), `filament` (its keys are set, a key with null removed), `class`, `version`, `origin`, `properties`, `reference` ([Material properties](commands.md#material-properties)); with `library` see *Items where they live* ([Print profiles](#print-profiles)) | undo step `Edit Material Acme PETG` unless nothing changes; a built-in one is refused (`create_material` with `based_on`, or with its id, makes one the design can change) |

Print profiles

| Command | Fields | Result |
|---|---|---|
| `edit_material`, `edit_print_profile` with `library` | `library`, `project`, `id` (the library's), the fields that change (a profile's `kind` when the library has a printer and a process of the id) | `version` (the library's new one; the old one when nothing changed), `path`; one undo step for the file and the design's copies |

## A filament's colour is its appearance

- **A material's appearances.** A [material](commands-2.md#materials) keeps its
  default `appearance` and `appearances`: the others it offers, in their
  order (PLA Basic: Bright Green, then Black, White, Translucent Blue).
  The `materials` query gives each material's `appearances`: every one it
  offers, its default first (the default alone without a list, none
  without an appearance). `create_material` and `edit_material` take
  `appearances`, every appearance it offers in order, in the place of its
  list: the default stays when it is among them, else the first is the
  default (none for an empty list); each must exist. `appearance` alone
  makes one of the list the default (the old default staying in the
  list), or replaces the default with another one as before; with
  `appearances` too, it is the default and the list keeps the others.
  `library_items` gives a material row's `appearances` too.

- **No colour of its own.** A material keeps no `filament_colour`: the
  export writes the colour of the appearance a body prints with, and a
  colour the material sets is never written. One from before becomes an
  appearance of its list: when a design file loads, when a library's item
  or an import comes into the design, and when `create_material` or
  `edit_material` sets it. An appearance of its list of that colour is
  used, else a new plastic appearance of the design (`<name> color`, as an
  import's). Set by `create_material` or `edit_material` without an
  `appearance`, it becomes the default (the colour is what is to print;
  the old default stays in the list); with an `appearance` in the same
  command, and from a file, a library's item or an import, it is the
  default only when the material has none, so that a design keeps the
  look it showed. The key is then gone. A slicer import makes every filament's appearance itself
  (mitcad#1053).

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

## Material properties

- **Properties:** a material's `properties` holds the values given, in
  the model's units: `youngs_modulus` (MPa, above 0), `poissons_ratio`
  (above -1, at most 0.5), `yield_strength` (MPa, above 0),
  `tensile_strength` (MPa, above 0, the ultimate one, mitcad#3353),
  `max_service_temperature` (°C, above absolute zero),
  `thermal_expansion` (the coefficient, µm/(m·°C)) and `thermal_conductivity` (W/(m·K), above 0, mitcad#3277); Mechanical the first
  four, Thermal the last three; and `stress_strain_curve` (mitcad#3353,
  Mechanical), the curve of a tensile test as `[strain, true stress in
  MPa]` points from the yield point on: the strain the total strain
  without a unit, the strains growing from point to point, the stress
  never falling, the first above 0, at most 500 points (the form of the
  nonlinear studies' plastic `curve`); an empty list or `null` takes it
  away, and a change gives it whole. A value not given is left out, never 0;
  designs and library files from before have none and read as before.
  `create_material` and `edit_material` take `properties` with the values
  that change (`null` takes one away; an unknown key is refused). The
  **printing** values are the print settings' own (no second set): the
  extruder temperature is the filament's `temperature`, the bed
  temperature its `bed_temperature`.

- **The dataset** is the bundled material dataset (Apache-2.0,
  `third_party/material-properties`): typical values of 112 metals and 7
  printing materials, offline; and beside it MitCad's own woods and
  wood-based panels (mitcad#1552, MIT, `core/model/data/wood_materials.json`):
  10 woods (`wood/birch`, `wood/cedar`, `wood/cherry`,
  `wood/douglas_fir`, `wood/eucalyptus`, `wood/maple`, `wood/oak`,
  `wood/pine`, `wood/teak`, `wood/walnut`) with their density and
  Young's modulus at 12 % moisture, and 7 panels (`panel/chipboard`,
  `panel/mdf_raw`, `panel/osb3`, `panel/plywood_birch`,
  `panel/plywood_eucalyptus`, `panel/plywood_pine`,
  `panel/plywood_spruce`) with their density, all of the class `wood`,
  each with a look of its own from the appearance library (`wood_oak`,
  `plywood_birch`, `panel_osb`, …) and its `reference` naming the public
  source its values were checked against
  ([material-files.md](../../../docs/material-files.md), "The woods and
  panels"); a value the source does not give is not given. Both are
  searched and listed as one, the third-party materials first. Their
  thermal conductivities are MitCad's own data (mitcad#3333, MIT,
  `core/model/data/thermal_conductivity.json`), by entry id, each from a
  public source; an entry no public source gives one for has none
  ([material-files.md](../../../docs/material-files.md), "Thermal
  conductivities").
  `create_material` with `dataset` (an
  entry's id, `aluminum/6061/t6`) makes a material of the entry's values,
  converted from the dataset's units, its class, an appearance of its
  kind and the entry as its `reference` (the dataset, material, grade and
  the data's revision); it is named as the entry (`Aluminum 6061, T6`,
  numbered when the name is taken) and is the user's own: a newer dataset
  never changes it. With `library` it is made there. `dataset` and
  `based_on` together are refused; `edit_material` refuses `dataset`.
  `create_dataset_materials` (mitcad#1706, below) makes several at once,
  skipping a name that is there already. Five common woods and panels
  are built in with the dataset's values (`wood_oak`, ..., see
  [Materials](commands-2.md#materials)).

## Sheet process profiles

`process` is `metal`, `board` or `laser_sheet`; left out, the rules'
component's material gives it: the material's own `sheet_process`
(`create_material` and `edit_material` take it, null takes it away), else
its class's (metal for Metal, laser sheet for Wood and General Plastic),
else metal. Board is never guessed from a class: a board material says so
by its `sheet_process`.
`kerf` (mm, at least 0, default 0) is the width the cutting beam takes
away: Cut sheets compensate for it, and a kerf bend's slits take it as
their width. `flute` names the board's flute for the crease table.

### Sheet process profiles > Marks, profile layers and Flat Pack editing

A cut sheet's part takes `marks` (`add_cut_sheet_parts` with the parts,
`edit_cut_sheet_part` in place of the part's): `[{"sketch":"F9","kind":"engrave"}]`,
`kind` `engrave` or `score`. Each sketch's curves and text outlines
(construction curves left out) are laid on the part along the face it is
seen along (on a Flat Pattern part, in its fixed panel's plane, mirrored
for a back view) and placed with it; `export_cut_sheet` writes them on the
part's profile's engrave and score layers (`ENGRAVE`, `SCORE` for laser
sheet and metal; `PRINT`, `SCORE` for board) and as SVG layers. A Flat
Pattern part's bend lines take its profile's bend layers (`BEND_UP` and
`BEND_DOWN` for metal, `CREASE` and `CREASE_REVERSE` for board, `SCORE` for
laser sheet), and a kerf bend's slits are cut on `CUT_INNER` in place of its
line. A part's profile is its body's sheet rules', else its component's
material's, else metal. The Materials window's **Sheet Process** (By Class,
naming the class's, or Metal, Board, Laser Sheet) sets a material's
`sheet_process` (`edit_material`). `export_die_line` takes `marks` too, laid on the
Flat Pattern's fixed panel.

## Print profiles

**The `Print` property sets.** On a component (`C0` the root: the
design's), an occurrence or a body ([Properties](#properties)):

- `Print Filament` is the material's (`edit_material`): `set_property`
  refuses it.

- **Edited in its library.** `edit_material` and `edit_print_profile`
  with `library` read that library's item, apply the change key by key
  on top of its newest version (so an older copy never overwrites newer
  keys) and write it as the next version. The design's copies of it take
  the same change; a copy that had the library's version is then at the
  new one, an older copy stays older. The file and the copies are one
  undo step (`Edit Material Acme PETG`, `Edit Process Draft`): undo and
  redo write the file back too, unless another design saved it since
  (then it stays as it is). An edit to the values the library's newest
  version has already (another design made them, this one kept its own)
  writes no file and keeps the version; the design's copies that differ
  still take it, as an undo step of its own (mitcad#758). `version` and
  `origin` are the library's own and refused.

**An installed slicer's presets** (mitcad#830,
`print_files/installed.rs`, `document/slicer_presets.rs`). The user
presets of the Bambu-family slicers installed (Bambu Studio, OrcaSlicer,
QIDI Studio), read straight from their data folders, never changed:
`%APPDATA%\<key>` on Windows, `~/Library/Application Support/<key>` on
macOS, `$XDG_CONFIG_HOME/<key>` (else `~/.config/<key>`) on Linux and a
Flatpak's `~/.var/app/<id>/config/<key>`, `<key>` `BambuStudio`,
`OrcaSlicer` or `QIDIStudio`; a slicer is installed when its folder has
`user/`, or `system/` and an app config (below) whose `models` enables a
printer (mitcad#871). Its presets are
`user/<account>/{machine,process,filament}/*.json`
(`default` without an account). After them come the slicer's own
presets the user enabled there (mitcad#871, `system`), read from
`system/<vendor>/{machine,process,filament}/` as the slicer's app config
`<key>.conf` says: the printers whose model and nozzle are in its
`models` (`{vendor, model, nozzle_diameter}`), the processes for one of
them (`compatible_printers`), and the filaments named in its `filaments`
(with a printer model's `default_materials` when none listed suits one
of its printers) that suit one of them, each kind by name in any case;
only presets meant to be chosen
(`instantiation` not `false`), never the bases, and none without an app
config. A preset's `inherits` is filled in from
the user's own presets of its account and the slicer's `system/` presets
(those of its vendor folder first), up the chain, the nearer value
winning; a base that is missing stays
named and the report says so (as for a preset file). The templates a
preset includes (`include`, mitcad#2008: a two-extruder printer's
machine G-code, a filament's values per nozzle variant) are filled in
too, found by name as the bases are, each preset of the chain with its
templates under its own values and over its base's, a later template's
over an earlier one's, a template's own templates and base under its
values; templates not found are reported as left out ("the values …
takes from its templates …"), never as a complete import, and templates
that include each other in a loop or nest deeper than 8 are the import's
error. Every key comes
through the chain, the filament's colour and temperatures as much as
the rest (mitcad#1053). A ticked preset
whose kind and name the target has (`same`) either overrides that item
(`same_name: override`: into a library its next version, as
`edit_print_profile` / `edit_material` with `library`; into the design
the design's item of that name; a filament's appearance with it) or comes in as a copy under the next
free name (`copy`, the default: `Fine 2`, `Fine 3`, ...); two of one name
in one import make the second a copy. New items get ids no library has
for their kind, version 1. Into the design the whole import is one undo
step `Import Presets of Bambu Studio`, the overrides with it; it chooses
nothing.
