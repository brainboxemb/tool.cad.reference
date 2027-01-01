{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_length_display",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_length_display.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_length_display.json)

Values \> Fractional inch display and input

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_length_display.json)

## Native command JSON Schema

Sets how the design shows lengths in sketch dimension values and Measure: decimals of its length unit (the default), fractional inches (122 1/2") or feet and fractional inches (10' 2 1/2"), rounded to 1/64 inch. Saved with the design; the length unit, stored lengths, expressions and values do not change. One undo step that recomputes nothing. Result: display. Its reference: model\_reference \{"command": "set\_length\_display"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_length_display" ` | Yes |  |  |
| ` display ` | ` string ` | Yes | How lengths are shown | enum: ` ["decimal", "fractional_inches", "feet_inches"] ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_length_display",
    "display": "fractional_inches"
  },
  {
    "cmd": "set_length_display",
    "display": "decimal"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets how the design shows lengths in sketch dimension values and Measure: decimals of its length unit (the default), fractional inches (122 1/2\") or feet and fractional inches (10' 2 1/2\"), rounded to 1/64 inch. Saved with the design; the length unit, stored lengths, expressions and values do not change. One undo step that recomputes nothing. Result: display. Its reference: model_reference {\"command\": \"set_length_display\"}.",
  "examples": [
    {
      "cmd": "set_length_display",
      "display": "fractional_inches"
    },
    {
      "cmd": "set_length_display",
      "display": "decimal"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_length_display"
    },
    "display": {
      "description": "How lengths are shown",
      "enum": [
        "decimal",
        "fractional_inches",
        "feet_inches"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "display"
  ],
  "title": "set_length_display",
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

Values > Fractional inch display and input

| Command | Fields | Result |
|---|---|---|
| `set_length_display` | `display`: `decimal`, `fractional_inches` or `feet_inches` | `{"display"}`; undo step `Length Display` (nothing to recompute), none when nothing changes; another name refused (`“eighths” is not a display of lengths: one of decimal, fractional_inches, feet_inches`) |

### Values > Fractional inch display and input

- An exported script sets it with `set_length_display` after
  `set_units`.
