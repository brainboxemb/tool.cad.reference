{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_design_instructions",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_design_instructions.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_design_instructions.json)

Project and Design Instructions

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_design_instructions.json)

## Native command JSON Schema

Sets the design's instructions for AI assistants (Markdown kept in the design file), or clears them with empty text. One undo step unless nothing changes. Text an agent writes is never shared with agents until the user reviews and approves it on this computer. Result: changed, empty, characters. Its reference: model\_reference \{"command": "set\_design\_instructions"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_design_instructions" ` | Yes |  |  |
| ` text ` | ` string \| null ` | No | The instructions as Markdown; empty or null clears them |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_design_instructions",
    "text": "- Keep a draft of at least 2 degrees."
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the design's instructions for AI assistants (Markdown kept in the design file), or clears them with empty text. One undo step unless nothing changes. Text an agent writes is never shared with agents until the user reviews and approves it on this computer. Result: changed, empty, characters. Its reference: model_reference {\"command\": \"set_design_instructions\"}.",
  "examples": [
    {
      "cmd": "set_design_instructions",
      "text": "- Keep a draft of at least 2 degrees."
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_design_instructions"
    },
    "text": {
      "description": "The instructions as Markdown; empty or null clears them",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_design_instructions",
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

Project and Design Instructions

| Command | Fields | Result |
|---|---|---|
| `set_design_instructions` | `text` (Markdown; empty or null clears them; line ends kept as `\n`, trailing blank lines dropped; at most 100,000 characters, no control characters but line ends and tabs) | `changed`, `empty`, `characters` (never the text); undo step `Design Instructions` (`Clear Design Instructions`) unless nothing changes; nothing is recomputed |
