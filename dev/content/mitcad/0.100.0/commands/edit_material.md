{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_material",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_material.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_material.json)

Materials

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_material.json)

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
| ` machining ` | ` object \| null ` | No | How it is cut (null: not set): what it cuts like, and cutting values of its own, which go over the shop's and MitCad's |  |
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

### Structure: ` machining `

- ` group ` — ` string \| null `: What it cuts like; null: not set; enum: ` ["steel_1040", "steel_4140", "stainless_304", "stainless_316", "aluminium_6061", "aluminium_7075", "brass_c360", "copper_c110", "plastic", "softwood", "hardwood", "mdf", "plywood", "titanium_6al4v", "cast_iron_gray", null] `
- ` numbers ` — ` object \| null `: Its own values; one that is null or left out in a change is cleared or kept, null for all clears them
    - ` carbide_drill_f10 ` — ` number \| null `: Carbide drills' feed per turn at 10 mm, mm; exclusiveMinimum: ` 0 `
    - ` carbide_drill_vc ` — ` number \| null `: Carbide drills' cutting speed, m/min; exclusiveMinimum: ` 0 `
    - ` carbide_fz10 ` — ` number \| null `: Carbide end mills' feed per tooth at 10 mm, mm; exclusiveMinimum: ` 0 `
    - ` carbide_vc ` — ` number \| null `: Carbide end mills' cutting speed, m/min; exclusiveMinimum: ` 0 `
    - ` hss_drill_f10 ` — ` number \| null `: HSS drills' feed per turn at 10 mm, mm; exclusiveMinimum: ` 0 `
    - ` hss_drill_vc ` — ` number \| null `: HSS drills' cutting speed, m/min; exclusiveMinimum: ` 0 `
    - ` hss_fz10 ` — ` number \| null `: HSS end mills' feed per tooth at 10 mm, mm; exclusiveMinimum: ` 0 `
    - ` hss_vc ` — ` number \| null `: HSS end mills' cutting speed, m/min; exclusiveMinimum: ` 0 `
    - ` tap_vc ` — ` number \| null `: Taps' cutting speed, m/min; exclusiveMinimum: ` 0 `

### Structure: ` properties `

