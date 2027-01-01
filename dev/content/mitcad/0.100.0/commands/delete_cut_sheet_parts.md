{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_cut_sheet_parts",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_cut_sheet_parts.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_cut_sheet_parts.json)

Cut sheets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_cut_sheet_parts.json)

## Native command JSON Schema

Deletes parts of a cut sheet. Its reference: model\_reference \{"command": "delete\_cut\_sheet\_parts"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_cut_sheet_parts" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The cut sheet: its id (D1) or name |  |
| ` parts ` | ` array ` of (` integer `) | Yes | The parts by their ids | minItems: ` 1 ` |


### Structure: ` parts `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_cut_sheet_parts",
    "drawing": "D1",
    "parts": [
      2,
      3
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes parts of a cut sheet. Its reference: model_reference {\"command\": \"delete_cut_sheet_parts\"}.",
  "examples": [
    {
      "cmd": "delete_cut_sheet_parts",
      "drawing": "D1",
      "parts": [
        2,
        3
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_cut_sheet_parts"
    },
    "drawing": {
      "description": "The cut sheet: its id (D1) or name",
      "type": "string"
    },
    "parts": {
      "description": "The parts by their ids",
      "items": {
        "type": "integer"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "parts"
  ],
  "title": "delete_cut_sheet_parts",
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

Cut sheets

| Command | Fields | Result |
|---|---|---|
| `delete_cut_sheet_parts` | `drawing`, `parts` (ids) | `deleted`; undo step `Delete component 3 of CutSheet1` or `Delete 2 components of CutSheet1` |
