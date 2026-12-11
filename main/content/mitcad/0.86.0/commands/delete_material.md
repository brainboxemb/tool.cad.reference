{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "delete_material",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/delete_material.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/delete_material.json)

Materials

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/delete_material.json)

## Native command JSON Schema

Deletes the design's material (or, with library, that library's item). Result: bodies and components that named it (with library: path, kept, removed). Its reference: model\_reference \{"command": "delete\_material"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_material" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The material |  |
| ` library ` | ` string ` | No | user or project: that library's item is deleted | enum: ` ["user", "project"] ` |
| ` project ` | ` string ` | No | The project's folder, when the design is in one (the project library's place) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_material",
    "id": "custom1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes the design's material (or, with library, that library's item). Result: bodies and components that named it (with library: path, kept, removed). Its reference: model_reference {\"command\": \"delete_material\"}.",
  "examples": [
    {
      "cmd": "delete_material",
      "id": "custom1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_material"
    },
    "id": {
      "description": "The material",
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
  "title": "delete_material",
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

Materials

| Command | Fields | Result |
|---|---|---|
| `delete_material` | `id`; with `library` see *Items where they live* ([Print profiles](#print-profiles)) | `bodies` and `components` that named it: they use the built-in of the same id when the deleted one took its place, else none of their own; undo step `Delete Material Acme PETG` |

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

## Purge volumes

The design file keeps the pairs set by hand as `"purge_volumes": [{"from",
"to", "volume"}]`, left out when there are none. Deleting a design
material (`delete_material`, or a library's delete that removes an unused
copy) takes its pairs away in the same undo step, so that a new material
that gets its id (the first free `custom{n}`) starts computed; undo brings
them back with the material (mitcad#758). A design material that took a
built-in's place keeps them for the built-in of its id.
