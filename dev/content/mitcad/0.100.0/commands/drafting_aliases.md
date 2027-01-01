{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_aliases",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_aliases.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_aliases.json)

2D drafting \> The command line as a JSON command \> \`drafting\_aliases\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_aliases.json)

## Native command JSON Schema

Reads a drafting alias file (mitcad#4735) into the design's command line: a line \`alias, command\` each over the classic aliases; # starts a comment. Result: problems (each line it could not read, in words) and commands (id, name, aliases). Its reference: model\_reference \{"command": "drafting\_aliases"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_aliases" ` | Yes |  |  |
| ` text ` | ` string ` | Yes | The alias file's text |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_aliases",
    "text": "ln, line\n"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Reads a drafting alias file (mitcad#4735) into the design's command line: a line `alias, command` each over the classic aliases; # starts a comment. Result: problems (each line it could not read, in words) and commands (id, name, aliases). Its reference: model_reference {\"command\": \"drafting_aliases\"}.",
  "examples": [
    {
      "cmd": "drafting_aliases",
      "text": "ln, line\n"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_aliases"
    },
    "text": {
      "description": "The alias file's text",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "text"
  ],
  "title": "drafting_aliases",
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

#### `drafting_aliases`

```json
{"cmd": "drafting_aliases", "text": "ln, line\n"}
```

- Reads the user's alias file into the design's command line: the
  classic aliases again, then the file's over them (a line `alias,
  command` each, `;` or `#` comments). Changes nothing in the design (no
  undo step).
- Answer: `problems` (a line each the file could not give, in words) and
  `commands` as `drafting_commands` gives them.
