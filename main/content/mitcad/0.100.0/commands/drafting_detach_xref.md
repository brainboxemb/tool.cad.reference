{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_detach_xref",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_detach_xref.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_detach_xref.json)

2D drafting \> Dynamic blocks and external references \> \`drafting\_detach\_xref\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_detach_xref.json)

## Native command JSON Schema

Detaches an external reference of a drawing's 2D drafting (mitcad#4755), one undo step: its block, every reference of it in the spaces and the blocks, and the layers, styles and blocks its drawing brought that nothing else uses go. Result: drawing, xref (the block's handle), references (how many went). Its reference: model\_reference \{"command": "drafting\_detach\_xref"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_detach_xref" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` xref ` | ` string ` | Yes | The external reference, by name or handle |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_detach_xref",
    "drawing": "D1",
    "xref": "Site"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Detaches an external reference of a drawing's 2D drafting (mitcad#4755), one undo step: its block, every reference of it in the spaces and the blocks, and the layers, styles and blocks its drawing brought that nothing else uses go. Result: drawing, xref (the block's handle), references (how many went). Its reference: model_reference {\"command\": \"drafting_detach_xref\"}.",
  "examples": [
    {
      "cmd": "drafting_detach_xref",
      "drawing": "D1",
      "xref": "Site"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_detach_xref"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "xref": {
      "description": "The external reference, by name or handle",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "xref"
  ],
  "title": "drafting_detach_xref",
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

#### `drafting_detach_xref`

```json
{"cmd": "drafting_detach_xref", "drawing": "D1", "xref": "site"}
```

Takes the reference out: its block, every reference of it in the spaces
and the blocks, and the entries it brought that nothing else uses.
Answer: `drawing`, `xref`, `references` (how many went).
