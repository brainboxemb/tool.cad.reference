{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_plot_style_mode",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_plot_style_mode.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_plot_style_mode.json)

2D drafting \> Plot style tables and named plot styles \> \`drafting\_plot\_style\_mode\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_plot_style_mode.json)

## Native command JSON Schema

Converts a drawing's plot styles (mitcad#5225), in one undo step. To named: through a color-dependent table, whose colors become named styles (Color\_1 to Color\_255) in a named table of its name's stem (.stb) that the drawing gets; each layer and each object of a color of its own takes the style of its color, and the sheets plotting with a color-dependent table take the named one. To color: every named style dropped (by layer again), the sheets plotting with a named table take table (none when left out). Result: drawing, color\_dependent, table, layers, entities, sheets, tables. Its reference: model\_reference \{"command": "drafting\_plot\_style\_mode"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_plot_style_mode" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` mode ` | ` string ` | Yes | named or color (color-dependent) | enum: ` ["named", "color"] ` |
| ` table ` | ` string ` | No | A color-dependent table (.ctb) by file name: to named, the one whose colors become the styles; to color, the one the sheets take |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_plot_style_mode",
    "drawing": "D1",
    "mode": "named",
    "table": "monochrome.ctb"
  },
  {
    "cmd": "drafting_plot_style_mode",
    "drawing": "D1",
    "mode": "color"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Converts a drawing's plot styles (mitcad#5225), in one undo step. To named: through a color-dependent table, whose colors become named styles (Color_1 to Color_255) in a named table of its name's stem (.stb) that the drawing gets; each layer and each object of a color of its own takes the style of its color, and the sheets plotting with a color-dependent table take the named one. To color: every named style dropped (by layer again), the sheets plotting with a named table take table (none when left out). Result: drawing, color_dependent, table, layers, entities, sheets, tables. Its reference: model_reference {\"command\": \"drafting_plot_style_mode\"}.",
  "examples": [
    {
      "cmd": "drafting_plot_style_mode",
      "drawing": "D1",
      "mode": "named",
      "table": "monochrome.ctb"
    },
    {
      "cmd": "drafting_plot_style_mode",
      "drawing": "D1",
      "mode": "color"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_plot_style_mode"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "mode": {
      "description": "named or color (color-dependent)",
      "enum": [
        "named",
        "color"
      ],
      "type": "string"
    },
    "table": {
      "description": "A color-dependent table (.ctb) by file name: to named, the one whose colors become the styles; to color, the one the sheets take",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "mode"
  ],
  "title": "drafting_plot_style_mode",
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

#### `drafting_plot_style_mode`

```json
{"cmd": "drafting_plot_style_mode", "drawing": "D1", "mode": "named", "table": "monochrome.ctb"}
```

- `mode` `named`: through the color-dependent table `table` (required),
  whose colors become named styles in a named table of its name's stem
  (`monochrome.stb`) that the drawing gets; each layer and each entity
  of a color of its own (a true color by its nearest index) takes the
  style of its color, and the sheets plotting with a color-dependent
  table take the named one.
- `mode` `color`: every layer's and entity's named style dropped (by
  layer again), the current plot style by layer, and the sheets
  plotting with a named table take `table` (a `.ctb`; none when left
  out).
- Refused, in words, for a drawing in the mode already. One undo step.
  Answer: `drawing`, `color_dependent`, `table` (the named table made),
  `layers`, `entities`, `sheets` (how many changed), `tables`.
