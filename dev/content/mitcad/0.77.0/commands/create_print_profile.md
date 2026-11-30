{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "create_print_profile",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/create_print_profile.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/create_print_profile.json)

Print profiles

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/create_print_profile.json)

## Native command JSON Schema

Adds a printer or process profile to the design (or, with library, to that library). Result: id (with library also library, version, path). Its reference: model\_reference \{"command": "create\_print\_profile"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "create_print_profile" ` | Yes |  |  |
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
    "cmd": "create_print_profile",
    "kind": "process",
    "name": "Fine",
    "values": {
      "layer_height": 0.12
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a printer or process profile to the design (or, with library, to that library). Result: id (with library also library, version, path). Its reference: model_reference {\"command\": \"create_print_profile\"}.",
  "examples": [
    {
      "cmd": "create_print_profile",
      "kind": "process",
      "name": "Fine",
      "values": {
        "layer_height": 0.12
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
      "const": "create_print_profile"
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
  "title": "create_print_profile",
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

Print profiles

| Command | Fields | Result |
|---|---|---|
| `create_print_profile` | `kind`, `id` (the name's when left out, `bench-printer`; else `printer1`, `process1`, ...), `name` (`Printer 1`, `Process 1`, then `Printer 2`, ... when left out: one pattern for every kind, mitcad#655, never `New …`, mitcad#828; a copy `<its source's name> (copy)`, `(copy 2)`, ...; free among the design's and the libraries' names), `values`, `slicer`, `based_on` (a design profile whose fields it starts from, by id, or a library's item `{library, id}`: Duplicate), `version`, `origin`, `project`, `choose` (true: the design, the root, chooses it in the same undo step, mitcad#655); with `library` see *Items where they live* ([Print profiles](#print-profiles)) | `id`; undo step `Create Profile Bench printer`. Refused: keys of another set, values not of their key, a name another profile of the kind has |

Print profiles

| Command | Fields | Result |
|---|---|---|
| `create_material`, `create_print_profile` with `library` | `library` (`user` or `project`), `project`, `based_on` (an id, or `{library, id}`), `id`, `name`, the item's fields (a profile's `kind` when not based on one); not `version`, `origin` | `id`, `library`, `version` (1), `path`; the file's undo step |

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
