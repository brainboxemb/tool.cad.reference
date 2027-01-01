{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_physical_decimals",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_physical_decimals.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_physical_decimals.json)

Properties \> Property value formats

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_physical_decimals.json)

## Native command JSON Schema

Sets how many decimals the design shows masses, areas and volumes with in Physical Properties and in drawing title blocks, rounded in the unit shown (1.2 kg with 2 decimals reads 1.20 kg). Saved with the design; values and calculations do not change, and a stored text such as a weighed mass is shown as written. One undo step that recomputes nothing. Result: decimals, thousands\_separator. Its reference: model\_reference \{"command": "set\_physical\_decimals"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_physical_decimals" ` | Yes |  |  |
| ` decimals ` | ` integer \| null ` | No | Decimals, or null (left out) for the automatic texts | minimum: ` 0 `; maximum: ` 6 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_physical_decimals",
    "decimals": 2
  },
  {
    "cmd": "set_physical_decimals",
    "decimals": null
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets how many decimals the design shows masses, areas and volumes with in Physical Properties and in drawing title blocks, rounded in the unit shown (1.2 kg with 2 decimals reads 1.20 kg). Saved with the design; values and calculations do not change, and a stored text such as a weighed mass is shown as written. One undo step that recomputes nothing. Result: decimals, thousands_separator. Its reference: model_reference {\"command\": \"set_physical_decimals\"}.",
  "examples": [
    {
      "cmd": "set_physical_decimals",
      "decimals": 2
    },
    {
      "cmd": "set_physical_decimals",
      "decimals": null
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_physical_decimals"
    },
    "decimals": {
      "description": "Decimals, or null (left out) for the automatic texts",
      "maximum": 6,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_physical_decimals",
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

Properties > Property value formats

| Command | Fields | Result |
|---|---|---|
| `set_physical_decimals` | `decimals`: 0 to 6, or `null` (left out) for the automatic texts | `{"decimals"}`; undo step `Physical Properties Precision` (nothing to recompute), none when nothing changes; more than 6 refused (`masses, areas and volumes are shown with 0 to 6 decimals, not 7`) |

### Properties > Values that refer to other values

- **The numbers.** A filled-in mass, area or volume, of a property or a
  computed value, takes the design's decimals of physical quantities
  (`set_physical_decimals`) as `format_value_with_decimals` gives it; an
  area or volume parameter too; another parameter as a title block shows
  it (an angle with `°`); a number with a drawing's decimal separator
  where the drawing has one, and a parameter's number grouped by three
  while the design's Thousands separator is on ([Property
  value formats](#property-value-formats)).
