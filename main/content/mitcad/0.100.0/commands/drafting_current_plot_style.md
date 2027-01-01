{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_current_plot_style",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_current_plot_style.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_current_plot_style.json)

2D drafting \> Plot style tables and named plot styles \> \`drafting\_current\_plot\_style\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_current_plot_style.json)

## Native command JSON Schema

Sets the plot style new objects of a drawing of named plot styles take (mitcad#5225, CPLOTSTYLE), in one undo step: ByLayer, ByBlock or a named style (added to the drawing's names when it lacks it). Refused in a color-dependent drawing. Result: drawing, style. Its reference: model\_reference \{"command": "drafting\_current\_plot\_style"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_current_plot_style" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` style ` | ` string ` | Yes | ByLayer, ByBlock or a style of the sheet's named table |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_current_plot_style",
    "drawing": "D1",
    "style": "Thick"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the plot style new objects of a drawing of named plot styles take (mitcad#5225, CPLOTSTYLE), in one undo step: ByLayer, ByBlock or a named style (added to the drawing's names when it lacks it). Refused in a color-dependent drawing. Result: drawing, style. Its reference: model_reference {\"command\": \"drafting_current_plot_style\"}.",
  "examples": [
    {
      "cmd": "drafting_current_plot_style",
      "drawing": "D1",
      "style": "Thick"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_current_plot_style"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "style": {
      "description": "ByLayer, ByBlock or a style of the sheet's named table",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "style"
  ],
  "title": "drafting_current_plot_style",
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

#### `drafting_current_plot_style`

```json
{"cmd": "drafting_current_plot_style", "drawing": "D1", "style": "Thick"}
```

- `style`: `ByLayer`, `ByBlock` or a named style (added to the drawing's
  names when it lacks it), the style new entities take. Refused in a
  color-dependent drawing. One undo step. Answer: `drawing`, `style`.


## 2D drafting: defaults of new entities

The drawing panel's Model tab shows, with nothing selected, the
properties new entities take, each editable. They are the drawing's
variables, as the command line's Variable (`setvar`, above) reads and
checks them; four join them:

- **`CPLOTSTYLE`**: in a drawing of named plot styles `ByLayer`,
  `ByBlock` or a named plot style (as `drafting_current_plot_style` sets
  it); `ByColor` in one that plots by color, where it is refused.
