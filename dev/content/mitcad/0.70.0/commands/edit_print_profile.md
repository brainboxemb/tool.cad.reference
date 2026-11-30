{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "edit_print_profile",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/edit_print_profile.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/edit_print_profile.json)

Print profiles

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/edit_print_profile.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Print profiles

| Command | Fields | Result |
|---|---|---|
| `edit_print_profile` | `id`, and what changes: `name`, `values` (a key's `null` removes it), `slicer` (a key's `null` removes it), `version`, `origin`; with `library` see *Items where they live* ([Print profiles](#print-profiles)) | undo step `Edit Printer Bench printer` (`Edit Process ...`) unless nothing changes; the kind and id cannot change |

Print profiles

| Command | Fields | Result |
|---|---|---|
| `edit_material`, `edit_print_profile` with `library` | `library`, `project`, `id` (the library's), the fields that change (a profile's `kind` when the library has a printer and a process of the id) | `version` (the library's new one; the old one when nothing changed), `path`; one undo step for the file and the design's copies |

## Print profiles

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
