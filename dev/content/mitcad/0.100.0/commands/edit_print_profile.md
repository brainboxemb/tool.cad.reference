{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_print_profile",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_print_profile.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_print_profile.json)

Print profiles

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_print_profile.json)

## Native command JSON Schema

Changes the given fields of the design's profile (or, with library, that library's item). Result: \{\} (with library: version, path). Its reference: model\_reference \{"command": "edit\_print\_profile"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_print_profile" ` | Yes |  |  |
| ` based_on ` | ` string ` \| ` object ` | No | create\_print\_profile only: the profile whose fields it starts from: a design profile's id, or a library's item \{"library": "base" \| "user" \| "project", "id"\} (Duplicate) |  |
| ` choose ` | ` boolean ` | No | create\_print\_profile in the design: the design (the root) chooses it in the same undo step |  |
| ` id ` | ` string ` | No | create: its id (from its name, else printer\<n\> or process\<n\>, when left out); edit: the profile changed (needed: the API refuses an edit without it) |  |
| ` kind ` | ` string ` | No | create\_print\_profile: what it sets (when not based on one); with library: which of the library's two items of the id | enum: ` ["printer", "process"] ` |
| ` library ` | ` string ` | No | user or project: the command works on that library's item instead of the design's profile | enum: ` ["user", "project"] ` |
| ` name ` | ` string ` | No | Its name (Printer \<n\> or Process \<n\> when left out on create) |  |
| ` origin ` | ` object \| null ` | No | The library item it was copied from, \{library, id, version, declined\} (null: none) |  |
| ` project ` | ` string ` | No | The project's folder, when the design is in one (the project library's place) |  |
| ` slicer ` | ` object ` | No | A slicer's own keys by slicer id (\{"\<slicer\>": \{"\<key\>": value\}\}); a key's null removes it |  |
| ` values ` | ` object ` | No | Print Printer or Print Process values by key in the key map's JSON form (layer\_height; model\_reference \{"query": "print\_keys"\}); in edit\_print\_profile a key's null removes it |  |
| ` version ` | ` integer \| null ` | No | The library version it was copied at (null: none) | minimum: ` 0 ` |


### Structure: ` based_on `

- ` oneOf 1 ` — ` string `
- ` oneOf 2 ` — ` object `
    - ` id ` — ` string ` (required in this object)
    - ` library ` — ` string ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_print_profile",
    "id": "process1",
    "values": {
      "layer_height": 0.16
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes the given fields of the design's profile (or, with library, that library's item). Result: {} (with library: version, path). Its reference: model_reference {\"command\": \"edit_print_profile\"}.",
  "examples": [
    {
      "cmd": "edit_print_profile",
      "id": "process1",
      "values": {
        "layer_height": 0.16
      }
    }
  ],
  "properties": {
    "based_on": {
      "description": "create_print_profile only: the profile whose fields it starts from: a design profile's id, or a library's item {\"library\": \"base\" | \"user\" | \"project\", \"id\"} (Duplicate)",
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
    "choose": {
      "description": "create_print_profile in the design: the design (the root) chooses it in the same undo step",
      "type": "boolean"
    },
    "cmd": {
      "const": "edit_print_profile"
    },
    "id": {
      "description": "create: its id (from its name, else printer<n> or process<n>, when left out); edit: the profile changed (needed: the API refuses an edit without it)",
      "type": "string"
    },
    "kind": {
      "description": "create_print_profile: what it sets (when not based on one); with library: which of the library's two items of the id",
      "enum": [
        "printer",
        "process"
      ],
      "type": "string"
    },
    "library": {
      "description": "user or project: the command works on that library's item instead of the design's profile",
      "enum": [
        "user",
        "project"
      ],
      "type": "string"
    },
    "name": {
      "description": "Its name (Printer <n> or Process <n> when left out on create)",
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
    "slicer": {
      "description": "A slicer's own keys by slicer id ({\"<slicer>\": {\"<key>\": value}}); a key's null removes it",
      "type": "object"
    },
    "values": {
      "description": "Print Printer or Print Process values by key in the key map's JSON form (layer_height; model_reference {\"query\": \"print_keys\"}); in edit_print_profile a key's null removes it",
      "type": "object"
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
  "title": "edit_print_profile",
  "type": "object",
  "x-mitcad-restrictions": [
    "id is needed; based_on and choose are create_print_profile's.",
    "MCP refuses its library form: library given as a library's name (or based_on as an object) reads or writes that library's folder; leave them out to work on the design's own items.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Print profiles

| Command | Fields | Result |
|---|---|---|
| `edit_print_profile` | `id`, and what changes: `name`, `values` (a key's `null` removes it), `slicer` (a key's `null` removes it), `version`, `origin`. With `library` it edits the library's item in the [library forms](#print-libraries) (`id` the library's; `kind` when the library has a printer and a process of the id; not `version` or `origin`) | undo step `Edit Printer Bench printer` (`Edit Process ...`) unless nothing changes; the kind and id cannot change. With `library`: `version` (the library's new one; the old one when nothing changed), `path`; one undo step for the file and the design's copies |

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

## Bed surface and nozzle variants

```json
{"cmd": "edit_print_profile", "id": "duo", "values": {"bed_type": "adhesive_cool"}}
{"cmd": "export", "path": "kit.3mf", "plates": "one_file", "dialect": "bambu_studio"}
```

Tests: `a_two_extruder_project_names_its_bed_surface_filaments_and_variants`
(`core/model-tests/print/src/slicer_project_form_tests.rs`),
`the_bed_surface_is_the_bambu_family_s_bed_type` (`print_keys::tests`) and
`cli.h2d_project_settings_reported` (the reported four-plate design, when
the test files are there).

## 100 % infill and its patterns

At 100 % the sparse infill is solid, and a slicer lays it only in a pattern
it can also lay a top surface in: `rectilinear`, `alignedrectilinear`,
`concentric`, `hilbertcurve`, `archimedeanchords` and `octagramspiral`.
With another it asks to change the pattern or refuses the print. The rule
holds for every `dialect` but `cura`. It is in one place,
`core/print-keys/src/full_infill.rs`, and `print_keys` gives it with
`fill_pattern`:

- **Nothing is changed by itself.** `set_property`, `edit_print_profile`
  and the rest set what they are given, and a design that has such a pair
  keeps it. (The application's fields set `stand_in` with 100 %, in one
  undo step.)
