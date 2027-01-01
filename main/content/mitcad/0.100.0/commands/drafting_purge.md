{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_purge",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_purge.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_purge.json)

2D drafting \> Purge, audit and overkill \> \`drafting\_purge\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_purge.json)

## Native command JSON Schema

Removes what nothing in a drawing uses, round after round (a block only an unused block held, then its layers and styles), as one undo step: layers, line types, text, dimension, multiline, multileader and table styles, blocks, empty groups; zero-length geometry and empty texts of the spaces only when asked. Never layer 0, Defpoints, Continuous, the Standard styles, current entries, external references, layers sheets' model space views freeze. Result: drawing, count, removed (by kind, each entry's handle and name). Its reference: model\_reference \{"command": "drafting\_purge"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_purge" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` kinds ` | ` array ` of (` enum `) | No | What to purge; left out, every named kind (not zero\_length or empty\_texts) |  |
| ` names ` | ` array ` of (` string `) | No | The names to purge, \* and ? wildcards in any case; left out, every name |  |


### Structure: ` kinds `

- ` Array item ` — ` enum `: enum: ` ["layers", "linetypes", "text_styles", "dim_styles", "blocks", "mline_styles", "mleader_styles", "table_styles", "groups", "zero_length", "empty_texts"] `

### Structure: ` names `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_purge",
    "drawing": "D1"
  },
  {
    "cmd": "drafting_purge",
    "drawing": "D1",
    "kinds": [
      "layers"
    ],
    "names": [
      "Old*"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes what nothing in a drawing uses, round after round (a block only an unused block held, then its layers and styles), as one undo step: layers, line types, text, dimension, multiline, multileader and table styles, blocks, empty groups; zero-length geometry and empty texts of the spaces only when asked. Never layer 0, Defpoints, Continuous, the Standard styles, current entries, external references, layers sheets' model space views freeze. Result: drawing, count, removed (by kind, each entry's handle and name). Its reference: model_reference {\"command\": \"drafting_purge\"}.",
  "examples": [
    {
      "cmd": "drafting_purge",
      "drawing": "D1"
    },
    {
      "cmd": "drafting_purge",
      "drawing": "D1",
      "kinds": [
        "layers"
      ],
      "names": [
        "Old*"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_purge"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "kinds": {
      "description": "What to purge; left out, every named kind (not zero_length or empty_texts)",
      "items": {
        "enum": [
          "layers",
          "linetypes",
          "text_styles",
          "dim_styles",
          "blocks",
          "mline_styles",
          "mleader_styles",
          "table_styles",
          "groups",
          "zero_length",
          "empty_texts"
        ]
      },
      "type": "array"
    },
    "names": {
      "description": "The names to purge, * and ? wildcards in any case; left out, every name",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_purge",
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

#### `drafting_purge`

```json
{"cmd": "drafting_purge", "drawing": "D1", "kinds": ["layers", "blocks"], "names": ["Old*"]}
```

- Removes what nothing in the drawing uses, round after round until
  nothing more goes: a block only an unused block held goes, then the
  layers, line types and styles its entities used.
- `kinds` (optional): `layers`, `linetypes`, `text_styles`,
  `dim_styles`, `blocks`, `mline_styles`, `mleader_styles`,
  `table_styles`, `groups` (a group none of whose entities is left),
  `zero_length` (lines, polylines, circles, arcs, ellipses and splines
  without extent) and `empty_texts` (texts and multiline texts with
  nothing to show); the last two only from the spaces, never from
  blocks. Left out: every named kind, not the last two. An empty list is
  refused.
- `names` (optional): the names to purge, `*` and `?` wildcards, in any
  case; left out (or `*`): every name. Entities have no name: the names
  leave `zero_length` and `empty_texts` alone.
- An entry is used when an entity of a space or a block names it, when
  an entry that stays names it (a layer's line type, a style's text
  style or arrow block), when it is current, when data kept as the file
  has it points at it (objects and entities not read, other programs'
  extended data, header and dictionary variables) or when a sheet's
  model space view freezes the layer. A dimension style's child
  (`ISO-25$2`) goes and stays with its parent.
- Never purged: layer 0 and `Defpoints`, `Continuous`, `ByLayer` and
  `ByBlock`, the styles named `Standard`, the model and paper space
  blocks, external references, the block being edited.
- Constraints on the entities erased go with them. Answer: `drawing`,
  `count`, `removed` (by kind, each entry's `handle` and `name`; an
  entity's name is empty). Undo label `Purge Drawing1`.


#### 2D drafting > Purge, audit and overkill > `drafting_purgeable`

- What `drafting_purge` of every kind (zero-length geometry and empty
  texts too) would remove, the drawing left as it is: `drawing`,
  `count`, `removed` as above.
