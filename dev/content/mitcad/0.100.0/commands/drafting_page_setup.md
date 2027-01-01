{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_page_setup",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_page_setup.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_page_setup.json)

2D drafting \> Plotting \> \`drafting\_page\_setup\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_page_setup.json)

## Native command JSON Schema

Sets how a sheet of a drawing plots in Export Drawing's PDF and SVG and in printing (mitcad#4749), in one undo step: the defaults back first (reset), then a page setup of the drawing's file (from), then the fields given. Result: drawing, sheet, settings (style\_table, plot\_styles, lineweights, scale\_lineweights, paper, fit, quarter\_turns, page\_setup), warnings. Its reference: model\_reference \{"command": "drafting\_page\_setup"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_page_setup" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` sheet ` | ` integer ` | Yes | The sheet (from 0) | minimum: ` 0 ` |
| ` display_plot_styles ` | ` boolean ` | No | The sheet shown on the screen as it plots, with its plot style table (mitcad#5225) |  |
| ` fit ` | ` boolean ` | No | Scaled to fit the paper; off: at 1:1, centered |  |
| ` from ` | ` string ` | No | A page setup of the drawing's file, by name (the drafting\_plot\_setup query lists them) |  |
| ` lineweights ` | ` boolean ` | No | Plot the objects' line weights; off: every line the thinnest |  |
| ` orientation ` | ` string ` | No | A named paper's orientation (landscape by default) | enum: ` ["landscape", "portrait"] ` |
| ` paper ` | ` string ` \| ` object ` | No | The paper: a named size, or \{"width", "height"\} in mm |  |
| ` plot_styles ` | ` boolean ` | No | Plot with the plot style table's colors and line weights |  |
| ` quarter_turns ` | ` integer ` | No | Quarter turns counterclockwise on the paper | minimum: ` 0 `; maximum: ` 3 ` |
| ` reset ` | ` boolean ` | No | The defaults back first: no plot style table, line weights plotted, a paper of the sheet's size at 1:1 |  |
| ` scale_lineweights ` | ` boolean ` | No | Scale line weights with a plot fitted to its paper |  |
| ` style_table ` | ` string ` | No | A plot style table by file name (monochrome.ctb, grayscale.ctb or one loaded into the drawing); empty for none |  |


### Structure: ` paper `

- ` oneOf 1 ` — ` string `: enum: ` ["A4", "A3", "A2", "A1", "A0", "ANSI_A", "ANSI_B", "ANSI_C", "ANSI_D", "ANSI_E"] `
- ` oneOf 2 ` — ` object `
    - ` height ` — ` number ` (required in this object)
    - ` width ` — ` number ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_page_setup",
    "drawing": "D1",
    "sheet": 0,
    "style_table": "monochrome.ctb"
  },
  {
    "cmd": "drafting_page_setup",
    "drawing": "D1",
    "fit": true,
    "orientation": "portrait",
    "paper": "A4",
    "quarter_turns": 1,
    "sheet": 0
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets how a sheet of a drawing plots in Export Drawing's PDF and SVG and in printing (mitcad#4749), in one undo step: the defaults back first (reset), then a page setup of the drawing's file (from), then the fields given. Result: drawing, sheet, settings (style_table, plot_styles, lineweights, scale_lineweights, paper, fit, quarter_turns, page_setup), warnings. Its reference: model_reference {\"command\": \"drafting_page_setup\"}.",
  "examples": [
    {
      "cmd": "drafting_page_setup",
      "drawing": "D1",
      "sheet": 0,
      "style_table": "monochrome.ctb"
    },
    {
      "cmd": "drafting_page_setup",
      "drawing": "D1",
      "fit": true,
      "orientation": "portrait",
      "paper": "A4",
      "quarter_turns": 1,
      "sheet": 0
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_page_setup"
    },
    "display_plot_styles": {
      "description": "The sheet shown on the screen as it plots, with its plot style table (mitcad#5225)",
      "type": "boolean"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "fit": {
      "description": "Scaled to fit the paper; off: at 1:1, centered",
      "type": "boolean"
    },
    "from": {
      "description": "A page setup of the drawing's file, by name (the drafting_plot_setup query lists them)",
      "type": "string"
    },
    "lineweights": {
      "description": "Plot the objects' line weights; off: every line the thinnest",
      "type": "boolean"
    },
    "orientation": {
      "description": "A named paper's orientation (landscape by default)",
      "enum": [
        "landscape",
        "portrait"
      ],
      "type": "string"
    },
    "paper": {
      "description": "The paper: a named size, or {\"width\", \"height\"} in mm",
      "oneOf": [
        {
          "enum": [
            "A4",
            "A3",
            "A2",
            "A1",
            "A0",
            "ANSI_A",
            "ANSI_B",
            "ANSI_C",
            "ANSI_D",
            "ANSI_E"
          ],
          "type": "string"
        },
        {
          "properties": {
            "height": {
              "type": "number"
            },
            "width": {
              "type": "number"
            }
          },
          "required": [
            "width",
            "height"
          ],
          "type": "object"
        }
      ]
    },
    "plot_styles": {
      "description": "Plot with the plot style table's colors and line weights",
      "type": "boolean"
    },
    "quarter_turns": {
      "description": "Quarter turns counterclockwise on the paper",
      "maximum": 3,
      "minimum": 0,
      "type": "integer"
    },
    "reset": {
      "description": "The defaults back first: no plot style table, line weights plotted, a paper of the sheet's size at 1:1",
      "type": "boolean"
    },
    "scale_lineweights": {
      "description": "Scale line weights with a plot fitted to its paper",
      "type": "boolean"
    },
    "sheet": {
      "description": "The sheet (from 0)",
      "minimum": 0,
      "type": "integer"
    },
    "style_table": {
      "description": "A plot style table by file name (monochrome.ctb, grayscale.ctb or one loaded into the drawing); empty for none",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "sheet"
  ],
  "title": "drafting_page_setup",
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

#### `drafting_page_setup`

```json
{"cmd": "drafting_page_setup", "drawing": "D1", "sheet": 0, "style_table": "monochrome.ctb",
 "paper": "A4", "orientation": "portrait", "fit": true, "quarter_turns": 1}
```

- In order: `reset` puts the defaults back (no table, line weights
  plotted, the sheet's size at 1:1); `from` takes a page setup of the
  drawing's file by name (case aside); then the fields given:
  `style_table` (empty for none; refused for a table the drawing lacks:
  load it first), `plot_styles`, `lineweights`, `scale_lineweights`,
  `paper` (a named size or `{"width", "height"}` in millimeters, as
  `add_drawing`'s `size`; `orientation`, landscape by default, for a
  named one), `fit`, `quarter_turns`. One undo step.
- A table whose kind does not fit the drawing's plot style mode is a
  warning in words.
- Answer: `drawing`, `sheet`, `settings` (`style_table`, `plot_styles`,
  `lineweights`, `scale_lineweights`, `paper` with `name`, `width` and
  `height` or null, `fit`, `quarter_turns`, `page_setup`: the page setup
  it was taken from), `warnings`.


#### 2D drafting > Plotting > `drafting_plot_setup`

- `sheet` (from 0): that sheet, else every sheet. Answer: `drawing`,
  `sheets` (each `sheet`, `settings` as `drafting_page_setup` answers
  them, `page`: the paper's `width` and `height` and the `scale` the
  sheet is plotted at), `page_setups` (the file's: `name`, `source`:
  `named` or `layout`, `device`, `paper`, `margins`, `style_table`,
  `plot_styles`, `lineweights`, `scale_lineweights`, `fit`,
  `quarter_turns`), `tables` (the drawing's own, then MitCad's), and
  `color_dependent` (the drawing's plot style mode).
