{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "symbol.edit",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/symbol.edit.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/symbol.edit.json)

The Symbol Library

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/symbol.edit.json)

## Native command JSON Schema

Changes the name, group or search words of symbols in This Design or My Library; those left out stay. Result: symbols. Its reference: model\_reference \{"command": "symbol.edit"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "symbol.edit" ` | Yes |  |  |
| ` ids ` | ` array ` of (` string `) | Yes | The symbols' ids, as the symbols query lists them |  |
| ` library ` | ` string ` | Yes | This Design's library (design) or My Library (my) | enum: ` ["design", "my"] ` |
| ` group ` | ` string ` | No | Their group; / makes a subgroup; empty for none |  |
| ` name ` | ` string ` | No | A new name, of one symbol |  |
| ` words ` | ` string ` | No | Search words |  |


### Structure: ` ids `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "symbol.edit",
    "group": "Hydraulic/Pumps",
    "ids": [
      "a1b2"
    ],
    "library": "design"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes the name, group or search words of symbols in This Design or My Library; those left out stay. Result: symbols. Its reference: model_reference {\"command\": \"symbol.edit\"}.",
  "examples": [
    {
      "cmd": "symbol.edit",
      "group": "Hydraulic/Pumps",
      "ids": [
        "a1b2"
      ],
      "library": "design"
    }
  ],
  "properties": {
    "cmd": {
      "const": "symbol.edit"
    },
    "group": {
      "description": "Their group; / makes a subgroup; empty for none",
      "type": "string"
    },
    "ids": {
      "description": "The symbols' ids, as the symbols query lists them",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "library": {
      "description": "This Design's library (design) or My Library (my)",
      "enum": [
        "design",
        "my"
      ],
      "type": "string"
    },
    "name": {
      "description": "A new name, of one symbol",
      "type": "string"
    },
    "words": {
      "description": "Search words",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "library",
    "ids"
  ],
  "title": "symbol.edit",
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

The Symbol Library

| Command | Fields | Does |
|---|---|---|
| `symbol.edit` | `library`, `ids`, and `name` (of one symbol), `group`, `words` | Changes what is given, for every symbol listed |

## The Symbol Library

Results: `symbol.add` gives `library`, `id`, `version`, `name`, `group`,
`words`, `size`, `base`, `replaced` and `left_out`; `symbol.place` in a
drawing `drawing`, `handle`, `block`, `view_scale` (the scale of the view
beside it on a sheet, at which a True Size symbol is drawn) and `symbol`, in
a sketch the sketch edit's with `block`, `instance`, `left_out` and
`symbol`; `symbol.update` `updated` (false when it was up to date) and
`symbol`, in a sketch also `lost` (constraints and dimensions on geometry
the new form no longer has) and `left_out`; `symbol.edit` `symbols`;
`symbol.delete` `deleted`; `symbol.copy` and `symbol.import` `added`,
`replaced` and `skipped`; `symbol.export` `exported` and `path`.
