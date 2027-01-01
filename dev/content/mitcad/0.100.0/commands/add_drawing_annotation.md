{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_drawing_annotation",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_drawing_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_drawing_annotation.json)

Drawing annotations' commands and queries \> \`add\_drawing\_annotation\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_drawing_annotation.json)

## Native command JSON Schema

Adds an annotation on a view (a dimension, center mark, datum, frame, finish, table, balloon, ...), a text note on a sheet (type text without view), a surface finish symbol of the sheet (type finish without view, with sheet and at), or a line, arc or text drawn on the sheet or in a view. Result: the annotation's id (ids for a series). Its reference: model\_reference \{"command": "add\_drawing\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_drawing_annotation" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` type ` | ` string ` | Yes | Its type: linear, angle, radius, diameter, ordinate, center\_mark, centerline, note, datum, frame, finish, hole\_table, parts\_list, balloon, center\_pattern, edge\_extension, hole\_callout, weld, bend\_table, edge\_break, dimension (its picks choose the type), text, line, arc, hatch (a closed area of a view), custom\_table (a table filled by hand on a sheet), parameter\_table (a table of the design's parameters on a sheet) or notebook\_page (a page of the Notebook on a sheet) |  |
| ` along ` | ` string ` | No | A linear dimension's direction; parallel\_to\_edge and perpendicular\_to\_edge measure the picks' distance projected along or square to the straight edge given as reference (an ordinate takes horizontal or vertical only) | enum: ` ["horizontal", "vertical", "aligned", "parallel_to_edge", "perpendicular_to_edge"] ` |
| ` angle ` | ` integer ` | No | A hatch's angle, degrees (45 when left out) | enum: ` [45, 135] ` |
| ` angular_spacing ` | ` boolean ` | No | On that line, how the holes are spaced: EQSP all the way round, else the angle between neighbors | default: ` false ` |
| ` at ` | ` array ` of (` number `) | No | Where its dimension line or text goes; a text note's place: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` balloons ` | ` boolean ` | No | A parts list's balloons, one on each row's bodies the view shows | default: ` false ` |
| ` color ` | ` string \| null ` | No | Its own color; null: Auto, the sheet's ink. Left out: a dimension takes the drawing's dimension\_color, anything else is Auto. A line, an arc, a hatch or a text drawn in a view takes none | enum: ` ["red", "yellow", "green", "cyan", "blue", "magenta", "gray", null] ` |
| ` custom_table ` | ` object ` | No | With type custom\_table (on a sheet, at its upper left corner): its columns (width mm, align), rows (height mm) and cells (text, align, style); 2 x 2 empty cells, 40 mm by 8 mm, when left out (model\_reference \{"section": "Text styles and custom tables on drawings"\}) |  |
| ` edge_break ` | ` object ` | No | An edge break symbol's type of edge (passing, undercut, either) and signed limits in the drawing's length unit (ISO 13715); an undercut's sign alone when left out (model\_reference \{"section": "Edge break symbols on drawing views"\}) |  |
| ` finish ` | ` object ` | No | A surface finish symbol (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` format ` | ` object ` | No | Its value's format: prefix, decimals, own text, fit (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` frame ` | ` object ` | No | A feature control frame (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` height ` | ` number ` | No | Its letters' height, mm |  |
| ` hide_end ` | ` string ` | No | One end hidden, its arrow and extension line: a linear's, a diameter's or a radius's seen from the side, by the picks' order (a radius: the center's end first; a diameter seen end on: the end away from its value first); the line runs from the other arrow to the value and 2 mm past it. Both shown when left out | enum: ` ["first", "second"] ` |
| ` inspection_outline ` | ` boolean ` | No | A rounded outline around a dimension's value, its tolerance and its own texts, whatever the inspection balloons | default: ` false ` |
| ` letter ` | ` string ` | No | A datum label's letter |  |
| ` notebook_page ` | ` object ` | No | With type notebook\_page (on a sheet, at its frame's upper left corner): page (N1), section (a heading; the whole page when left out) and size (the frame's \[width, height\], mm; 90 by 60 when left out). The sheet follows the page (model\_reference \{"section": "Pages of the Notebook on drawings"\}) |  |
| ` on_grid ` | ` boolean ` | No | While the drawing's Snap to Grid is on, a linear dimension's line through its view's grid point nearest at and its text, left in the middle, on the grid's line across the dimension line nearest the middle between its extension lines; with Center Dimension Text on too, its text in the middle and the middle of its line on the grid; as placed when left out |  |
| ` parameter_table ` | ` object ` | No | With type parameter\_table (on a sheet, at its upper left corner): rows (user, the default; published; all: the model's too; chosen) and parameters (the chosen ones' names; given without rows they are the rows). The table follows the parameters (model\_reference \{"section": "Parameter tables on drawings"\}) |  |
| ` pattern ` | ` string ` | No | A line's or an arc's pattern (over pen) | enum: ` ["continuous", "dashed", "chain", "phantom"] ` |
| ` pen ` | ` string ` | No | A line's or an arc's pen by its older name | enum: ` ["thin", "thick", "extra_thick", "hidden", "chain"] ` |
| ` picked_at ` | ` array ` of (` number `) | No | Where on the sheet the first pick was clicked, when picks are given as the model's picks: on a round face seen from the side, a leader's arrow goes to the outline clicked (else the first outline): \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` picks ` | ` array ` of (` object \| array `) | No | What it is attached to: picks of model topology seen in the view (\{"body", "occurrence", "edge" or "face", "point": start\|end\|center, "leg": on an angled section the leg it is on, from 1 after the first bend, ...\}, as the drawing\_pick query answers), or sheet points \[x, y\] (mm) where the nearest pick of the view is found |  |
| ` pitch_circle ` | ` boolean ` | No | A hole callout's extra line with the diameter of the circle its holes lie on (@ Ø190 PCD; Ø190 B.C. under ASME), worked out on every draw | default: ` false ` |
| ` points ` | ` array ` of (` array ` of (` number `)) | No | A line's two ends, an arc's center, start and end, sheet mm |  |
| ` reference ` | ` object \| array ` | No | With along parallel\_to\_edge or perpendicular\_to\_edge (and only then): the straight edge of the same view whose direction the dimension measures along or square to, picked whole (\{"body", "edge"\}) or a sheet point \[x, y\] on it; kept by its topological name, so the direction follows the model and the view |  |
| ` refs ` | ` array ` of (` object \| null `) | No | A line's or an arc's points in a view: one per point, the pick its click snapped to (drawing\_pick with want snap: an edge's end, a straight edge's middle, a circle's center) or null; the point follows it |  |
| ` reverse_a ` | ` boolean ` | No | An angle's sector: its first line's ray from the corner away from the pick's far end (along the line's extension). Left out with reverse\_b too: the sector at is in (none: towards both far ends) |  |
| ` reverse_b ` | ` boolean ` | No | An angle's sector: its second line's ray from the corner away from the pick's far end |  |
| ` series ` | ` string ` | No | Linear dimensions made at once: from the first pick to each other one (baseline) or from each to the next (chain) | enum: ` ["baseline", "chain"] ` |
| ` sheet ` | ` integer ` | No | A text note's, a sheet finish symbol's, a line's or an arc's sheet, from 0 (default 0) | minimum: ` 0 ` |
| ` spacing ` | ` number ` | No | A hatch's spacing, paper mm, 0.5 to 20 (2.5 when left out) |  |
| ` style ` | ` object ` | No | A text's or a note's Bold, Italic and Underline (bold, italic, underline: true; Normal when left out) (model\_reference \{"section": "Text styles and custom tables on drawings"\}) |  |
| ` table ` | ` object ` | No | A hole table's, a parts list's, a bend table's or a parameter table's settings (at: its place); split\_rows, repeat\_header, split\_side and split\_gap split a long table into blocks side by side (model\_reference \{"section": "Tables on drawing views"\}) |  |
| ` terminator ` | ` string ` | No | A datum label's terminator; by its pick when left out | enum: ` ["triangle", "dot"] ` |
| ` text ` | ` string ` | No | A note's or a text's words |  |
| ` tolerance ` | ` object ` | No | Its tolerance (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` view ` | ` integer ` | No | The view it is on (every type but a sheet's text note, line and arc) |  |
| ` weld ` | ` object ` | No | A weld symbol's welds, sizes and tail; a fillet on the arrow side when left out (model\_reference \{"section": "Weld symbols on drawing views"\}) |  |
| ` width ` | ` string ` | No | A line's or an arc's width (over pen) | enum: ` ["thin", "thick", "extra_thick"] ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` picked_at `

- ` Array item ` — ` number `

### Structure: ` picks `

- ` Array item ` — ` object \| array `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` refs `

- ` Array item ` — ` object \| null `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      20,
      30
    ],
    "cmd": "add_drawing_annotation",
    "drawing": "D1",
    "text": "Break sharp edges",
    "type": "text"
  },
  {
    "at": [
      20,
      60
    ],
    "cmd": "add_drawing_annotation",
    "drawing": "D1",
    "style": {
      "bold": true,
      "underline": true
    },
    "text": "NOTES",
    "type": "text"
  },
  {
    "at": [
      30,
      120
    ],
    "cmd": "add_drawing_annotation",
    "drawing": "D1",
    "sheet": 0,
    "type": "custom_table"
  },
  {
    "at": [
      30,
      250
    ],
    "cmd": "add_drawing_annotation",
    "drawing": "D1",
    "parameter_table": {
      "parameters": [
        "Length",
        "Width"
      ]
    },
    "sheet": 0,
    "type": "parameter_table"
  },
  {
    "at": [
      20,
      250
    ],
    "cmd": "add_drawing_annotation",
    "drawing": "D1",
    "notebook_page": {
      "page": "N1",
      "size": [
        120,
        80
      ]
    },
    "sheet": 0,
    "type": "notebook_page"
  },
  {
    "along": "horizontal",
    "at": [
      120,
      170
    ],
    "cmd": "add_drawing_annotation",
    "drawing": "D1",
    "picks": [
      [
        100,
        150
      ],
      [
        140,
        150
      ]
    ],
    "type": "linear",
    "view": 1
  },
  {
    "cmd": "add_drawing_annotation",
    "drawing": "D1",
    "points": [
      [
        10,
        10
      ],
      [
        60,
        10
      ]
    ],
    "type": "line",
    "width": "thick"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds an annotation on a view (a dimension, center mark, datum, frame, finish, table, balloon, ...), a text note on a sheet (type text without view), a surface finish symbol of the sheet (type finish without view, with sheet and at), or a line, arc or text drawn on the sheet or in a view. Result: the annotation's id (ids for a series). Its reference: model_reference {\"command\": \"add_drawing_annotation\"}.",
  "examples": [
    {
      "at": [
        20,
        30
      ],
      "cmd": "add_drawing_annotation",
      "drawing": "D1",
      "text": "Break sharp edges",
      "type": "text"
    },
    {
      "at": [
        20,
        60
      ],
      "cmd": "add_drawing_annotation",
      "drawing": "D1",
      "style": {
        "bold": true,
        "underline": true
      },
      "text": "NOTES",
      "type": "text"
    },
    {
      "at": [
        30,
        120
      ],
      "cmd": "add_drawing_annotation",
      "drawing": "D1",
      "sheet": 0,
      "type": "custom_table"
    },
    {
      "at": [
        30,
        250
      ],
      "cmd": "add_drawing_annotation",
      "drawing": "D1",
      "parameter_table": {
        "parameters": [
          "Length",
          "Width"
        ]
      },
      "sheet": 0,
      "type": "parameter_table"
    },
    {
      "at": [
        20,
        250
      ],
      "cmd": "add_drawing_annotation",
      "drawing": "D1",
      "notebook_page": {
        "page": "N1",
        "size": [
          120,
          80
        ]
      },
      "sheet": 0,
      "type": "notebook_page"
    },
    {
      "along": "horizontal",
      "at": [
        120,
        170
      ],
      "cmd": "add_drawing_annotation",
      "drawing": "D1",
      "picks": [
        [
          100,
          150
        ],
        [
          140,
          150
        ]
      ],
      "type": "linear",
      "view": 1
    },
    {
      "cmd": "add_drawing_annotation",
      "drawing": "D1",
      "points": [
        [
          10,
          10
        ],
        [
          60,
          10
        ]
      ],
      "type": "line",
      "width": "thick"
    }
  ],
  "properties": {
    "along": {
      "description": "A linear dimension's direction; parallel_to_edge and perpendicular_to_edge measure the picks' distance projected along or square to the straight edge given as reference (an ordinate takes horizontal or vertical only)",
      "enum": [
        "horizontal",
        "vertical",
        "aligned",
        "parallel_to_edge",
        "perpendicular_to_edge"
      ],
      "type": "string"
    },
    "angle": {
      "description": "A hatch's angle, degrees (45 when left out)",
      "enum": [
        45,
        135
      ],
      "type": "integer"
    },
    "angular_spacing": {
      "default": false,
      "description": "On that line, how the holes are spaced: EQSP all the way round, else the angle between neighbors",
      "type": "boolean"
    },
    "at": {
      "description": "Where its dimension line or text goes; a text note's place: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "balloons": {
      "default": false,
      "description": "A parts list's balloons, one on each row's bodies the view shows",
      "type": "boolean"
    },
    "cmd": {
      "const": "add_drawing_annotation"
    },
    "color": {
      "description": "Its own color; null: Auto, the sheet's ink. Left out: a dimension takes the drawing's dimension_color, anything else is Auto. A line, an arc, a hatch or a text drawn in a view takes none",
      "enum": [
        "red",
        "yellow",
        "green",
        "cyan",
        "blue",
        "magenta",
        "gray",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "custom_table": {
      "description": "With type custom_table (on a sheet, at its upper left corner): its columns (width mm, align), rows (height mm) and cells (text, align, style); 2 x 2 empty cells, 40 mm by 8 mm, when left out (model_reference {\"section\": \"Text styles and custom tables on drawings\"})",
      "type": "object"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "edge_break": {
      "description": "An edge break symbol's type of edge (passing, undercut, either) and signed limits in the drawing's length unit (ISO 13715); an undercut's sign alone when left out (model_reference {\"section\": \"Edge break symbols on drawing views\"})",
      "type": "object"
    },
    "finish": {
      "description": "A surface finish symbol (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "format": {
      "description": "Its value's format: prefix, decimals, own text, fit (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "frame": {
      "description": "A feature control frame (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "height": {
      "description": "Its letters' height, mm",
      "type": "number"
    },
    "hide_end": {
      "description": "One end hidden, its arrow and extension line: a linear's, a diameter's or a radius's seen from the side, by the picks' order (a radius: the center's end first; a diameter seen end on: the end away from its value first); the line runs from the other arrow to the value and 2 mm past it. Both shown when left out",
      "enum": [
        "first",
        "second"
      ],
      "type": "string"
    },
    "inspection_outline": {
      "default": false,
      "description": "A rounded outline around a dimension's value, its tolerance and its own texts, whatever the inspection balloons",
      "type": "boolean"
    },
    "letter": {
      "description": "A datum label's letter",
      "type": "string"
    },
    "notebook_page": {
      "description": "With type notebook_page (on a sheet, at its frame's upper left corner): page (N1), section (a heading; the whole page when left out) and size (the frame's [width, height], mm; 90 by 60 when left out). The sheet follows the page (model_reference {\"section\": \"Pages of the Notebook on drawings\"})",
      "type": "object"
    },
    "on_grid": {
      "description": "While the drawing's Snap to Grid is on, a linear dimension's line through its view's grid point nearest at and its text, left in the middle, on the grid's line across the dimension line nearest the middle between its extension lines; with Center Dimension Text on too, its text in the middle and the middle of its line on the grid; as placed when left out",
      "type": "boolean"
    },
    "parameter_table": {
      "description": "With type parameter_table (on a sheet, at its upper left corner): rows (user, the default; published; all: the model's too; chosen) and parameters (the chosen ones' names; given without rows they are the rows). The table follows the parameters (model_reference {\"section\": \"Parameter tables on drawings\"})",
      "type": "object"
    },
    "pattern": {
      "description": "A line's or an arc's pattern (over pen)",
      "enum": [
        "continuous",
        "dashed",
        "chain",
        "phantom"
      ],
      "type": "string"
    },
    "pen": {
      "description": "A line's or an arc's pen by its older name",
      "enum": [
        "thin",
        "thick",
        "extra_thick",
        "hidden",
        "chain"
      ],
      "type": "string"
    },
    "picked_at": {
      "description": "Where on the sheet the first pick was clicked, when picks are given as the model's picks: on a round face seen from the side, a leader's arrow goes to the outline clicked (else the first outline): [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "picks": {
      "description": "What it is attached to: picks of model topology seen in the view ({\"body\", \"occurrence\", \"edge\" or \"face\", \"point\": start|end|center, \"leg\": on an angled section the leg it is on, from 1 after the first bend, ...}, as the drawing_pick query answers), or sheet points [x, y] (mm) where the nearest pick of the view is found",
      "items": {
        "type": [
          "object",
          "array"
        ]
      },
      "type": "array"
    },
    "pitch_circle": {
      "default": false,
      "description": "A hole callout's extra line with the diameter of the circle its holes lie on (@ Ø190 PCD; Ø190 B.C. under ASME), worked out on every draw",
      "type": "boolean"
    },
    "points": {
      "description": "A line's two ends, an arc's center, start and end, sheet mm",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "reference": {
      "description": "With along parallel_to_edge or perpendicular_to_edge (and only then): the straight edge of the same view whose direction the dimension measures along or square to, picked whole ({\"body\", \"edge\"}) or a sheet point [x, y] on it; kept by its topological name, so the direction follows the model and the view",
      "type": [
        "object",
        "array"
      ]
    },
    "refs": {
      "description": "A line's or an arc's points in a view: one per point, the pick its click snapped to (drawing_pick with want snap: an edge's end, a straight edge's middle, a circle's center) or null; the point follows it",
      "items": {
        "type": [
          "object",
          "null"
        ]
      },
      "type": "array"
    },
    "reverse_a": {
      "description": "An angle's sector: its first line's ray from the corner away from the pick's far end (along the line's extension). Left out with reverse_b too: the sector at is in (none: towards both far ends)",
      "type": "boolean"
    },
    "reverse_b": {
      "description": "An angle's sector: its second line's ray from the corner away from the pick's far end",
      "type": "boolean"
    },
    "series": {
      "description": "Linear dimensions made at once: from the first pick to each other one (baseline) or from each to the next (chain)",
      "enum": [
        "baseline",
        "chain"
      ],
      "type": "string"
    },
    "sheet": {
      "description": "A text note's, a sheet finish symbol's, a line's or an arc's sheet, from 0 (default 0)",
      "minimum": 0,
      "type": "integer"
    },
    "spacing": {
      "description": "A hatch's spacing, paper mm, 0.5 to 20 (2.5 when left out)",
      "type": "number"
    },
    "style": {
      "description": "A text's or a note's Bold, Italic and Underline (bold, italic, underline: true; Normal when left out) (model_reference {\"section\": \"Text styles and custom tables on drawings\"})",
      "type": "object"
    },
    "table": {
      "description": "A hole table's, a parts list's, a bend table's or a parameter table's settings (at: its place); split_rows, repeat_header, split_side and split_gap split a long table into blocks side by side (model_reference {\"section\": \"Tables on drawing views\"})",
      "type": "object"
    },
    "terminator": {
      "description": "A datum label's terminator; by its pick when left out",
      "enum": [
        "triangle",
        "dot"
      ],
      "type": "string"
    },
    "text": {
      "description": "A note's or a text's words",
      "type": "string"
    },
    "tolerance": {
      "description": "Its tolerance (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "type": {
      "description": "Its type: linear, angle, radius, diameter, ordinate, center_mark, centerline, note, datum, frame, finish, hole_table, parts_list, balloon, center_pattern, edge_extension, hole_callout, weld, bend_table, edge_break, dimension (its picks choose the type), text, line, arc, hatch (a closed area of a view), custom_table (a table filled by hand on a sheet), parameter_table (a table of the design's parameters on a sheet) or notebook_page (a page of the Notebook on a sheet)",
      "type": "string"
    },
    "view": {
      "description": "The view it is on (every type but a sheet's text note, line and arc)",
      "type": "integer"
    },
    "weld": {
      "description": "A weld symbol's welds, sizes and tail; a fillet on the arrow side when left out (model_reference {\"section\": \"Weld symbols on drawing views\"})",
      "type": "object"
    },
    "width": {
      "description": "A line's or an arc's width (over pen)",
      "enum": [
        "thin",
        "thick",
        "extra_thick"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "type"
  ],
  "title": "add_drawing_annotation",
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

Drawing annotations' commands and queries > `add_drawing_annotation`

| Command | Fields | Result |
|---|---|---|
| `add_drawing_annotation` | `drawing`, `view` (or `sheet` (0) for what goes on the sheet: a `text` note, a `finish` symbol, a `line`, `arc` or `rectangle`, a `parameter_table`), `type` ([the types](#annotations-on-drawing-views)), `picks` (picks or sheet points), `picked_at`, `along`, `reference` (a linear dimension's edge for `parallel_to_edge` and `perpendicular_to_edge`: a pick or a sheet point on it), `at` (a sheet point: a dimension's line and text there, a leader's text, a symbol, a table's upper left corner), `on_grid`, `series` (`baseline`, `chain`), `format`, `tolerance`, `text`, `height`, `letter`, `frame`, `finish`, `weld`, `edge_break`, `terminator`, `reverse_a`, `reverse_b`, `arrows`, `table`, `parameter_table`, `balloons`, `points`, `refs`, `pen`, `width`, `pattern`, `angle`, `spacing`, `color` | `annotation` (its id), `annotations` (all of a series, a rectangle's four lines), `balloons` (a parts list's); undo step `Add dimension 3 to Drawing1`, `Add note 4 to Drawing1`, `Add 2 dimensions to Drawing1` |

### Parameters and properties in drawings > Parameters in drawings' texts

- **Where.** A text note on the sheet (`add_drawing_annotation` `type`
  `text` without a view), a text drawn in a view (`text` with a view), a
  leader note (`note`) and a title block field's `text` (as
  `edit_drawing_title_block` and a template give it). In a note or a text
  the references are filled in, and its other names in braces where they
  name a property or a value a title block field takes ([Properties in
  drawings' notes and texts](#properties-in-drawings-notes-and-texts));
  other braces are its own words (`{own words}` stays as written). In a
  title block field the reference is one more of the names in braces
  beside `{title}`, `{material}` and the properties
  (`drawing_templates.rs`).

## Drawing settings

A value out of its range or not one of its values is refused in words.
`add_drawing_annotation` and `edit_drawing_annotation` take `height` for
every annotation (`null`: the drawing's again). File: the drawing's
`defaults` (`decimals`, `text_height`, `standard`, …) and an annotation's
`height`, each left out when none.

### Local sections > Boundaries

`add_local_section` (and each entry of `local_sections`) also takes:

- `sketch_at: [x, y]`: a sheet point on a line or arc drawn in the view
  (`add_drawing_annotation` `type` `line` or `arc` with `view`), within
  3 mm of paper: the boundary is the closed loop of the view's drawn lines
  and arcs through the nearest one whose ends lie within 0.5 mm of paper
  of each other (drawn lines' ends meet only as near as they were
  clicked), made to meet exactly by moving a line's end to the other's
  (two arcs must meet within 0.00001 mm), or a whole circle alone. Its
  shape is `sketched`; the loop is kept in the local section (`sides`) and
  linked to the lines and arcs (`sketch`, [Linked sketched
  boundaries](#linked-sketched-boundaries)). The lines stay drawn as they
  are. No `boundary` with it.

## Line styles in drawing views

**The long dash double dotted pattern.** Every pattern choice takes
`phantom` (ISO 128 type 05, the phantom line: 12, 1.5, 0.5, 1.5, 0.5,
1.5 mm), the lines and arcs drawn by hand too (`add_drawing_annotation`,
`edit_drawing_annotation`;
[Lines, arcs, texts and centre patterns](#lines-arcs-texts-and-centre-patterns)),
written as `width` and `pattern` in files. Pens of the `drawing` query:
`phantom`, `phantom_thick`, `phantom_extra_thick`.

## Lines, arcs, texts and centre patterns

Annotations of `add_drawing_annotation` ([its entry](drawing-annotations.md))
that draw on the sheet or in a view without measuring the model
(`core/model/src/drawing/annotate_def.rs`,
`core/model-drawing/src/annotate.rs`, `api/drawing_annotations.rs`).

### Lines, arcs, texts and centre patterns > Lines, arcs and texts outside the model

`add_drawing_annotation` takes `"type": "line"` (`points`: its two ends),
`"arc"` (`points`: its centre, its start and its end, counter-clockwise
from the start; an end the way the start lies makes a whole circle) and
`"text"` with a `view` (`at`, `text`, `height`), each with a pen (below;
not a text's) and, instead of a view, a `sheet` (0): points are sheet
millimetres. On the sheet they are kept in sheet millimetres (a text on
the sheet is a text note); in a view in its coordinates (model
millimetres in the view's plane), so that they move, scale and turn with
the view; they pick nothing of the model and follow nothing else. Their
ids are the drawing's annotation ids: `edit_drawing_annotation` takes
`points` (as when added), `pen`, `width`, `pattern`, `text`, `height`,
`at` (a text's place) and `move` (a drag on the sheet), undo steps `Add
line 4 to Drawing1`, `Move arc 5 of Drawing1`, `Edit text 6 of
Drawing1`; `delete_drawing_annotation` deletes them, and a view's
deletion takes its own along. The `drawing` query lists them among the
sheet's `annotations` in their file form (`type`, `id`, `from` and `to`;
`center`, `radius`, `start`, `end` in radians; `text`, `at`, `height`;
`pen`) with `view` (null on the sheet), `label` (a text's lines joined by
` / `, else `line` or `arc`) and `box`; a view lists their ids under
`sketch`. Group: `sketch` (`A<id>`). Files: a sheet's and a view's
`sketch`, left out when empty. Refused: other annotations' fields on
them, a line of no length, an arc of no size or turning backwards, a
text without its text or place, a pen for a text, `points` or `pen` for
other annotations, a text in a sheet's `sketch` in a file.

### Lines, arcs, texts and centre patterns > A drawn line's width and pattern

A line's or an arc's pen is a `width` (`thin` (default, 0.18 mm),
`thick` (0.35 mm), `extra_thick` (0.7 mm, ISO 128's extra wide line))
and a `pattern` (`continuous` (default), `dashed` (3 mm dashes, 1 mm
gaps), `chain` (long dash dotted, 12, 1.5, 0.5, 1.5 mm)), any width with
any pattern; the dashes are the same at every width (the widths are the
drawing's [Line Widths](#drawing-settings)). `add_drawing_annotation` and
`edit_drawing_annotation` take both (an edit changes the one given and
keeps the other), and take `pen`: `thin`, `thick` and `extra_thick` are
that width and continuous, `hidden` thin and dashed, `chain` thin and
chain; given with `width` or `pattern`, `pen` sets both first and those
change their part. Refused where `pen` is (a text, other annotations: "no
points or pen"), and an unknown width or pattern. The `drawing` query
gives every line and arc its `width` and `pattern` beside its file form.

## Picks on drawing views

A click on a sheet is picked by one picker: the `drawing_pick` query (its
entry is in [drawing-annotations.md](drawing-annotations.md)) and the
picks of `add_drawing_annotation` and the other commands given as sheet
points. A point (an edge's end, a circle's centre, a curve's extreme
point) is within reach 2 mm of paper from the click, an edge, a circle, a
round face or a piece of a cut line 3 mm; picks within 0.25 mm of paper
of one another are as near. Which of them comes first, a circle or an arc
beside a corner included: "Which comes first" under [What a click
picks](drawing-annotations.md#what-a-click-picks). Every pick names model
topology (a body, its occurrence, an edge or a face by its name), so an annotation measures the
model geometry, not the lines the view draws, and follows a model edit
that keeps the picked item's name. Picks already stored (an annotation's
`pick` objects) resolve whatever the view draws; the rules of this
section choose what a new click takes.

### Picks on drawing views > Edges and faces stored as splines

A drawing reads the edges and faces of the bodies its views show
(`DrawingAnnotationsOps::geometry_kept`, the body geometry `drawing_pick`,
the Dimension tool and `add_drawing_annotation` pick from) as the `edges`
and `faces` queries do ([Faces and edges with
geometry](core.md#faces-and-edges-with-geometry)): an edge stored as a
B-spline or Bezier curve within 1e-6 mm of a line or a circle is that line
or circle, and a face stored as a B-spline, Bezier, revolution or
extrusion surface within 1e-6 mm of a plane or a cylinder is that one
(`face_lists::recognise_listed_edges` and `recognise_listed_faces`, which
ask `Kernel::recognised_edge_geometries` and
`Kernel::recognised_face_geometries` about the stored ones only). A body
folded by `sheet_fold` or a sheet feature stores its flanges' planes, its
bends' cylinders and its holes' rims as splines, and so does the developed
blank of a Flat Pattern view. In such views:

- a hole's rim seen end on, or its wall, gives its diameter, a rounded
  slot's end and a bend's arc seen end on their true radius, and a hole's
  wall seen from the side its diameter, to the Diameter and Radius types
  and to the Dimension tool's Auto;

- two straight flange edges give the angle between them as the view sees
  it, to the Angle type and to Auto;

- linear dimensions are picked on the edges' true lines.

### Snap to Grid > What `drawing_snap` snaps

The commands place exactly where they are told; the `drawing_snap` query
([Dimension spacing](drawing-annotations.md#dimension-spacing)) says where
a placing click or a drag snaps. While the drawing's `snap_grid` is on and
the query is not `free`:

- `add_drawing_annotation` with its `at`: an annotation with a place of
  its own on a view (every type but center marks, centerlines, center
  patterns and edge extensions) to the nearest point of its view's grid,
  an angle's arc to a radius of whole steps on the line from its corner
  through the click; a table (`hole_table`, `parts_list`, `bend_table`)
  and a `text` on the sheet (a `text` drawn in a view: its view's grid)
  to the sheet's grid. The answer: `{"at", "snapped": true, "grid":
  step}`, a dimension's with what it says of the dimension placed
  (`type`, `line_offset`, `label`, …) but no `spacing`: on the grid, the
  grid takes the place of the spacing snap.

`drawing_snap`'s answer to a placing click (`add_drawing_annotation` with
`at`) also gives `label`, what the annotation writes there as the sheet
writes it (a dimension's value with its prefix, decimals and tolerance,
its own words before and after), and a dimension's `value` (mm or
radians); neither when it would be broken. The application shows them in
its preview (`drawing_spacing.rs`, `snap_new`;
`drawing_annotations.rs`, `placed_label`).

# Drawing annotations

Each command and query of this topic has one entry, a heading with its
name: [`add_annotation`](#add_annotation), [`edit_annotation`](#edit_annotation),
[`delete_annotation`](#delete_annotation), [`annotations`](#annotations-1),
[`next_datum_letter`](#next_datum_letter),
[`geometric_characteristics`](#geometric_characteristics),
[`set_annotation_text_height`](#set_annotation_text_height),
[`annotation_text_height`](#annotation_text_height) (the model's
annotations); [`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation),
[`delete_drawing_annotation`](#delete_drawing_annotation),
[`propose_drawing_welds`](#propose_drawing_welds),
[`drawing_pick`](#drawing_pick), [`drawing_snap`](#drawing_snap),
[`drawing`](#drawing) (a drawing's annotations, picks and sheets);
[`edit_drawing_sheet`](#edit_drawing_sheet),
[`edit_drawing_title_block`](#edit_drawing_title_block) (sheets and title
blocks); [`sheet_metal_list`](#sheet_metal_list). The sections before
the entries say what the entries share: the annotations' fields, the
picks on a drawing's views, the annotation types and how they are drawn.

## Annotations on drawing views

Dimensions, centre marks and centrelines, leader notes, datum labels,
feature control frames, surface finish, weld and edge break symbols, hole
callouts, tables and balloons on a drawing's views, lines, arcs, texts and
hatches drawn in them, and text notes, symbols, lines and texts on its
sheets (`core/model/src/drawing/annotate_def.rs`,
`core/model-drawing/src/annotate.rs`, `api/drawing_annotations.rs`). One
engine with the [annotations of the model](#annotations): a dimension's
value is written by the same code, with its prefix (Ø, R), decimals, own
text (`format`: `decimals`, `prefix`, `before`, `after`, `replace`, and
the length display), tolerance (`tolerance`: `symmetric`, `deviations`,
`limits` or an ISO 286 `fit` code) and the same checks; a datum label's
letter and a frame's `frame` are those of [Datums and feature control
frames](#datums-and-feature-control-frames). The commands are
[`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation) and
[`delete_drawing_annotation`](#delete_drawing_annotation); the queries
[`drawing_pick`](#drawing_pick) (what a click picks),
[`drawing_snap`](#drawing_snap) (where a placing click or a drag lands)
and [`drawing`](#drawing) (the sheet as drawn).

#### Annotations on drawing views > Dimensions > Linear and ordinate dimensions

An **ordinate** measures along its `along` (Horizontal when left out),
never where the click lies: the click only places its value, at the level
its `line_offset` gives. Several ordinates from one origin are separate
`add_drawing_annotation` commands with the same first pick: each its own
undo step, its own `along` and its own signed value, kept as placed when
later ones are added along another axis. `drawing_snap`'s answer to an
ordinate's placing click gives `ends` (its origin and the point it
dimensions, sheet mm) and `direction` (the axis it measures along, a unit
vector on the sheet, as turned with its view), so that the preview draws
its line from the point across the axis to the click's level
(`made` in `core/model-api/src/drawing_spacing.rs`, `ordinate_axes` in
`annotate.rs`; `ordinate_series_tests.rs`,
`tools/ui-drawing-ordinate-series-test.sh`).

**On the grid.** `add_drawing_annotation` takes `on_grid` (true): while
the drawing's Snap to Grid is on, a `linear` dimension's line goes through
the point of its view's grid nearest `at`, and its text, left in the
middle (the click between its extension lines), goes along its line to
the grid's line across it nearest that middle: a horizontal or a slanted
line's text to a grid x, an upright one's to a grid y (its
`text_offset`). The text stays where it is placed when the click is beyond
an extension line, when its value is drawn past the line's end for want
of room (ASME), when the middle is on the grid already, and when the
grid's line nearest the middle lies past an extension line. Each
dimension of a baseline or chain series gets its text so. Other types
take `at` as given. Left out or false (the application's Alt or Shift),
or with Snap to Grid off, the text stays in the middle
(`mitcad_model_drawing::grid::linear_text`; its test is in `grid.rs`).

#### Annotations on drawing views > Dimensions > Angles

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "view": 1, "type": "angle", "picks": [[150, 165], [158, 163]], "at": [166, 163]}
{"cmd": "add_drawing_annotation", "drawing": "D1", "view": 1, "type": "angle", "picks": [[150, 165], [158, 163]], "reverse_a": true}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 3, "supplementary": true}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 3, "reverse_a": false, "reverse_b": true}
```

### Annotations on drawing views > Leaders and symbols

**The tip.** The arrow goes to the pick's point nearest where it was
clicked (`at`, view mm). `add_drawing_annotation` takes `picked_at`
(sheet mm): where its first pick was clicked, when its picks are the
model's picks rather than points (a pick given as a point already says
where it was clicked); it is kept as `at` for the leader kinds (note,
datum, frame, finish, balloon, hole callout, weld, edge break), so that on
a round face seen from the side (one pick drawn as two outlines either
side of its axis) the arrow goes to the outline on the click's side of
the axis; on a straight edge or a circle the arrow stays at the edge's
middle. The application's Surface Finish, Datum Label, Feature Control
Frame and Weld Symbol tools send their pick's click as `picked_at`; the
placing click stays `at` (where the label goes). `tip_along` keeps where
a datum label's triangle, a frame's arrow, a surface finish symbol's tip
and, once slid, a note's or a balloon's arrow sits along its pick: the
fraction of the way from the pick's start by its own direction, 0 to 1 (an
edge from its start to its end, an arc from its first end to its second,
seen tilted too, a round face along its axis, on the outline on the side
of `at`, a circle seen from the side across from its low end); set when the label is added,
its picks change or it is kept from the model, so the tip keeps its place
on the edge when the model or the view changes; left out on a point, a
whole circle seen end on or tilted, and labels of older files, whose tip is the
pick's point nearest `at`.

**Datum labels.** `terminator`: `"triangle"` or `"dot"` (a filled dot, 1
mm radius, the leader from its middle), given on `add_drawing_annotation`
and `edit_drawing_annotation` (`null`: the default); left out, a dot on a
face picked face on and a triangle on anything else. Only a datum label
has one.

### Annotations on drawing views > Hole callouts on drawing views

A drawing annotation of the type `hole_callout` writes a hole's size
information on a leader note, picked on the view instead of a hole table:

- **Its pitch circle**: `pitch_circle` (`true` or `false`,
  in `add_drawing_annotation` and `edit_drawing_annotation`; off when left
  out) adds a line after the hole's with the diameter of the circle
  through the centers of the holes counted, `@ Ø190 PCD`, under ASME
  `Ø190 B.C.`, in the sheet's length unit. `angular_spacing` writes on
  that line, or alone, how they are spaced: `EQSP` evenly all the way
  round, else the angle between neighbors evenly spaced on a part of the
  circle (`@ Ø190 PCD 30°`). Both are worked out on every draw from the
  holes' axes on the body, so the diameter is twice the pattern's radius
  whatever it is changed to. Three or more holes with parallel axes lie on
  a circle when each center is within 0.01 mm of it, as a
  `center_pattern`'s; where they are on none (or not evenly spaced) the
  line is left out and the entry has a `warning`. A hole's axis is read
  from its round faces: its wall or, where a modeled thread took all of it
  (one with a radial clearance), the thread's crests and roots, on copies
  and on a moved body too. Holes with no round face left (a
  [thread](holes-machine-elements.md#thread) feature with `rounded` crests
  and roots, right through) are counted, but have no circle.
  Refused on another type of annotation.

### Annotations on drawing views > Lines, arcs, texts, rectangles and hatches

  ```json
  {"cmd": "add_drawing_annotation", "drawing": "D1", "view": 1, "type": "line",
   "points": [[170, 170], [170, 190]], "pattern": "chain",
   "refs": [{"body": "F2.b0", "face": "F2:side(c3[c2,c4])", "along": 18},
            {"body": "F2.b0", "face": "F2:side(c3[c2,c4])", "along": 38}]}
  ```

### Annotations on drawing views > Colours, letters and hidden annotations

**New dimensions' colour.** `add_drawing_annotation` takes `color` too
(`null` for Auto; what keeps the sheet's ink is refused one). Left out, a
dimension (`linear`, `angle`, `radius`, `diameter`, `ordinate`, whatever
its picks choose for `dimension`, each of a `series`, and one of what is
drawn on the sheet) is stored with the drawing's `dimension_color` (New
Dimension Color, [Drawing settings](drawing-views.md#drawing-settings)),
and so is a dimension of the model that `keep_drawing_model_items` makes
the drawing's own; its `text_color` stays Same as Color, so its text,
lines, extension lines and arrows are all in it. Every other annotation
stays Auto, a hole callout too. It is read when the dimension is added
only: a later change of the setting changes no dimension there, a copy
keeps the colour of what it copies, and `edit_drawing_annotation` changes
it as any other. Code: `DrawingDefaults::new_annotation_color`
(`core/model/src/drawing/def.rs`), `AddAnnotationCommand::color_of`
(`drawing_annotations.rs`). Tests:
`core/model-tests/drawing/src/dimension_color_6704_tests.rs`.

## Edge break symbols on drawing views

- **Added** (`add_drawing_annotation` with `"type": "edge_break"`):
  `drawing`, `view`, `picks` (one: an edge, a corner or a point, or a sheet
  point the view picks there), `at` (where the reference line starts, sheet
  mm), `edge_break` (below; an undercut's sign alone, `-`, when left out),
  `height`; one undo step `Add edge break symbol 3 to Drawing1`.

## Weld symbols on drawing views

- **Added** (`add_drawing_annotation` with `"type": "weld"`): `drawing`,
  `view`, `picks` (one: an edge, a corner or a point, or a sheet point the
  view picks there), `at` (where the reference line starts, sheet mm),
  `weld` (below; a fillet on the arrow side when left out), `height`; one
  undo step `Add weld symbol 3 to Drawing1`.

## Tables on drawing views

`add_drawing_annotation` takes a table's place, `at` (its upper left
corner on the sheet, mm; needed), and `table`, its settings:

- `columns`: the columns shown, in order. A hole table's: `tag`, `x`,
  `y`, `size` (`Ø6.6`, with a counterbore or countersink), `depth`
  (`THRU` or the depth), `thread` (the designation, `-` without). A parts
  list's own: `item`, `quantity`, `name` (a library part's designation,
  else the component's name), `part_number` (the component's own `Part
  number`, else its library or BUILD entry's), `description` (the property
  `Description`), `material` (the computed `Material`); any other column
  is a property of the components, `Key` or `Set/Key`, as the `parts_list`
  query's `properties` give them (its header the key in capitals; `Kind`
  and `BOM Structure` among them: [Bills of Materials](#bills-of-materials)).
  A bend table's: `order`, `direction` (`UP`, `DOWN`), `angle` (`90°`) and
  `radius` (in the sheet's units), any of them in any order. Left out:
  all of a hole table's and a bend table's; `item`, `quantity`, `name`,
  `description`, `material` of a parts list's.

- `sort` (a column; a hole table's tags, a parts list's names, a bend
  table's `order` when left out or `null`) and `descending` (false):
  numbers first, by value, then tags by their letters and numbers, then
  other text alphabetically (cells alike in that order by their texts as
  they are). A table sorts by a column it does not show too. A parts list
  is numbered in that order; sorted by `item`, it is numbered by name and
  `descending` lists it from the last number up.

- A hole table's `tags`: `by_size` (default: a letter per size, depth and
  thread, A, B, … without I, O and Q, then AA, AB, …, and a number per
  hole of it along the view's x and then y: A1, A2, B1) or `numbers` (1,
  2, … in that order); `origin` when it has no pick: `corner` (default:
  the view's lower left corner, marked with a cross) or `model` (the
  drawing's component's origin). Its X and Y are measured along the view's
  axes from its origin, in the sheet's unit; a picked origin is a point of
  the model, found again on every draw.

- A parts list's `levels`: `top` (default: the components of the
  occurrences right below the view's subject: a view of an occurrence
  lists what is in it, as do its balloons) or `parts` (the components
  whose bodies the view shows, at any depth); the bodies of the drawing's
  own component are rows of their own (their name and material). On a
  section, a detail or a broken view it lists only the bodies the view
  shows something of: those whose own projection keeps a line behind the
  plane, inside the circle or beside the breaks. The components' BOM
  Structures act on its rows and balloons ([Bills of
  Materials](#bills-of-materials)).

- A parts list's `group_identical` (false): rows of equal parts combined
  (the `parts_list` query's measured key, [Bills of
  Materials](#bills-of-materials)) at both `levels` (`top` keys a
  first-level assembly with what it holds; `parts` as the parts-only
  view), only rows of the same BOM Structure, every grouped source and
  placement keeping the grouped item number for its balloons. Row levels,
  sorting and shown property columns apply as without it. Equal library
  parts are one row without it too, each one's balloon with the row's
  number ([The parts list](linked-designs.md#the-parts-list)).

- `title`: over the table; its own, `HOLES (mm)` (the sheet's unit),
  `BILL OF MATERIALS` or `BENDS (mm)`, when left out or `null`; `""` (or
  only spaces): no title at all ([A drawing table without a
  title](#a-drawing-table-without-a-title)).

- `column_formats` and `row_height`: [A table's columns and
  rows](#a-tables-columns-and-rows).

- Refused: a table without its place, a hole table's unknown column, a
  sort column a table does not have, a parts list's tags or origin, a hole
  table's levels, a bend table's tags, origin, levels or grouping, `table`
  on another type, a hole table on a pictorial view (it sees no hole end
  on), and a bend table on a view that shows no Flat Pattern (`a bend
  table lists the bends of a Flat Pattern: this view shows no Flat
  Pattern; …`).

### Drawing annotations' commands and queries > `drawing_snap`

| Query | Fields | Result |
|---|---|---|
| `drawing_snap` | `command`: an `add_drawing_annotation` with its `at`, an `edit_drawing_annotation` with its `move`, an `add_drawing_view` with its `at` or an `edit_drawing_view` with its `move` or its `arrow_move` ([Snap to Grid for views and arrows](#snap-to-grid-for-views-and-arrows)); or `point`: `{"drawing", "at": [x, y], "view"?: id, "along"?: "x" \| "y", "slide"?: [dx, dy]}` ([A point sliding along a line](drawing-views.md#a-point-sliding-along-a-line)); `free` (false): placed as given, only the result's description | `at` (a new one) or `move` (a drag): the snapped place, or the one given; `snapped`; what that place gives (below) |

**What the answer says of the annotation** placed by a placing click
(`add_drawing_annotation` with `at`): `type`, `along`, a linear
dimension's `ends` (its picks' points on the sheet) and `direction` (what
it measures along, a unit vector on the sheet), an ordinate's `ends` and
`direction` ([Linear and ordinate
dimensions](#linear-and-ordinate-dimensions)), an angle's `corner`, `rays`
and `reverse_a`/`reverse_b`, `label` (what the annotation writes there as
the sheet writes it: a dimension's value with its prefix, decimals and
tolerance, its own words before and after) and a dimension's `value` (mm
or radians; neither when it would be broken), `line_offset` and
`text_offset` that place gives; with `on_grid` and Snap to Grid on, a
linear dimension's `text_offset` and `text_at` (where its text goes on the
sheet). A note's placing click, a table and a line drawn outside the model
get the place given and `"snapped": false`, unless Snap to Grid snaps
them.

#### Drawing annotations' commands and queries > `drawing_snap` > Snap to Grid

While the drawing's `snap_grid` is on ([Snap to Grid on a drawing's
sheets](drawing-views.md#snap-to-grid):
the step `grid`; the sheet's grid through the sheet's lower left corner,
a view's through its `place`) and the query is not `free`:

- `add_drawing_annotation` with its `at`: an annotation with a place of
  its own on a view (every type but centre marks, centrelines, centre
  patterns and edge extensions) to the nearest point of its view's grid,
  an angle's arc to a radius of whole steps on the line from its corner
  through the click; a table (`hole_table`, `parts_list`, `bend_table`)
  and a `text` on the sheet (a `text` drawn in a view: its view's) to the
  sheet's grid. The answer: `{"at", "snapped": true, "grid": step}`, a
  dimension's with what it says of the dimension placed but no `spacing`:
  the grid takes the place of the spacing of the dimension before.

## Drawn rectangles edited as one

A rectangle drawn with `add_drawing_annotation` `"type": "rectangle"`
(four `line`s, ids from the next free one on, in one undo step) ties its
four lines: each line's file form and `drawing` query entry carries
`"rectangle": <id>`, the id of its first side (the command's
`annotation`). The sides, in the order of their ids, run around from the
first corner, each starting where the one before ends. Lines drawn
alone, and four lines stored without the tie (a file that has none), have
no `rectangle` (left out of the file), and stay separate lines.

**Its corners.** `edit_drawing_annotation` with `annotation` any of its
sides and `"rectangle": [[x1, y1], [x2, y2]]`, its first and third
corner on the sheet (mm), draws all four sides anew along the sheet's
axes, from the first corner on as `add_drawing_annotation` does, each
keeping its id and pen, the tie kept; one undo step `Edit rectangle
<id> of <drawing>`, answered `{"drawing", "annotation", "annotations":
[its four ids]}`. Drawn in a view: a corner left where it is drawn now
keeps its reference, a moved one drops it; or `refs`, four picks or
nulls, one per corner (the corner each side starts at), checked as a
new rectangle's are. Refused in words: an item that is no side of a
rectangle ("only a rectangle drawn with the Rectangle tool takes its
corners"), a rectangle one of whose sides is gone or was edited alone
("the rectangle has lost a side: its lines are edited one by one"), two
corners on one side ("a rectangle has a width and a height: …"), other
fields than `refs` beside it, `refs` on the sheet or not four.

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "sheet": 0, "type": "rectangle",
 "points": [[20, 30], [60, 50]]}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 3,
 "rectangle": [[20, 30], [80, 70]]}
```

A drawn circle (a whole arc) is edited by its `points`: the
application's centre grip sends [new centre, its point moved along, the
same], a quadrant grip [centre, the grip's place, the same]; it stays
whole.

## A table's header place and style

A hole table's, a parts list's and a bend table's settings (`table` of
`add_drawing_annotation` and `edit_drawing_annotation`, beside
`column_formats` and `row_height`, [A table's columns and
rows](#a-tables-columns-and-rows)) take where the header row lies and how
the column headers are lettered, kept in the annotation's `table`, saved
with the drawing and given back in the `drawing` query's entry (`table`):

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 7,
 "table": {"header_row": "bottom",
           "header_style": {"bold": true, "underline": true}}}
```

- **`header_row`**: `top` (the default, left out when saved) or
  `bottom`. On top the table hangs from its `place`, its upper left
  corner (its title's), as before. At the bottom the header is the
  table's lowest row and the body rows stand above it in their order,
  item 1 right over the header; `place` is the grid's lower left corner,
  so rows added grow the table upward and its bottom edge stays put (a
  bill of materials on a title block). The title stays above the top row.
  An edit that puts the header row on the other side moves `place` so
  that the grid's lower left corner stays where the sheet draws it
  (`tables::place_keeping_corner`, with the grid of the sheet as it is
  drawn before the edit; a table that cannot be drawn keeps its place);
  `at` or `move` in the same edit place it after that. A table added
  with `bottom` is placed by `at` as its lower left corner.

- **`header_style`**: `bold`, `italic`, `underline` (each false by
  default and left out; all false: left out as a whole), for every header
  cell of the table. What is given changes (`{"bold": true}` keeps the
  others); another key is refused.

- **Drawn.** The headers' texts carry their face on the sheet
  (`sheet::Item::Text`'s `face`, `TextFace`; the `drawing` query's text
  items `bold` and `italic` when set, their `width` the bold letters'):
  Helvetica-Bold's advances measure a bold header (`text_width_in`), so
  an Auto column fits it and a column of its own wraps it at its bold
  width; `check_fit`'s least width (a `W` and the padding) is the same in
  both. An underlined header has a thin line under each of its lines, as
  wide as its letters and aligned with them (a tenth of an em under the
  baseline), so every writer keeps it.

- **Exports.** SVG: `font-weight="bold"`, `font-style="italic"`. PDF:
  the standard Helvetica-Bold (`/F5`), Helvetica-Oblique (`/F6`) and
  Helvetica-BoldOblique (`/F7`) beside `/F1`, named only when used; a
  bold text's East Asian letters are filled and outlined (their fonts have
  no bold face every reader has), italic ones stay upright. DXF and DWG:
  a text style per face, `Bold` (`arialbd.ttf`), `Italic` (`ariali.ttf`),
  `BoldItalic` (`arialbi.ttf`), listed only when used
  (`mitcad_dxf::TextStyle::of_text`, `Text::face`); a full-width text
  keeps its script's style.

- **Unchanged** without the keys: the header on top, `place` the upper
  left corner, regular header texts; a design saved without them reads
  and writes the same.

## A drawing table without a title

A hole table's, a bend table's and a bill of materials' `table.title`
(`add_drawing_annotation`, `edit_drawing_annotation`):

- left out, or set to `null`: the table's own title, `HOLES (mm)`,
  `BENDS (mm)` (the drawing's unit) or `BILL OF MATERIALS`;

- `""` (an empty text, or only spaces): **no title**. The sheet draws
  no title text over the table and keeps no room for one, and the SVG,
  PDF and DXF exports write none. The file keeps it as `"title": ""`;

- any other text: trimmed and drawn over the table.

## Linear dimensions aligned to an edge

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "view": 1, "type": "linear",
 "picks": [[150, 165], [190, 140]], "along": "parallel_to_edge",
 "reference": {"body": "F2.b0", "edge": "E{F2:side(c5[c4,c6])|F2:end}"}, "at": [200, 180]}
{"cmd": "add_drawing_annotation", "drawing": "D1", "view": 1, "type": "linear",
 "picks": [[150, 165], [190, 140]], "along": "perpendicular_to_edge",
 "reference": [160, 152], "at": [200, 180]}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 4, "along": "perpendicular_to_edge"}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 4, "along": "parallel_to_edge",
 "reference": [160, 152]}
```

- `add_drawing_annotation`: `reference` is a pick or a sheet point `[x,
  y]` on the edge (found as `drawing_pick` with `"want": "line"` finds
  it). Refused in words: no straight edge at the point ("no straight
  edge there to set the direction: …"), a curved or end-on edge, an edge
  direction without `reference` ("a dimension parallel or perpendicular
  to an edge needs that edge: …"), `reference` with another direction
  ("only a dimension parallel or perpendicular to an edge keeps a
  reference edge"), and an ordinate along either ("an ordinate dimension
  measures along the view's x or y"). A baseline or chain series with
  them gives each of its dimensions the edge. On a view from an angle
  they are refused as horizontal and vertical ones are.

- `drawing_snap` of such an `add_drawing_annotation` (its placing
  preview) answers `along` and the `direction` it measures along, and the
  value it will write (`label`, `value`).

## Text styles and custom tables on drawings

**Styles.** A text's `style` is an object of
`bold`, `italic` and `underline`, each `true` or left out; all left out
(`{}`) is Normal, and a Normal style is left out of the file, so every
design and template before reads, draws and writes as it did. It
applies to the whole text, label, value or cell. It is kept on:

- a **text** on the sheet (`add_drawing_annotation` `"type": "text"`
  without `view`) and a text in a view (with `view`): `style`;

`add_drawing_annotation` takes `style`; `edit_drawing_annotation` takes
`style` as a whole (`null`: Normal), one undo step (`Edit note 4 of
Drawing1`). Anything else given a style is refused (`only a note, a text,
a title block field or a table's cell has a style of its own`), a surface
finish symbol too.

**Custom tables.** `"type": "custom_table"` adds a table filled by hand
on a sheet (`sheet`, `at`: its upper left corner, mm; `height`: its
cells' letters, the drawing's when left out). Without `custom_table` it
has 2 rows and 2 columns of empty cells, 40 mm wide and 8 mm high;
`custom_table` gives the whole table in its file form:

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "sheet": 0, "type": "custom_table",
 "at": [30, 150],
 "custom_table": {"columns": [{"width": 50}, {"width": 25, "align": "right"}],
                  "rows": [{"height": 8, "cells": [{"text": "LENGTH", "style": {"bold": true}},
                                                     {"text": "120"}]},
                           {"height": 8, "cells": [{"text": "WIDTH"}, {"text": "45.5"}]}]}}
```

A column has its `width` (mm on the sheet, up to 1500) and `align`
(`left`, the default, `center`, `right`); a row its `height` and one cell
per column; a cell its `text` (lines split at `\n`, up to 2000
characters), its own `align` (its column's when left out) and its
`style`. A table has 1 to 200 rows and columns. It is a text note of its
sheet with a `table` (as a surface finish symbol of the sheet is one): it
moves by `move` and `at` (`Move table 7 of Drawing1`), takes `height`,
copies, pastes and deletes as a note does; a `text` or a `style` of its
own is refused.

## Pages of the Notebook on drawings

- **Placed** with `add_drawing_annotation`: `type` `notebook_page`, `sheet`,
  `at` (the frame's upper left corner) and `notebook_page`: `page` (`N1`),
  `section` (a heading's words; left out: the whole page) and `size` (the
  frame's `[width, height]`, 10 to 10000 mm a side; left out: 90 by 60). It
  takes `height`, `style` and `color` as a text does, and no view, picks or
  `text`.

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "sheet": 0,
 "type": "notebook_page", "at": [20, 250],
 "notebook_page": {"page": "N1", "section": "Load test", "size": [120, 80]}}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 5,
 "notebook_page": {"section": null, "size": [120, 160]}}
```

Code: `core/model/src/drawing/notebook_page_def.rs`,
`core/model/src/notebook/sections.rs`,
`core/model-drawing/src/notebook_page.rs` (the layout),
`core/model-api/src/drawing_annotations/notebook_page.rs`,
`app/drawings/DrawingNotebookPage.cpp`. Tests:
`core/model-tests/drawing/src/notebook_page_tests.rs`.

## A dimension's hidden end

- Taken by a linear dimension (horizontal, vertical or aligned), a
  diameter (seen end on or from the side) and a radius seen from the side;
  anything else refuses it (`only a linear or a diameter dimension, or a
  radius seen from the side, hides one of its ends`), a radius of a
  circle seen end on too (it has one end only). `add_drawing_annotation`
  takes it; `edit_drawing_annotation` sets it, `null` shows both ends
  again, one undo step (`Edit dimension 3 of Drawing1`). A dimension
  re-attached as another type that takes none drops it.

A radius seen from the side (a circle seen edge on, a round face's
outline) runs from the axis to the rim on the half its placing click
lies on, above or below the axis as the view shows it (`at` of
`add_drawing_annotation` and `edit_drawing_annotation`, and
`drawing_snap`'s preview). A drag of its value across the axis (`move`)
takes it to the other half, its value where the drag left it. The file
keeps the half as `other_half: true` when it is the half against the
circle's `across` (left out: the half it was always drawn on). An arc
seen from the side keeps its radius on the half it reaches farther,
whatever the click, unless it reaches about as far (within 1 % of its
radius) into both: then the click's half. A side-on diameter, an end-on
radius and the dimensions without these fields are placed and drawn as
before.

## A long table split into blocks

A hole table's, a parts list's and a bend table's settings (`table` of
`add_drawing_annotation` and `edit_drawing_annotation`, beside
`header_row` and `header_style`) take how a long table is split into
**blocks** drawn side by side, kept in the annotation's
`table`, saved with the drawing and given back in the `drawing` query's
entry (`table`):

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 7,
 "table": {"split_rows": 50, "repeat_header": true, "split_side": "left",
           "split_gap": 0}}
```

- **`split_rows`**: after this many body rows the table continues in a
  new block; a whole number, 1 or more. Left out (or set to `null`): not
  split, one block. A table whose body rows fit in one block is drawn as
  one that is not split.

- **`repeat_header`**: whether every block has the header row: `true` by
  default (left out when saved); `false`: only the first block has it.

- **`split_side`**: `left` (the default, left out when saved: a table
  docked at the sheet's right side) or `right`: the side each next block
  goes, from the block before it.

- **`split_gap`**: the gap between the blocks, mm on the paper, from 0 to
  1500; 0 by default (left out when saved; `null` sets it back): the
  blocks share their border line.

- **Drawn.** The grid is worked out once over all the rows, so every
  block has the same column widths (a column's Auto width fits its
  widest cell in any block) and each row keeps its height. The body rows
  are cut into blocks of `split_rows`, the last one holding what is left;
  each block is a grid of its own with its header row when
  `repeat_header` is on (the first block always). The first block stays
  at `place`; each next one goes beside the one before it to
  `split_side`, `split_gap` apart. With `header_row` `top` every block
  hangs from the first block's top; with `bottom` every block stands on
  its bottom line, its rows growing upward. The title is drawn once, over
  the first block. The item numbers, the sort, the balloons and the Build
  tab's bill of materials do not change: blocks only lay out the same
  rows. The sheet, File › Export Drawing's PDF, SVG and DXF draw the same
  group.

- **Entry.** The `drawing` query's `grid` stays the first block's (`x`,
  `top`, `bottom`); a table drawn in more than one block also gives
  `grid.blocks`, each block's `x`, `top` and `bottom`, the first block's
  first, so that the sheet can drag a column's border in any block (the
  width is the column's in every block). An edit of `header_row` keeps
  the first block's lower left corner (`tables::place_keeping_corner`).

- **Checked.** `split_rows` of 0 and a gap that is negative, over 1500
  mm or not a number are refused in words. Without the keys the table is
  drawn exactly as before, and a design saved without them reads and
  writes the same.

## Annotations of what is drawn on the sheet

**`add_drawing_annotation`** without a `view` (or with `"view": 0`), on a
`sheet`, of the type `dimension`, `linear`, `angle`, `radius`,
`diameter`, `center_mark` or `centerline`, takes drawn picks, or sheet
points `[x, y]` found as `drawing_pick` finds them:

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "sheet": 0,
 "type": "dimension", "picks": [{"item": 1}], "at": [60, 30]}
```

- `dimension` (Auto): one line, its length (kept as its two ends); one
  arc, its radius; one circle, its diameter; two crossing lines, their
  angle; otherwise the distance between the two picks. `along`
  (`horizontal`, `vertical`, `aligned`) as for a view's dimensions; by
  default the place `at` chooses it.

- `angle` needs two lines that are not parallel; `radius`, `diameter` and
  `center_mark` a circle or an arc (its center pick counts); `centerline`
  two parallel lines or two circles.

- Refused in words: nothing drawn at a point ("nothing drawn on the sheet
  there: …"), a drawn pick together with a view's pick, a point alone,
  picks that make no such annotation.

- The undo label: `Add dimension <id> to <drawing>`.

## Table formats kept in the sheet template

- **New tables.** `add_drawing_annotation` of a `parts_list`,
  `hole_table` or `bend_table` on a sheet whose template keeps a format
  for its kind starts the table with it, placed `at` (a docked format's
  place worked out from its dock), with the format's `height` unless
  `height` is given; its `table` settings then change what they give
  (the tools send only the options changed from their defaults, so
  Rows, Group identical parts, Origin and Tags left alone keep the
  format's). A format whose widths or row height its letters do not fit
  is refused ("the sheet template's format for a parts list does not
  fit its text: …"). A property column the design lacks shows empty
  cells.

Code: `core/model/src/drawing/template_def.rs` (`TableFormat`,
`TableFormats`), `core/model-api/src/drawing_table_formats.rs`,
`TableEdit::whole` (`drawing_tables.rs`), `add_drawing_annotation`'s
table start (`drawing_annotations.rs`). Tests:
`core/model-tests/drawing/src/template_table_formats_5676_tests.rs`. The
application: [app/COMMANDS.md](../../../../app/COMMANDS.md#drawings-table-formats-kept-in-the-sheet-template-mitcad5676).

## Notes on sheet geometry, snapping drags

**`add_drawing_annotation`** without a `view`, on a `sheet`, of the type
`note` or `balloon`, takes one drawn pick or sheet point: a point (a
line's or an arc's end, a circle's center) or a line, an arc or a circle
whole. Its arrow goes on the point, or on a line's middle; `at` is
where the note's text or the balloon's circle goes.

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "sheet": 0,
 "type": "note", "picks": [{"item": 3, "point": "end"}], "at": [25, 85],
 "text": "CHECK"}
```

A new dimension's placing click (`drawing_snap` of an
`add_drawing_annotation` without a view) snaps to the same spacing when
Snap to Grid is off and the click is not free.

## Centered dimension text on the grid

What follows it, with the `on_grid` of
[`add_drawing_annotation`](#add_drawing_annotation) and
[`edit_drawing_annotation`](#edit_drawing_annotation):

| With `on_grid` | Fields | Result |
|---|---|---|
| `add_drawing_annotation` | `at`, `on_grid` | placed so, in place of the text's slide along the line; every text of a `series` in the middle, the first line on the grid, the others from it as always |
| `edit_drawing_annotation` | `move` (or `at`), `on_grid` | dragged (placed) so |
| `edit_drawing_annotation` | `picks`, `on_grid` | re-attached: from where its line is with the new picks |

## An outline around a dimension's value

- Taken by a linear, an angle, a radius, a diameter and an ordinate
  dimension, of a view or of what is drawn on the sheet; anything else
  refuses it (`only a dimension has an inspection outline around its
  value`). `add_drawing_annotation` takes it, `edit_drawing_annotation`
  sets it with `true` and removes it with `false`, one undo step. A
  dimension re-attached as another type keeps it.

## Near and far sides of two rounds

A linear dimension measures between two circles, arcs or round faces to the
near or the far side of each, chosen apart: from the top of one arc to the
top of another, a wall between concentric circles, the overall height of
two holes. A pick of a round picked whole keeps its side in `tangent`:

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "view": 1, "type": "linear",
 "picks": [{"body": "F2.b0", "edge": "E{F2:side(c5)|F2:end}",
            "tangent": {"side": "near", "toward": [0, 1, 0]}},
           {"body": "F2.b0", "edge": "E{F2:side(c6)|F2:end}",
            "tangent": {"side": "far", "toward": [0, 1, 0]}}],
 "along": "vertical", "at": [260, 160]}
```

## Parameter tables on drawings

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "sheet": 0, "type": "parameter_table",
 "at": [20, 250], "parameter_table": {"rows": "chosen", "parameters": ["length", "material"]},
 "table": {"columns": ["name", "value"], "title": "DATA"}}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 1,
 "parameter_table": {"rows": "all"}}
```

- `parameter_table`: which parameters it lists; what is given changes.
  - `rows`: `user` (default: the user parameters, a linked design's among
    them, as Edit Parameters lists them), `published` (those published in
    Edit Parameters; `favorites` is read as its other name), `all` (the
    model's own, `d1`, …, too) or `chosen`.
  - `parameters`: the chosen parameters' names, all of them. A name the
    design does not have is refused. Given to `add_drawing_annotation`
    without `rows`, they are the rows. Kept while `rows` is another one.
