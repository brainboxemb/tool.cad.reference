{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_material",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_material.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_material.json)

Materials

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_material.json)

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
| `delete_material` | `id`; `library`, `project` (that library's item file) | `bodies` and `components` that named it: they use the built-in of the same id when the deleted one took its place, else none of their own; its hand-set purge volumes go with it ([Purge volumes](printing.md#purge-volumes)); undo step `Delete Material Acme PETG`. With `library`: `path` (removed), `kept` (the design's copies that stay, its own unsaved items from then on: those bodies or components use), `removed` (unused copies taken out); one undo step with the file |

## Purge volumes

The design file keeps the pairs set by hand as `"purge_volumes": [{"from",
"to", "volume"}]`, left out when there are none. Deleting a design
material (`delete_material`, or a library's delete that removes an unused
copy) takes its pairs away in the same undo step, so that a new material
that gets its id (the first free `custom{n}`) starts computed; undo brings
them back with the material. A design material that took a
built-in's place keeps them for the built-in of its id.

## Optimize Design: unused resources

- A material takes its hand-set purge volumes with it, as
  `delete_material` does (a copy of a built-in material leaves the
  built-in one in its place). A library look's set goes as
  `embed_library_texture` with null takes it away, but as this undo step.
  Parameters go after those that refer to them, tables after the
  parameters that read them.

- The single-item deletes (`delete_appearance`, `delete_material`,
  `delete_print_profile`, `remove_sketch_block`, `remove_property_type`,
  `cam_machine_delete`, `cam_my_post_delete`, `delete_parameter`,
  `delete_table`) keep their own refusals.
