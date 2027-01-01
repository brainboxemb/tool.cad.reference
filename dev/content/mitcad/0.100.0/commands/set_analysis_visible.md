{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_analysis_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_analysis_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_analysis_visible.json)

Analyses

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_analysis_visible.json)

## Native command JSON Schema

Shows an analysis (hiding the others) or hides it; an interference check, a tolerance stack or a manufacturing check is never shown. Its reference: model\_reference \{"command": "set\_analysis\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_analysis_visible" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The analysis by its name | minLength: ` 1 ` |
| ` visible ` | ` boolean ` | Yes | Shown or hidden |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_analysis_visible",
    "name": "Section1",
    "visible": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Shows an analysis (hiding the others) or hides it; an interference check, a tolerance stack or a manufacturing check is never shown. Its reference: model_reference {\"command\": \"set_analysis_visible\"}.",
  "examples": [
    {
      "cmd": "set_analysis_visible",
      "name": "Section1",
      "visible": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_analysis_visible"
    },
    "name": {
      "description": "The analysis by its name",
      "minLength": 1,
      "type": "string"
    },
    "visible": {
      "description": "Shown or hidden",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "name",
    "visible"
  ],
  "title": "set_analysis_visible",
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

Analyses

| Command | Fields | Result |
|---|---|---|
| `set_analysis_visible` | `name`, `visible` | undo step `Show Section1` / `Hide Section1` unless nothing changes; showing hides the others. Showing an interference check or a tolerance stack is refused in words, hiding it changes nothing |

### Interference > Kept interference checks

It is not drawn in the view (`AnalysisDef::is_drawn`): `add_analysis`
keeps it not shown and leaves the shown analysis shown, `edit_analysis`
with `"visible": true` and `set_analysis_visible` showing it are refused
in words ("an interference check is not shown in the view: open it to run
it"), hiding it changes nothing. Its file form always has
`"visible": false`; a file that leaves `visible` out loads it not shown,
and a shown section after it stays shown. A body picked at an occurrence
is stored as `{"body", "occurrence"}` (ids), a plain body as its uid.

### Interference checks > Interference checks kept as analyses

- **Not drawn.** It is not drawn in the view (`AnalysisDef::is_drawn`):
  `add_analysis` keeps it not shown and leaves the shown analysis shown;
  `edit_analysis` with `"visible": true` and `set_analysis_visible`
  showing it are refused in words (`an interference check is not shown in
  the view: open it to run it`); hiding it changes nothing. Its file form
  always has `"visible": false`; a file that leaves `visible` out loads
  it not shown, and a shown section after it stays shown.