- ` elongation ` — ` number \| null `: Elongation at break, %
- ` endurance_limit ` — ` number \| null `: Endurance limit of a smooth specimen, fully reversed, MPa
- ` loss_factor ` — ` number \| null `: Loss factor of a swing, twice its share of critical damping: above 0, at most 1
- ` max_service_temperature ` — ` number \| null `
- ` poissons_ratio ` — ` number \| null `
- ` rubber ` — ` object \| null `: The law of a rubber or a TPU, which nonlinear studies follow; the whole object replaces the material's, null takes it away. Give one of: the law's constants, curve, shore\_a. The rubber\_fit query tries values and gives the fit. MitCad brings no rubber values
    - ` bulk_modulus ` — ` number `: MPa; left out: from Poisson's ratio when it is below 0.5, else 2000
    - ` c01 ` — ` number `: MPa
    - ` c10 ` — ` number `: MPa
    - ` c20 ` — ` number `: MPa
    - ` c30 ` — ` number `: MPa
    - ` curve ` — ` array ` of (` array ` of (` number `)): A tensile test's \[stretch, nominal stress in MPa\] points the constants are fitted to: the stretch is the length over the undeformed length (2: twice as long), the stress the force over the undeformed section
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `
    - ` law ` — ` string `: neo\_hookean takes c10, mooney\_rivlin c10 and c01, yeoh c10, c20 and c30; default: ` "neo_hookean" `; enum: ` ["neo_hookean", "mooney_rivlin", "yeoh"] `
    - ` max_stretch ` — ` number `: The largest stretch typed constants hold for; the results warn past it; exclusiveMinimum: ` 1 `
    - ` shore_a ` — ` number `: The Shore A hardness: only a rough neo-Hookean estimate of the stiffness; minimum: ` 20 `; maximum: ` 95 `
- ` sn_curve ` — ` array \| null `: \[cycles, fully reversed stress amplitude in MPa\] points of a smooth specimen, for fatigue studies; null or \[\] takes it away
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
- ` specific_heat ` — ` number \| null `: Specific heat capacity, J/(kg\*K)
- ` stress_strain_curve ` — ` array \| null `: \[strain, true stress in MPa\] points from the yield point on; null or \[\] takes it away
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
- ` tensile_strength ` — ` number \| null `
- ` tensile_strength_xy ` — ` number \| null `: A printed part's tensile strength along its layers, MPa (a print strength study takes it before tensile\_strength, the raw plastic's)
- ` tensile_strength_z ` — ` number \| null `: A printed part's tensile strength across its layers, MPa
- ` thermal_conductivity ` — ` number \| null `
- ` thermal_expansion ` — ` number \| null `
- ` yield_strength ` — ` number \| null `
- ` youngs_modulus ` — ` number \| null `
- ` youngs_modulus_z ` — ` number \| null `: A printed part's Young's modulus across its layers, MPa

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
    "machining": {
      "additionalProperties": false,
      "description": "How it is cut (null: not set): what it cuts like, and cutting values of its own, which go over the shop's and MitCad's",
      "properties": {
        "group": {
          "description": "What it cuts like; null: not set",
          "enum": [
            "steel_1040",
            "steel_4140",
            "stainless_304",
            "stainless_316",
            "aluminium_6061",
            "aluminium_7075",
            "brass_c360",
            "copper_c110",
            "plastic",
            "softwood",
            "hardwood",
            "mdf",
            "plywood",
            "titanium_6al4v",
            "cast_iron_gray",
            null
          ],
          "type": [
            "string",
            "null"
          ]
        },
        "numbers": {
          "additionalProperties": false,
          "description": "Its own values; one that is null or left out in a change is cleared or kept, null for all clears them",
          "properties": {
            "carbide_drill_f10": {
              "description": "Carbide drills' feed per turn at 10 mm, mm",
              "exclusiveMinimum": 0,
              "type": [
                "number",
                "null"
              ]
            },
            "carbide_drill_vc": {
              "description": "Carbide drills' cutting speed, m/min",
              "exclusiveMinimum": 0,
              "type": [
                "number",
                "null"
              ]
            },
            "carbide_fz10": {
              "description": "Carbide end mills' feed per tooth at 10 mm, mm",
              "exclusiveMinimum": 0,
              "type": [
                "number",
                "null"
              ]
            },
            "carbide_vc": {
              "description": "Carbide end mills' cutting speed, m/min",
              "exclusiveMinimum": 0,
              "type": [
                "number",
                "null"
              ]
            },
            "hss_drill_f10": {
              "description": "HSS drills' feed per turn at 10 mm, mm",
              "exclusiveMinimum": 0,
              "type": [
                "number",
                "null"
              ]
            },
            "hss_drill_vc": {
              "description": "HSS drills' cutting speed, m/min",
              "exclusiveMinimum": 0,
              "type": [
                "number",
                "null"
              ]
            },
            "hss_fz10": {
              "description": "HSS end mills' feed per tooth at 10 mm, mm",
              "exclusiveMinimum": 0,
              "type": [
                "number",
                "null"
              ]
            },
            "hss_vc": {
              "description": "HSS end mills' cutting speed, m/min",
              "exclusiveMinimum": 0,
              "type": [
                "number",
                "null"
              ]
            },
            "tap_vc": {
              "description": "Taps' cutting speed, m/min",
              "exclusiveMinimum": 0,
              "type": [
                "number",
                "null"
              ]
            }
          },
          "type": [
            "object",
            "null"
          ]
        }
      },
      "type": [
        "object",
        "null"
      ]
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
        "elongation": {
          "description": "Elongation at break, %",
          "type": [
            "number",
            "null"
          ]
        },
        "endurance_limit": {
          "description": "Endurance limit of a smooth specimen, fully reversed, MPa",
          "type": [
            "number",
            "null"
          ]
        },
        "loss_factor": {
          "description": "Loss factor of a swing, twice its share of critical damping: above 0, at most 1",
          "type": [
            "number",
            "null"
          ]
        },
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
        "rubber": {
          "additionalProperties": false,
          "description": "The law of a rubber or a TPU, which nonlinear studies follow; the whole object replaces the material's, null takes it away. Give one of: the law's constants, curve, shore_a. The rubber_fit query tries values and gives the fit. MitCad brings no rubber values",
          "properties": {
            "bulk_modulus": {
              "description": "MPa; left out: from Poisson's ratio when it is below 0.5, else 2000",
              "type": "number"
            },
            "c01": {
              "description": "MPa",
              "type": "number"
            },
            "c10": {
              "description": "MPa",
              "type": "number"
            },
            "c20": {
              "description": "MPa",
              "type": "number"
            },
            "c30": {
              "description": "MPa",
              "type": "number"
            },
            "curve": {
              "description": "A tensile test's [stretch, nominal stress in MPa] points the constants are fitted to: the stretch is the length over the undeformed length (2: twice as long), the stress the force over the undeformed section",
              "items": {
                "items": {
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "type": "array"
            },
            "law": {
              "default": "neo_hookean",
              "description": "neo_hookean takes c10, mooney_rivlin c10 and c01, yeoh c10, c20 and c30",
              "enum": [
                "neo_hookean",
                "mooney_rivlin",
                "yeoh"
              ],
              "type": "string"
            },
            "max_stretch": {
              "description": "The largest stretch typed constants hold for; the results warn past it",
              "exclusiveMinimum": 1,
              "type": "number"
            },
            "shore_a": {
              "description": "The Shore A hardness: only a rough neo-Hookean estimate of the stiffness",
              "maximum": 95,
              "minimum": 20,
              "type": "number"
            }
          },
          "type": [
            "object",
            "null"
          ]
        },
        "sn_curve": {
          "description": "[cycles, fully reversed stress amplitude in MPa] points of a smooth specimen, for fatigue studies; null or [] takes it away",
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
        "specific_heat": {
          "description": "Specific heat capacity, J/(kg*K)",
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
        "tensile_strength_xy": {
          "description": "A printed part's tensile strength along its layers, MPa (a print strength study takes it before tensile_strength, the raw plastic's)",
          "type": [
            "number",
            "null"
          ]
        },
        "tensile_strength_z": {
          "description": "A printed part's tensile strength across its layers, MPa",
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
        },
        "youngs_modulus_z": {
          "description": "A printed part's Young's modulus across its layers, MPa",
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
| `edit_material` | `id`, and the fields that change: `name`, `density`, `appearance` (null: none), `appearances`, `filament` (its keys are set, a key with null removed), `slicer` (a slicer's own keys by slicer id, a key with null removed), `variants` (every variant, in the place of those it has), `variant` (one: `{"printer", "nozzle", "filament"}` sets its values, a key with null removed, and makes it when the material has none of that printer and nozzle; `{"printer", "nozzle", "remove": true}` removes it), `class`, `sheet_process` (null takes it away), `version`, `origin`, `machining`, `properties`, `reference`; `library`, `project` (that library's item: the change applied key by key on its newest version and the design's copies) | undo step `Edit Material Acme PETG` unless nothing changes; a built-in one is refused (`create_material` with `based_on`, or with its id, makes one the design can change); `dataset` is refused. With `library`: `version` (the library's new one; the old one when nothing changed), `path`, one undo step for the file and the design's copies; `version` and `origin` refused |

## Sheet process profiles

The [sheet_rules](#sheet_rules) fields of the profile:

| Field | Meaning |
|---|---|
| `process` | `metal`, `board` or `laser_sheet`. Left out, the rules' component's material gives it: the material's own `sheet_process` (`create_material` and `edit_material` take it, null takes it away), else its class's (metal for Metal, laser sheet for Wood and General Plastic), else metal. Board is never taken from a class: a board material says so by its own `sheet_process`. |
| `kerf` | mm, at least 0, default 0: the width the cutting beam takes away. Cut sheets compensate each part for its own rules' ([Kerf compensation of cut sheets](#kerf-compensation-of-cut-sheets)), and a kerf bend's slits take it as their width when the lattice gives none. |
| `flute` | The board's flute, for the crease table. |

The Materials window's **Sheet Process** (By Class, which names the class's
profile, or Metal, Board, Laser Sheet) sets a material's `sheet_process`
(`edit_material`).

### Print profiles > The Print property sets

On a component (`C0` the root: the design's), an occurrence or a body
([Properties](parameters.md#properties)):

- `Print Filament` is the material's (`edit_material`): `set_property`
  refuses it.

### Print profiles > Import from a slicer

**An installed slicer's presets** (`print_files/installed.rs`,
`document/slicer_presets.rs`). The user
presets of the Bambu-family slicers installed (Bambu Studio, OrcaSlicer,
QIDI Studio), read straight from their data folders, never changed:
`%APPDATA%\<key>` on Windows, `~/Library/Application Support/<key>` on
macOS, `$XDG_CONFIG_HOME/<key>` (else `~/.config/<key>`) on Linux and a
Flatpak's `~/.var/app/<id>/config/<key>`, `<key>` `BambuStudio`,
`OrcaSlicer` or `QIDIStudio`; a slicer is installed when its folder has
`user/`, or `system/` and an app config (below) whose `models` enables a
printer. Its presets are
`user/<account>/{machine,process,filament}/*.json`
(`default` without an account). After them come the slicer's own
presets the user enabled there (`system`), read from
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
preset includes (`include`: a two-extruder printer's
machine G-code, a filament's values per nozzle variant) are filled in
too, found by name as the bases are, each preset of the chain with its
templates under its own values and over its base's, a later template's
over an earlier one's, a template's own templates and base under its
values; templates not found are reported as left out ("the values …
takes from its templates …"), never as a complete import, and templates
that include each other in a loop or nest deeper than 8 are the import's
error. Every key comes
through the chain, the filament's colour and temperatures as much as
the rest. A ticked preset
whose kind and name the target has (`same`) either overrides that item
(`same_name: override`: into a library its next version, as
`edit_print_profile` / `edit_material` with `library`; into the design
the design's item of that name; a filament's appearance with it) or comes in as a copy under the next
free name (`copy`, the default: `Fine 2`, `Fine 3`, ...); two of one name
in one import make the second a copy. New items get ids no library has
for their kind, version 1. Into the design the whole import is one undo
step `Import Presets of Bambu Studio`, the overrides with it; it chooses
nothing.

## A filament's variants

The material commands take the variants:

| With variants | Fields | Result |
|---|---|---|
| `edit_material` | as in [Materials](app-and-agents.md#materials), and `variants` (every variant, in the place of those it has), `variant` (one: `{"printer", "nozzle", "filament"}` sets its values, a key with null removed, and makes it when the material has none of that printer and nozzle; `{"printer", "nozzle", "remove": true}` removes it), `slicer` (a slicer's own keys by slicer id, a key with null removed); also with `library` | as `edit_material` |
| `create_material` | as in [Materials](app-and-agents.md#materials), with `variants` and `slicer` too | as `create_material` |

## A filament's colour is its appearance

- **A material's appearances.** A [material](app-and-agents.md#materials) keeps its
  default `appearance` and `appearances`: the others it offers, in their
  order (PLA Basic: Bright Green, then Black, White, Translucent Blue).
  The `materials` query gives each material's `appearances`: every one it
  offers, its default first (the default alone without a list, none
  without an appearance). `create_material` and `edit_material` take
  `appearances`, every appearance it offers in order, in the place of its
  list: the default stays when it is among them, else the first is the
  default (none for an empty list); each must exist. `appearance` alone
  makes one of the list the default (the old default staying in the
  list), or replaces the default with another one; with
  `appearances` too, it is the default and the list keeps the others.
  `library_items` gives a material row's `appearances` too.

- **No colour of its own.** A material keeps no `filament_colour`: the
  export writes the colour of the appearance a body prints with, and a
  colour the material sets is never written. A `filament_colour` given to
  a material becomes an appearance of its list: when a design file
  loads, when a library's item or an import comes into the design, and
  when `create_material` or `edit_material` sets it. An appearance of its
  list of that colour is used, else a new plastic appearance of the
  design (`<name> color`, as an import's). Set by `create_material` or
  `edit_material` without an `appearance`, it becomes the default (the
  colour is what is to print; the old default stays in the list); with an
  `appearance` in the same command, and from a file, a library's item or
  an import, it is the default only when the material has none, so that a
  design keeps the look it showed. The key is then gone. A slicer import
  makes every filament's appearance itself
  ([Import from a slicer](#import-from-a-slicer)).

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

- **A material's appearances:** a material keeps its default
  `appearance` and `appearances`, the others it offers in order.
  `appearances` in `create_material` and `edit_material` is every
  appearance it offers in order, in the place of its list: the default
  stays when it is among them, else the first is the default (none for an
  empty list); each must exist. `appearance` alone makes one of the list
  the default (the old default staying in the list), or replaces the
  default with another one; with `appearances` too, it is the default and
  the list keeps the others. `library_items` gives a material row's
  `appearances` too.

- **No colour of its own:** a material keeps no `filament_colour`; a
  colour given to `create_material` or `edit_material` (or coming from a
  file, a library item or an import) becomes an appearance of its list
  (rules: [A filament's colour is its appearance](printing.md#a-filaments-colour-is-its-appearance)).

## Material properties

- **Properties:** a material's `properties` holds the values given, in
  the model's units: `youngs_modulus` (MPa, above 0), `poissons_ratio`
  (above -1, at most 0.5), `yield_strength` (MPa, above 0),
  `tensile_strength` (MPa, above 0, the ultimate one), `elongation`
  (the elongation at break of a tensile test, % of the gauge length, 0
  or more), `max_service_temperature` (°C, above absolute
  zero), `thermal_expansion` (the coefficient, µm/(m·°C)),
  `thermal_conductivity` (W/(m·K), above 0) and `specific_heat` (the
  specific heat capacity, J/(kg·K), above 0); Mechanical the
  first five, Thermal the last four; a printed part's
  `tensile_strength_xy` (along its layers), `tensile_strength_z` and
  `youngs_modulus_z` (across them; MPa, above 0, Mechanical); and `stress_strain_curve` (Mechanical), the
  curve of a tensile test as `[strain, true stress in MPa]` points from
  the yield point on: the strain the total strain without a unit, the
  strains growing from point to point, the stress never falling, the
  first above 0, at most 500 points (the form of the nonlinear studies'
  plastic `curve`); an empty list or `null` takes it away, and a change
  gives it whole. A rubber's law is `rubber` ([Rubber in nonlinear
  studies](simulation.md#rubber-in-nonlinear-studies)). Mechanical too, for
  fatigue studies:
  `endurance_limit` (MPa, above 0, the fully reversed stress amplitude a
  smooth specimen stands without end) and `sn_curve`, `[cycles, stress
  amplitude in MPa]` points, the cycles from 1 up and growing, the stress
  falling and not under the endurance limit, at most 500, changed as the
  other curve is. `loss_factor` (Mechanical, no unit, above 0 and at most
  1) is how fast a swing dies out in the material, twice its share of
  critical damping. A value
  not given is left out, never 0; a file without
  them has none. `create_material` and `edit_material` take `properties`
  with the values that change (`null` takes one away; an unknown key is
  refused). The **printing** values are the print settings' own (no
  second set): the extruder temperature is the filament's `temperature`,
  the bed temperature its `bed_temperature`.

## What a material cuts like

`create_material` and `edit_material` take the fields to change: `machining:
{"group": "titanium_6al4v"}`, `{"numbers": {"carbide_vc": 55, "tap_vc":
null}}`; null takes one away, `"numbers": null` all numbers, `"machining":
null` all of it. A copy (`based_on`) keeps its source's; a new material has
none, whatever its name. Refused: a word that is no group, a number that is
not above zero, a built-in material.

## Rubber in nonlinear studies

A material's `rubber` gives the law a nonlinear study calculates a body of
rubber or TPU by; with it, or without, a nonlinear study with large
displacements takes contacts that open and slide:

```json
{"cmd": "edit_material", "id": "seal", "properties": {"rubber":
  {"law": "mooney_rivlin", "c10": 0.35, "c01": 0.15, "max_stretch": 2}}}
{"cmd": "edit_material", "id": "strip", "properties": {"rubber":
  {"law": "yeoh", "curve": [[1, 0], [1.2, 0.5], [1.6, 1.1], [2, 1.5], [2.5, 2.1]]}}}
{"cmd": "edit_material", "id": "foot", "properties": {"rubber": {"shore_a": 70}}}
```

Values that give no usable law are refused in the words of `edit_material`.
The Materials window's Rubber group tries what is typed with this query.
