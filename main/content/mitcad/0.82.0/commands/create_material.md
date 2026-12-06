{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "create_material",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/create_material.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/create_material.json)

A filament's variants per printer and nozzle

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/create_material.json)

## Native command JSON Schema

Adds a material to the design (or, with library, to that library). Result: id (with library also library, version, path, warnings). Its reference: model\_reference \{"command": "create\_material"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "create_material" ` | Yes |  |  |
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
    "class": "wood",
    "cmd": "create_material",
    "density": 0.65,
    "name": "Walnut"
  },
  {
    "cmd": "create_material",
    "dataset": "aluminum/6061/t6"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a material to the design (or, with library, to that library). Result: id (with library also library, version, path, warnings). Its reference: model_reference {\"command\": \"create_material\"}.",
  "examples": [
    {
      "class": "wood",
      "cmd": "create_material",
      "density": 0.65,
      "name": "Walnut"
    },
    {
      "cmd": "create_material",
      "dataset": "aluminum/6061/t6"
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
      "const": "create_material"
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
  "title": "create_material",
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
| `create_material` | as in [Materials](commands-2.md#materials), with `variants` and `slicer` too | as `create_material` |

A filament's colour is its appearance

| Command | Fields | Result |
|---|---|---|
| `create_material`, `edit_material` | as in [Materials](commands-2.md#materials), and `appearances` (every appearance it offers, in order) | as there |

Materials

| Command | Fields | Result |
|---|---|---|
| `create_material` | `id` (the next free `custom<n>` when left out), `name` (`Material 1`, `Material 2`, ... when left out, never `New …`, mitcad#828; a copy `<its source's name> (copy)`, `(copy 2)`, ..., a copy of a copy counted on from its source's name, mitcad#655, mitcad#828; free among the design's and the libraries' names), `density`, `appearance`, `filament`, `class` (`metal`, `plastic`, `fdm_plastic`, `resin`, `wood` or `other`, mitcad#655, mitcad#1102, mitcad#1552: stored on the material, but `plastic` for `fdm_plastic` when the material has print settings, which make it an FDM plastic anyway; left out, a copy keeps its source's class and a new one is stored as worked out, see `library_items`; a new `wood` one without `appearance` or `appearances` gets the class's look, `wood_oak`, mitcad#1552), `based_on` (a material whose fields it starts from, by id, or a library's item `{library, id}`: Duplicate, with the appearance it carries; 1 g/cm³ and nothing else without it), `version`, `origin`, `project`, `properties`, `reference` and `dataset` ([Material properties](commands.md#material-properties)); with `library` see *Items where they live* ([Print profiles](#print-profiles)) | `id`; undo step `Create Material Acme PETG` (with a library item's appearance, one step) |

Print profiles

| Command | Fields | Result |
|---|---|---|
| `create_material`, `create_print_profile` with `library` | `library` (`user` or `project`), `project`, `based_on` (an id, or `{library, id}`), `id`, `name`, the item's fields (a profile's `kind` when not based on one); not `version`, `origin` | `id`, `library`, `version` (1), `path`; the file's undo step |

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

Tests: `filament_appearance_tests` (`core/model-tests/print`: a material
of three appearances, two bodies in two of them exported as two slots of
the same values and the right colours read back from the 3MF; an old
design's `filament_colour` loaded as an appearance of the list; the list
edited; a colour given at `create_material` the default and the purge
table's colours; the Appearance command and `appearance_id` growing the
list; a component's appearance printed; a material of three appearances
saved into a library and inserted into a new design with the same three,
`a_library_material_brings_its_whole_list_of_appearances`),
`material::tests`, `print_library::tests` (the item file's two fields);
the Replace Appearance condition in the application's unit test
`tests/material_menu.cpp`; the application's in
`tools/ui-filament-appearance-test.sh`, `app.ui-windows-filament-appearance`
and `app.ui-macos-filament-appearance`. A library material without its
own color (mitcad#1242): `library_own_colour_tests` (`core/model-tests/print`:
renamed, its density and a print setting changed, each carrying the color
made again; another missing default kept with a warning; a Duplicate; the
design's copy taking the edit) and the Materials window's rename in
`tools/ui-library-material-own-colour-test.sh` and
`app.ui-windows-library-material-own-colour`.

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

| Command | Fields | Result |
|---|---|---|
| `import_materials` | `text` (the file's text: the application reads the file), `format` (`json` or `csv`), `conflict` (on a name that is there already: `keep`, the default, `replace`, `keep_both`, or `ask`), `library` (`user` or `project`: into that library; the design when left out), `project` | `added` and `replaced` (ids), `kept` (names), `conflicts` (with `ask`: the names that are there already, and nothing imported; none: imported as with `keep`), `errors` (`{row, name, message}`: a material of the file that is not valid, its line in a CSV, its place from 1 in a JSON file, imported without it); one undo step `Import Materials`; a file that cannot be read at all is refused |
| `create_dataset_materials` | `entries` (the dataset entries' ids, `wood/walnut`, `panel/plywood_pine`: one or more), `library` (`user` or `project`: into that library; the design when left out), `project` (mitcad#1706) | `added` (the ids of the materials made, in the entries' order: each as `create_material` with that `dataset` makes it, its values, class, look and `reference`), `skipped` (the names of the entries not made because a material of that name, any case, is there already: the design's own or a built-in one it shows, or in a library its items or a built-in one; a second entry of the same name too); one undo step `Create Materials` (one made: `Create Material <name>`; none: no step), the library's files written in it; an entry the dataset lacks, or none, is refused and nothing is made |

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

## Print profiles

- **Made in a library.** `create_material` and `create_print_profile`
  with `library` (`user` or `project`) write a new item file (version 1)
  and change nothing in the design: from `based_on` (an item of the
  design, a built-in material, or a library's item `{library, id}`:
  Duplicate) or empty (a material of 1 g/cm³; a profile needs its
  `kind`). The name is `<name> (copy)` (then `(copy 2)`, ...,
  mitcad#828) after the item it is based on, else `Material 1`,
  `Printer 1`, `Process 1` (then `… 2`), free among the
  libraries' and the design's names; the id is the name's (`acme-petg-copy`)
  when not given, free among the libraries' items. A material's
  appearance that is not one of MitCad's goes with it into the file. The
  file is an undo step of its own (`Create Material Material 1`): undo
  removes it. The print managers (mitcad#704, mitcad#1135,
  `app/COMMANDS.md`) make them in the library the user chooses with these
  commands, on the open design's model or, with no design open, on an
  empty design of their own, so that the empty window does not change.
