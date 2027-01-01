{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "create_dataset_materials",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/create_dataset_materials.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/create_dataset_materials.json)

Material properties

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/create_dataset_materials.json)

## Native command JSON Schema

Adds a material of each of several entries of the bundled material dataset, one undo step; a name there already is skipped. Result: added, skipped. Its reference: model\_reference \{"command": "create\_dataset\_materials"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "create_dataset_materials" ` | Yes |  |  |
| ` entries ` | ` array ` of (` string `) | Yes | The entries' ids (wood/walnut, panel/plywood\_pine) | minItems: ` 1 ` |
| ` library ` | ` string ` | No | user or project: into that library; the design when left out | enum: ` ["user", "project"] ` |
| ` project ` | ` string ` | No | The project's folder, when the design is in one (the project library's place) |  |


### Structure: ` entries `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "create_dataset_materials",
    "entries": [
      "wood/walnut"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a material of each of several entries of the bundled material dataset, one undo step; a name there already is skipped. Result: added, skipped. Its reference: model_reference {\"command\": \"create_dataset_materials\"}.",
  "examples": [
    {
      "cmd": "create_dataset_materials",
      "entries": [
        "wood/walnut"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "create_dataset_materials"
    },
    "entries": {
      "description": "The entries' ids (wood/walnut, panel/plywood_pine)",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "library": {
      "description": "user or project: into that library; the design when left out",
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
    "entries"
  ],
  "title": "create_dataset_materials",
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

Material properties

| Command | Fields | Result |
|---|---|---|
| `create_dataset_materials` | `entries` (the dataset entries' ids, `wood/walnut`, `panel/plywood_pine`: one or more), `library` (`user` or `project`: into that library; the design when left out), `project` | `added` (the ids of the materials made, in the entries' order: each as `create_material` with that `dataset` makes it, its values, class, look and `reference`), `skipped` (the names of the entries not made because a material of that name, any case, is there already: the design's own or a built-in one it shows, or in a library its items or a built-in one; a second entry of the same name too); one undo step `Create Materials` (one made: `Create Material <name>`; none: no step), the library's files written in it; an entry the dataset lacks, or none, is refused and nothing is made |

## Material properties

- **A material from the dataset:** `create_material` with `dataset` (an
  entry's id, `aluminum/6061/t6`) makes a material of the entry's values,
  converted from the dataset's units, its class, an appearance of its
  kind and the entry as its `reference` (the dataset, material, grade and
  the data's revision); it is named as the entry (`Aluminum 6061, T6`,
  numbered when the name is taken) and is the user's own: a newer dataset
  never changes it. With `library` it is made there.
  `create_dataset_materials` makes several at once, skipping a name that
  is there already. Five common woods and panels are built in with the
  dataset's values ([Built-in materials](#built-in-materials)).
