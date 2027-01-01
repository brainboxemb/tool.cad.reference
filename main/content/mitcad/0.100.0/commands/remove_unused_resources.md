{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_unused_resources",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_unused_resources.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_unused_resources.json)

Optimize Design: unused resources

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_unused_resources.json)

## Native command JSON Schema

Removes items the design keeps that nothing in it uses, as the unused\_resources query lists them, in one undo step (Optimize Design) that recomputes nothing. Each item is checked again: one in use (other than by the items removed with it), an unknown kind or id, or no item at all is refused and nothing is removed. A material takes its hand-set purge volumes with it. Result: removed (kind, id) and bytes, what they added to the design file. Its reference: model\_reference \{"command": "remove\_unused\_resources"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_unused_resources" ` | Yes |  |  |
| ` items ` | ` array ` of (` object `) | Yes | The items to remove | minItems: ` 1 ` |


### Structure: ` items `

- ` Array item ` — ` object `
    - ` id ` — ` string ` (required in this object): The item's id as unused\_resources lists it (a parameter's or a table's name, a sketch block's number)
    - ` kind ` — ` string ` (required in this object): The item's kind; enum: ` ["library_texture", "appearance", "material", "print_profile", "sketch_block", "property_type", "cam_machine", "cam_post", "cam_holder", "table", "parameter"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_unused_resources",
    "items": [
      {
        "id": "oak_copy",
        "kind": "material"
      },
      {
        "id": "wood_walnut",
        "kind": "library_texture"
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes items the design keeps that nothing in it uses, as the unused_resources query lists them, in one undo step (Optimize Design) that recomputes nothing. Each item is checked again: one in use (other than by the items removed with it), an unknown kind or id, or no item at all is refused and nothing is removed. A material takes its hand-set purge volumes with it. Result: removed (kind, id) and bytes, what they added to the design file. Its reference: model_reference {\"command\": \"remove_unused_resources\"}.",
  "examples": [
    {
      "cmd": "remove_unused_resources",
      "items": [
        {
          "id": "oak_copy",
          "kind": "material"
        },
        {
          "id": "wood_walnut",
          "kind": "library_texture"
        }
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_unused_resources"
    },
    "items": {
      "description": "The items to remove",
      "items": {
        "additionalProperties": false,
        "properties": {
          "id": {
            "description": "The item's id as unused_resources lists it (a parameter's or a table's name, a sketch block's number)",
            "type": "string"
          },
          "kind": {
            "description": "The item's kind",
            "enum": [
              "library_texture",
              "appearance",
              "material",
              "print_profile",
              "sketch_block",
              "property_type",
              "cam_machine",
              "cam_post",
              "cam_holder",
              "table",
              "parameter"
            ],
            "type": "string"
          }
        },
        "required": [
          "kind",
          "id"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "items"
  ],
  "title": "remove_unused_resources",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Optimize Design: unused resources

| Command | Fields | Result |
|---|---|---|
| `remove_unused_resources` | `items`: `{"kind", "id"}` as the query lists them | `removed` (`{"kind", "id"}` in the kinds' order) and `bytes`, what they added to the file as the query counts it for these items; one undo step `Optimize Design` that recomputes nothing |

### Sketch commands > Sketch blocks

- **Unused blocks:** a block without instances is among what
  `remove_unused_resources` removes ([its
  section](app-and-agents.md#optimize-design-unused-resources)).

## Library textures

- Embedding is no undo step: the set arrives in the background after the
  step that set the look. It goes into every state undo, redo and an open
  command can bring back, so undo never takes it away, and the design is
  modified until it is saved (also after an undo back to the state that
  was saved). Remove Unused Resources takes a set away as its own undo
  step ([`remove_unused_resources`](app-and-agents.md#optimize-design-unused-resources)).

## Optimize Design: unused resources

```json
{"cmd": "remove_unused_resources", "items": [{"kind": "material", "id": "oak_copy"},
                                              {"kind": "library_texture", "id": "wood_walnut"}]}
```
