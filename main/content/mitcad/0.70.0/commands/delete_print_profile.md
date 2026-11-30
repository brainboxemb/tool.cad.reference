{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "delete_print_profile",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/delete_print_profile.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/delete_print_profile.json)

Print profiles

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/delete_print_profile.json)

## Native command JSON Schema

Deletes the design's profile (or, with library, that library's item). Result: owners (the components, occurrences and bodies that chose it; with library: path, kept, removed). Its reference: model\_reference \{"command": "delete\_print\_profile"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_print_profile" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The profile |  |
| ` kind ` | ` string ` | No | With library: which, when the library has a printer and a process of the id | enum: ` ["printer", "process"] ` |
| ` library ` | ` string ` | No | user or project: that library's item is deleted | enum: ` ["user", "project"] ` |
| ` project ` | ` string ` | No | The project's folder, when the design is in one (the project library's place) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_print_profile",
    "id": "process1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes the design's profile (or, with library, that library's item). Result: owners (the components, occurrences and bodies that chose it; with library: path, kept, removed). Its reference: model_reference {\"command\": \"delete_print_profile\"}.",
  "examples": [
    {
      "cmd": "delete_print_profile",
      "id": "process1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_print_profile"
    },
    "id": {
      "description": "The profile",
      "type": "string"
    },
    "kind": {
      "description": "With library: which, when the library has a printer and a process of the id",
      "enum": [
        "printer",
        "process"
      ],
      "type": "string"
    },
    "library": {
      "description": "user or project: that library's item is deleted",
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
    "id"
  ],
  "title": "delete_print_profile",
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
| `delete_print_profile` | `id`; with `library` (and `kind` when the library has a printer and a process of the id) see *Items where they live* ([Print profiles](#print-profiles)) | `owners`: the components, occurrences and bodies that chose it, which no longer do; undo step `Delete Profile Bench printer` |

Print profiles

| Command | Fields | Result |
|---|---|---|
| `delete_material`, `delete_print_profile` with `library` | `library`, `project`, `id`, `kind` (a profile's, when needed) | `path` (removed), `kept` (the design's copies that stay, its own unsaved items now), `removed` (unused copies taken out); one undo step with the file |

## Print profiles

- **Deleted from its library.** `delete_material` and
  `delete_print_profile` with `library` remove the item's file. A design
  copy that bodies or components use (a material) or an owner chose (a
  profile) stays as the design's own unsaved item (its `origin` goes);
  an unused copy goes. The file and the design are one undo step: undo
  brings the file back.
