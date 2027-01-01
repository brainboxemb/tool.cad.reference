{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_define_block",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_define_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_define_block.json)

2D drafting \> Blocks \> \`drafting\_define\_block\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_define_block.json)

## Native command JSON Schema

Defines a 2D drafting block (mitcad#4747) of entities of a drawing's model space or a sheet's paper space, in their draw order, with the base point its references are placed by; its attribute definitions (ATTDEF entities) become the values its references ask for. The entities become a reference of the new block (convert), stay (keep) or are removed (delete). One undo step. Result: drawing, block (its handle), reference (convert's). Its reference: model\_reference \{"command": "drafting\_define\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` base ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cmd ` | ` "drafting_define_block" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handles ` | ` array ` of (` string `) | Yes | The entities it is made of | minItems: ` 1 ` |
| ` name ` | ` string ` | Yes | The block's name: unique (any case), at most 255 letters, none of \< \> / \\ " : ; ? \* \| , = \` |  |
| ` description ` | ` string ` | No | The block's description |  |
| ` originals ` | ` string ` | No | What becomes of the entities; convert by default | enum: ` ["convert", "keep", "delete"] ` |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |


### Structure: ` base `

- ` Array item ` — ` number `

### Structure: ` handles `

- ` Array item ` — ` string `: An entity's handle, hexadecimal

### Upstream examples (not replay-verified)

```json
[
  {
    "base": [
      0,
      0
    ],
    "cmd": "drafting_define_block",
    "drawing": "D1",
    "handles": [
      "2A",
      "2B"
    ],
    "name": "Door",
    "originals": "convert"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Defines a 2D drafting block (mitcad#4747) of entities of a drawing's model space or a sheet's paper space, in their draw order, with the base point its references are placed by; its attribute definitions (ATTDEF entities) become the values its references ask for. The entities become a reference of the new block (convert), stay (keep) or are removed (delete). One undo step. Result: drawing, block (its handle), reference (convert's). Its reference: model_reference {\"command\": \"drafting_define_block\"}.",
  "examples": [
    {
      "base": [
        0,
        0
      ],
      "cmd": "drafting_define_block",
      "drawing": "D1",
      "handles": [
        "2A",
        "2B"
      ],
      "name": "Door",
      "originals": "convert"
    }
  ],
  "properties": {
    "base": {
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "drafting_define_block"
    },
    "description": {
      "description": "The block's description",
      "type": "string"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handles": {
      "description": "The entities it is made of",
      "items": {
        "description": "An entity's handle, hexadecimal",
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "name": {
      "description": "The block's name: unique (any case), at most 255 letters, none of < > / \\ \" : ; ? * | , = `",
      "type": "string"
    },
    "originals": {
      "description": "What becomes of the entities; convert by default",
      "enum": [
        "convert",
        "keep",
        "delete"
      ],
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "name",
    "base",
    "handles"
  ],
  "title": "drafting_define_block",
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

#### `drafting_define_block`

```json
{"cmd": "drafting_define_block", "drawing": "D1", "name": "Door",
 "base": [0, 0], "handles": ["2A", "2B"], "originals": "convert"}
```

- `drawing`; `sheet` (from 0): that sheet's paper space, left out the
  model space; `name`: unique in any case, at most 255 letters, none of
  `< > / \ " : ; ? * | , =` and the backquote, not starting with `*`;
  `base`: the point references are placed by; `handles`: the entities,
  taken in their draw order; `originals`: `convert` (the default: a
  reference of the new block at `base` where they were, with the
  attributes' defaults), `keep` (they stay, the block gets copies) or
  `delete`; `description`.
- Refused for entities on a locked layer unless they are kept.
- One undo step, `Define the block Door in Drawing1`. Answer: `drawing`,
  `block` (its handle), `reference` (`convert`'s; else null).
