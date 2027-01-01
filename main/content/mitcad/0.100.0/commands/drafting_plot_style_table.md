{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_plot_style_table",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_plot_style_table.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_plot_style_table.json)

2D drafting \> Plotting \> \`drafting\_plot\_style\_table\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_plot_style_table.json)

## Native command JSON Schema

Makes, edits or takes out a plot style table of a drawing (mitcad#5225), in one undo step: remove, then create, then edit of table (the one made when left out; MitCad's own monochrome.ctb or grayscale.ctb edited as the drawing's copy). A color-dependent table has a style for each of the 255 colors, none added, renamed or deleted; a named one has Normal first. What is wrong is refused in words and nothing changes. Result: drawing, loaded, removed, created, edited (the table with every style's properties), tables. Its reference: model\_reference \{"command": "drafting\_plot\_style\_table"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_plot_style_table" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` create ` | ` object ` | No | A new table: a color-dependent one's colors or a named one's Normal, each keeping the object's own |  |
| ` edit ` | ` object ` | No | What changes, in this order: its description, named styles deleted, renamed and added, then each style's properties |  |
| ` path ` | ` string ` | No | A .ctb or .stb file to load (refused by MCP) |  |
| ` remove ` | ` string ` | No | A table of the drawing's own taken out, by file name |  |
| ` save ` | ` string ` | No | A .ctb or .stb file the table is written to (refused by MCP) |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0) that plots with the table made (or loaded), in the same undo step; the result then has sheet, settings and warnings as drafting\_page\_setup's | minimum: ` 0 ` |
| ` table ` | ` string ` | No | The table edited, by file name |  |


### Structure: ` create `

- ` description ` — ` string `
- ` kind ` — ` string ` (required in this object): enum: ` ["color", "named"] `
- ` name ` — ` string ` (required in this object): Its file name; .ctb or .stb added

### Structure: ` edit `

- ` add ` — ` array ` of (` string `)
    - ` Array item ` — ` string `
- ` delete ` — ` array ` of (` string `)
    - ` Array item ` — ` string `
- ` description ` — ` string `
- ` rename ` — ` array ` of (` object `)
    - ` Array item ` — ` object `
        - ` from ` — ` string ` (required in this object)
        - ` to ` — ` string ` (required in this object)
- ` styles ` — ` array ` of (` object `)
    - ` Array item ` — ` object `
        - ` adaptive ` — ` boolean `: The line type's pattern fitted to each line
        - ` color ` — ` string `: "object" (the object's own) or #rrggbb
        - ` description ` — ` string `
        - ` dither ` — ` boolean `: Dithered
        - ` fill ` — ` string `: How filled areas are filled; enum: ` ["solid", "checkerboard", "crosshatch", "diamonds", "horizontal_bars", "slant_left", "slant_right", "square_dots", "vertical_bars", "object"] `
        - ` grayscale ` — ` boolean `: Plotted in gray
        - ` line_end ` — ` string `: How open lines end; enum: ` ["butt", "square", "round", "diamond", "object"] `
        - ` line_join ` — ` string `: How segments join; enum: ` ["miter", "bevel", "round", "diamond", "object"] `
        - ` linetype ` — ` integer \| string `: "object" or a fixed line type, 0 to 30
        - ` lineweight ` — ` number \| string `: "object" or millimeters, more than 0 and at most 10
        - ` pen ` — ` integer `: The plotter's pen, 0 automatic; minimum: ` 0 `; maximum: ` 32 `
        - ` screening ` — ` integer `: Percent of the color's ink; minimum: ` 0 `; maximum: ` 100 `
        - ` style ` — ` integer \| string ` (required in this object): The style: a named table's by name; a color-dependent table's by its color, 1 to 255, or its name (Color\_7)
        - ` virtual_pen ` — ` integer `: The virtual pen, 0 automatic; minimum: ` 0 `; maximum: ` 255 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_plot_style_table",
    "create": {
      "kind": "named",
      "name": "Office"
    },
    "drawing": "D1",
    "edit": {
      "add": [
        "Thick"
      ],
      "styles": [
        {
          "color": "#000000",
          "lineweight": 0.7,
          "style": "Thick"
        }
      ]
    }
  },
  {
    "cmd": "drafting_plot_style_table",
    "drawing": "D1",
    "edit": {
      "styles": [
        {
          "lineweight": 0.5,
          "screening": 50,
          "style": 1
        }
      ]
    },
    "table": "monochrome.ctb"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes, edits or takes out a plot style table of a drawing (mitcad#5225), in one undo step: remove, then create, then edit of table (the one made when left out; MitCad's own monochrome.ctb or grayscale.ctb edited as the drawing's copy). A color-dependent table has a style for each of the 255 colors, none added, renamed or deleted; a named one has Normal first. What is wrong is refused in words and nothing changes. Result: drawing, loaded, removed, created, edited (the table with every style's properties), tables. Its reference: model_reference {\"command\": \"drafting_plot_style_table\"}.",
  "examples": [
    {
      "cmd": "drafting_plot_style_table",
      "create": {
        "kind": "named",
        "name": "Office"
      },
      "drawing": "D1",
      "edit": {
        "add": [
          "Thick"
        ],
        "styles": [
          {
            "color": "#000000",
            "lineweight": 0.7,
            "style": "Thick"
          }
        ]
      }
    },
    {
      "cmd": "drafting_plot_style_table",
      "drawing": "D1",
      "edit": {
        "styles": [
          {
            "lineweight": 0.5,
            "screening": 50,
            "style": 1
          }
        ]
      },
      "table": "monochrome.ctb"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_plot_style_table"
    },
    "create": {
      "description": "A new table: a color-dependent one's colors or a named one's Normal, each keeping the object's own",
      "properties": {
        "description": {
          "type": "string"
        },
        "kind": {
          "enum": [
            "color",
            "named"
          ],
          "type": "string"
        },
        "name": {
          "description": "Its file name; .ctb or .stb added",
          "type": "string"
        }
      },
      "required": [
        "name",
        "kind"
      ],
      "type": "object"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "edit": {
      "description": "What changes, in this order: its description, named styles deleted, renamed and added, then each style's properties",
      "properties": {
        "add": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "delete": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "description": {
          "type": "string"
        },
        "rename": {
          "items": {
            "properties": {
              "from": {
                "type": "string"
              },
              "to": {
                "type": "string"
              }
            },
            "required": [
              "from",
              "to"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "styles": {
          "items": {
            "properties": {
              "adaptive": {
                "description": "The line type's pattern fitted to each line",
                "type": "boolean"
              },
              "color": {
                "description": "\"object\" (the object's own) or #rrggbb",
                "type": "string"
              },
              "description": {
                "type": "string"
              },
              "dither": {
                "description": "Dithered",
                "type": "boolean"
              },
              "fill": {
                "description": "How filled areas are filled",
                "enum": [
                  "solid",
                  "checkerboard",
                  "crosshatch",
                  "diamonds",
                  "horizontal_bars",
                  "slant_left",
                  "slant_right",
                  "square_dots",
                  "vertical_bars",
                  "object"
                ],
                "type": "string"
              },
              "grayscale": {
                "description": "Plotted in gray",
                "type": "boolean"
              },
              "line_end": {
                "description": "How open lines end",
                "enum": [
                  "butt",
                  "square",
                  "round",
                  "diamond",
                  "object"
                ],
                "type": "string"
              },
              "line_join": {
                "description": "How segments join",
                "enum": [
                  "miter",
                  "bevel",
                  "round",
                  "diamond",
                  "object"
                ],
                "type": "string"
              },
              "linetype": {
                "description": "\"object\" or a fixed line type, 0 to 30",
                "type": [
                  "integer",
                  "string"
                ]
              },
              "lineweight": {
                "description": "\"object\" or millimeters, more than 0 and at most 10",
                "type": [
                  "number",
                  "string"
                ]
              },
              "pen": {
                "description": "The plotter's pen, 0 automatic",
                "maximum": 32,
                "minimum": 0,
                "type": "integer"
              },
              "screening": {
                "description": "Percent of the color's ink",
                "maximum": 100,
                "minimum": 0,
                "type": "integer"
              },
              "style": {
                "description": "The style: a named table's by name; a color-dependent table's by its color, 1 to 255, or its name (Color_7)",
                "type": [
                  "integer",
                  "string"
                ]
              },
              "virtual_pen": {
                "description": "The virtual pen, 0 automatic",
                "maximum": 255,
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "style"
            ],
            "type": "object"
          },
          "type": "array"
        }
      },
      "type": "object"
    },
    "path": {
      "description": "A .ctb or .stb file to load (refused by MCP)",
      "type": "string"
    },
    "remove": {
      "description": "A table of the drawing's own taken out, by file name",
      "type": "string"
    },
    "save": {
      "description": "A .ctb or .stb file the table is written to (refused by MCP)",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0) that plots with the table made (or loaded), in the same undo step; the result then has sheet, settings and warnings as drafting_page_setup's",
      "minimum": 0,
      "type": "integer"
    },
    "table": {
      "description": "The table edited, by file name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_plot_style_table",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP refuses path (a table file read) and save (a table file written): files are the user's.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

#### `drafting_plot_style_table`

```json
{"cmd": "drafting_plot_style_table", "drawing": "D1", "path": "/plot styles/pens.ctb"}
```

- `path`: a `.ctb` or `.stb` file, compressed as written by other
  programs or as plain text, loaded into the drawing (a table of its
  file name is replaced); refused in words for a file that cannot be
  read as one. `remove`: a table of the drawing's own taken out, by file
  name. One undo step. Answer: `drawing`, `loaded` (`name`, `kind`:
  `color` or `named`, `description`, `styles`, `builtin`), `removed`,
  `tables` (as `drafting_plot_setup`).
