{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "symbol.copy",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/symbol.copy.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/symbol.copy.json)

The Symbol Library

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/symbol.copy.json)

## Native command JSON Schema

Copies symbols from a library into This Design or My Library. Result: added, replaced, skipped. Its reference: model\_reference \{"command": "symbol.copy"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "symbol.copy" ` | Yes |  |  |
| ` from ` | ` string ` | Yes | This Design's library (design), My Library (my) or MitCad's (mitcad) | enum: ` ["design", "my", "mitcad"] ` |
| ` ids ` | ` array ` of (` string `) | Yes | The symbols' ids, as the symbols query lists them |  |
| ` to ` | ` string ` | Yes | This Design's library (design) or My Library (my) | enum: ` ["design", "my"] ` |
| ` clash ` | ` string ` | No | What becomes of a symbol whose name the library has: refused (the default), it replaces the library's, it gets a free name, or it is left out | enum: ` ["refuse", "replace", "keep_both", "skip"] ` |


### Structure: ` ids `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "symbol.copy",
    "from": "design",
    "ids": [
      "a1b2"
    ],
    "to": "my"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copies symbols from a library into This Design or My Library. Result: added, replaced, skipped. Its reference: model_reference {\"command\": \"symbol.copy\"}.",
  "examples": [
    {
      "cmd": "symbol.copy",
      "from": "design",
      "ids": [
        "a1b2"
      ],
      "to": "my"
    }
  ],
  "properties": {
    "clash": {
      "description": "What becomes of a symbol whose name the library has: refused (the default), it replaces the library's, it gets a free name, or it is left out",
      "enum": [
        "refuse",
        "replace",
        "keep_both",
        "skip"
      ],
      "type": "string"
    },
    "cmd": {
      "const": "symbol.copy"
    },
    "from": {
      "description": "This Design's library (design), My Library (my) or MitCad's (mitcad)",
      "enum": [
        "design",
        "my",
        "mitcad"
      ],
      "type": "string"
    },
    "ids": {
      "description": "The symbols' ids, as the symbols query lists them",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "to": {
      "description": "This Design's library (design) or My Library (my)",
      "enum": [
        "design",
        "my"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "from",
    "ids",
    "to"
  ],
  "title": "symbol.copy",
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
| `symbol.copy` | `from`, `ids`, `to`, `clash` | Copies them into This Design or My Library |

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
