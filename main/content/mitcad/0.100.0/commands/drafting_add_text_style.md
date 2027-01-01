{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_add_text_style",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_add_text_style.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_add_text_style.json)

2D drafting \> Texts, multileaders, tables and text styles \> \`drafting\_add\_text\_style\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_add_text_style.json)

## Native command JSON Schema

Adds a text style to a drawing's 2D drafting (mitcad#4744) as Standard is: the sheets' font, each text's own height, width factor 1, upright, in one undo step. A name is refused when empty, with one of \< \> / \\ " : ; ? \* \| , = \` or another style's (without case). Result: drawing, style (its handle), name. Its reference: model\_reference \{"command": "drafting\_add\_text\_style"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_add_text_style" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` current ` | ` boolean ` | No | Make it the current text style, the one new texts are written in |  |
| ` name ` | ` string ` | No | Its name; left out, the next free StyleN |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_add_text_style",
    "current": true,
    "drawing": "D1",
    "name": "Notes"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a text style to a drawing's 2D drafting (mitcad#4744) as Standard is: the sheets' font, each text's own height, width factor 1, upright, in one undo step. A name is refused when empty, with one of < > / \\ \" : ; ? * | , = ` or another style's (without case). Result: drawing, style (its handle), name. Its reference: model_reference {\"command\": \"drafting_add_text_style\"}.",
  "examples": [
    {
      "cmd": "drafting_add_text_style",
      "current": true,
      "drawing": "D1",
      "name": "Notes"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_add_text_style"
    },
    "current": {
      "description": "Make it the current text style, the one new texts are written in",
      "type": "boolean"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "name": {
      "description": "Its name; left out, the next free StyleN",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_add_text_style",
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

#### `drafting_add_text_style`

```json
{"cmd": "drafting_add_text_style", "drawing": "D1", "name": "Notes", "current": true}
```

- `name` left out: the next free `StyleN`; refused when empty, with one
  of `<>/\":;?*|,=` and a backquote, or another style's (without case).
  A new style is as `Standard` is.
- One undo step, `Add text style Notes to Drawing1`. Answer: `drawing`,
  `style` (its handle), `name`.
