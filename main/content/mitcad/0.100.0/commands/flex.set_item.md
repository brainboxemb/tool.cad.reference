{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex.set_item",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/flex.set_item.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/flex.set_item.json)

Flex items \> Flex commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/flex.set_item.json)

## Native command JSON Schema

Sets what a Flex item is: the item written whole or a Flex type's copy (a built-in type by its id: the flex\_types query lists them), its section from a sketch, its own bend radii and its fixed length; give the fields that change. Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model\_reference \{"section": "Flex items"\} (Flex types). Its reference: model\_reference \{"command": "flex.set\_item"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "flex.set_item" ` | Yes |  |  |
| ` flex ` | ` string ` | Yes | The Flex item (the feature's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` bend_radius ` | ` number \| string \| null ` | No | The item's own bend radius in place of its type's: a number in mm or text read as an expression (a parameter's name); null takes it away |  |
| ` bend_radius_edge ` | ` number \| string \| null ` | No | The item's own bend radius over its edge (a section that is not round): a number in mm or text read as an expression (a parameter's name); null takes it away |  |
| ` fixed_length ` | ` number \| string \| null ` | No | The item's fixed length: its slack hangs toward gravity, or the flex query reports it: a number in mm or text read as an expression (a parameter's name); null takes it away |  |
| ` item ` | ` object ` | No | The whole item, as in the flex definition: name, section (\{"type": "round", "diameter"\}, \{"type": "rectangular", "width", "height", "corner\_radius"\} or \{"type": "outline", "loops"\}), wall, bend\_radius, bend\_radius\_edge, max\_twist, appearance, material, mass\_per\_length, origin; not with type |  |
| ` library ` | ` string ` | No | The library of type: built\_in when left out; user or project read a library's folder, which MCP refuses |  |
| ` profile ` | ` object \| null ` | No | A closed region of a sketch before the item as its section, \{"sketch": "F\<n\>", "region": "r\{...\}"\}; null: the item's own section again |  |
| ` project ` | ` string ` | No | The project's folder, for a type of the project's library |  |
| ` type ` | ` string ` | No | Instead of item: the id of a Flex type copied into the item (hose-10, cable-6, flat-cable-12, ...) |  |


### Structure: ` profile `

- ` region ` — ` string `
- ` sketch ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "flex.set_item",
    "flex": "F7",
    "type": "hose-10"
  },
  {
    "bend_radius": 40,
    "cmd": "flex.set_item",
    "fixed_length": "300 mm",
    "flex": "F7"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets what a Flex item is: the item written whole or a Flex type's copy (a built-in type by its id: the flex_types query lists them), its section from a sketch, its own bend radii and its fixed length; give the fields that change. Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model_reference {\"section\": \"Flex items\"} (Flex types). Its reference: model_reference {\"command\": \"flex.set_item\"}.",
  "examples": [
    {
      "cmd": "flex.set_item",
      "flex": "F7",
      "type": "hose-10"
    },
    {
      "bend_radius": 40,
      "cmd": "flex.set_item",
      "fixed_length": "300 mm",
      "flex": "F7"
    }
  ],
  "properties": {
    "bend_radius": {
      "description": "The item's own bend radius in place of its type's: a number in mm or text read as an expression (a parameter's name); null takes it away",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "bend_radius_edge": {
      "description": "The item's own bend radius over its edge (a section that is not round): a number in mm or text read as an expression (a parameter's name); null takes it away",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "cmd": {
      "const": "flex.set_item"
    },
    "fixed_length": {
      "description": "The item's fixed length: its slack hangs toward gravity, or the flex query reports it: a number in mm or text read as an expression (a parameter's name); null takes it away",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "flex": {
      "description": "The Flex item (the feature's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "item": {
      "description": "The whole item, as in the flex definition: name, section ({\"type\": \"round\", \"diameter\"}, {\"type\": \"rectangular\", \"width\", \"height\", \"corner_radius\"} or {\"type\": \"outline\", \"loops\"}), wall, bend_radius, bend_radius_edge, max_twist, appearance, material, mass_per_length, origin; not with type",
      "type": "object"
    },
    "library": {
      "description": "The library of type: built_in when left out; user or project read a library's folder, which MCP refuses",
      "type": "string"
    },
    "profile": {
      "additionalProperties": false,
      "description": "A closed region of a sketch before the item as its section, {\"sketch\": \"F<n>\", \"region\": \"r{...}\"}; null: the item's own section again",
      "properties": {
        "region": {
          "type": "string"
        },
        "sketch": {
          "type": "string"
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "project": {
      "description": "The project's folder, for a type of the project's library",
      "type": "string"
    },
    "type": {
      "description": "Instead of item: the id of a Flex type copied into the item (hose-10, cable-6, flat-cable-12, ...)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "flex"
  ],
  "title": "flex.set_item",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP refuses its library form: type with library (user or project) reads that library's folder; leave library out for a built-in type, or write the item whole.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Flex items > Flex commands and queries

| Command | Fields | Result |
|---|---|---|
| `flex.set_item` | `flex`, and what changes: `item` (the whole item, as in the definition) or `type` (the id of a [Flex type](#flex-types), copied into the item with its `origin`: a built-in one, or with `library` (`user`, `project`; `project` then the project's folder) one of that library; not both, `flex.set_item takes the item or a type's id, not both`), `profile` (`null`: the item's own section again), `bend_radius`, `bend_radius_edge`, `fixed_length` (values; `null` takes one away, left out leaves it) | no `node` in the answer. MCP refuses the `library` form (it reads a library's folder): a built-in type by its id, or the item written whole |
