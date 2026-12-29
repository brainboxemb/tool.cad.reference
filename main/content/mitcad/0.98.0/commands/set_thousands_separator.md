{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "set_thousands_separator",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/set_thousands_separator.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/set_thousands_separator.json)

Properties \> Property value formats

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/set_thousands_separator.json)

## Native command JSON Schema

Turns the design's thousands separator of property values on or off (mitcad#4791): numbers and quantities of 1000 and more are shown with their digits grouped by three (1,234.500 kg; 1.234,500 kg on a drawing with a decimal comma) in Property Sets, title blocks, references and bills of materials. Values being edited and CSV exports stay ungrouped. Saved with the design; one undo step that recomputes nothing, none when nothing changes. Result: decimals, thousands\_separator. Its reference: model\_reference \{"command": "set\_thousands\_separator"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_thousands_separator" ` | Yes |  |  |
| ` on ` | ` boolean ` | Yes | true: grouped; false: as before |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_thousands_separator",
    "on": true
  },
  {
    "cmd": "set_thousands_separator",
    "on": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turns the design's thousands separator of property values on or off (mitcad#4791): numbers and quantities of 1000 and more are shown with their digits grouped by three (1,234.500 kg; 1.234,500 kg on a drawing with a decimal comma) in Property Sets, title blocks, references and bills of materials. Values being edited and CSV exports stay ungrouped. Saved with the design; one undo step that recomputes nothing, none when nothing changes. Result: decimals, thousands_separator. Its reference: model_reference {\"command\": \"set_thousands_separator\"}.",
  "examples": [
    {
      "cmd": "set_thousands_separator",
      "on": true
    },
    {
      "cmd": "set_thousands_separator",
      "on": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_thousands_separator"
    },
    "on": {
      "description": "true: grouped; false: as before",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "on"
  ],
  "title": "set_thousands_separator",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Properties > Property value formats

| Command | Fields | Result |
|---|---|---|
| `set_thousands_separator` | `on`: `true` or `false` | `{"decimals", "thousands_separator"}` as the `physical_decimals` query; undo step `Thousands Separator` (nothing to recompute), none when nothing changes |

### Properties > Property value formats

Code: `core/model/src/document/physical_decimals.rs`
(`set_thousands_separator`, `ValueStyle`, `value_text`),
`core/model-api/src/physical_decimals.rs`; `Property::decimals`,
`takes_own_decimals`, `shown_decimals`, `format_value_fixed`,
`group_thousands`, `check_own_decimals` in
`core/model-base/src/properties.rs`; `set_property`, `shown_text`,
`component_property_text_plain` and `owner_property_text_plain` in
`core/model/src/document/properties.rs`;
`core/model-api/src/properties.rs`, `core/model-api/src/libraries.rs`.
Tests: `core/model-tests/drawing/src/physical_decimals_tests.rs` (the
command, its query, undo, the file, the `properties` answer, the title
block's worked-out and stored mass, a weighed note, a computed volume
field, the exported sheet; area and volume parameters in a title field
beside lengths, a parts list's Mass column, both exported),
`core/model-base/src/properties.rs` (`physical_decimals_tests`, and
`own_decimals_4791_tests`),
`core/model-tests/drawing/src/property_formats_4791_tests.rs`; the Linux
UI test `ui-property-formats`
(`tools/ui-scripts/property-formats.mitcad-ui`). The window:
[app/COMMANDS.md](../../../../app/COMMANDS-3.md#decimals-of-physical-properties-mitcad3189).
