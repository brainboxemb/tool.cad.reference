{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_audit",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_audit.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_audit.json)

2D drafting \> Purge, audit and overkill \> \`drafting\_audit\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_audit.json)

## Native command JSON Schema

Finds what is wrong in a drawing (entities on missing layers or with missing line types, styles or blocks, invalid geometry, blocks holding themselves, references to missing entities, constraints on them, missing layer 0 or current entries, a next handle in use) and fixes it as one undo step; fix false only reports. Result: drawing, count, fixed, found (per defect its count, name in words, handles, left unfixed), message. Its reference: model\_reference \{"command": "drafting\_audit"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_audit" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` fix ` | ` boolean ` | No | Whether to fix what is found; left out, true; false changes nothing |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_audit",
    "drawing": "D1",
    "fix": false
  },
  {
    "cmd": "drafting_audit",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Finds what is wrong in a drawing (entities on missing layers or with missing line types, styles or blocks, invalid geometry, blocks holding themselves, references to missing entities, constraints on them, missing layer 0 or current entries, a next handle in use) and fixes it as one undo step; fix false only reports. Result: drawing, count, fixed, found (per defect its count, name in words, handles, left unfixed), message. Its reference: model_reference {\"command\": \"drafting_audit\"}.",
  "examples": [
    {
      "cmd": "drafting_audit",
      "drawing": "D1",
      "fix": false
    },
    {
      "cmd": "drafting_audit",
      "drawing": "D1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_audit"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "fix": {
      "description": "Whether to fix what is found; left out, true; false changes nothing",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_audit",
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

#### `drafting_audit`

```json
{"cmd": "drafting_audit", "drawing": "D1", "fix": false}
```

- Finds what is wrong in the drawing and, with `fix` (true when left
  out), fixes it; `fix: false` changes nothing. What it finds, by its
  id in `found`, and how it fixes it:
  - `handle_seed`: the next handle already given out; moved past every
    handle;
  - `missing_layer_zero`: layer 0 made again;
  - `missing_current`: a current layer, text style or dimension style
    that does not exist; layer 0 and the `Standard` styles (made when
    missing) become current;
  - `self_holding_block`: blocks holding themselves, through others or
    directly; the references closing the circle are erased;
  - `invalid_geometry`: a coordinate that is no number, a negative
    radius, a polyline without vertices, a line through no direction, a
    reference scaled by zero; erased;
  - `missing_block`, `missing_image`: references to a block, images to
    a definition that does not exist; erased (a dimension's, table's or
    multileader's block dropped and drawn from its definition);
  - `missing_layer`: moved to layer 0; `missing_linetype`: by layer;
    `missing_text_style`, `missing_dim_style`: the current one;
    `missing_style` (multilines, multileaders, tables): the `Standard`
    one or the first, left when there is none;
  - `missing_entry_of_entry`: layers and styles naming an entry that does
    not exist; `Continuous`, the current text style, by layer, no block;
  - `missing_entity`: references to entities that do not exist (a
    group's members, a hatch's boundary objects, a leader's annotation);
    dropped; `lost_constraint`: constraints on them, deleted.
- Answer: `drawing`, `count`, `fixed`, `found` (per defect: `count`,
  `name` in words, as the command line's report shows it, `handles` of
  what has it, at most 100, `left` unfixed), `message` (`Audit found 2
  defects and fixed them.`). Undo label `Audit Drawing1`.
