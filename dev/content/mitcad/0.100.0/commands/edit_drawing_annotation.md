{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_drawing_annotation",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_drawing_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_drawing_annotation.json)

Drawing annotations' commands and queries \> \`edit\_drawing\_annotation\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_drawing_annotation.json)

## Native command JSON Schema

Changes an annotation; what is given changes, null sets a field back to its default. Its reference: model\_reference \{"command": "edit\_drawing\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` annotation ` | ` integer ` | Yes | The annotation by its id |  |
| ` cmd ` | ` "edit_drawing_annotation" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` add_missing_balloons ` | ` boolean ` | No | Given alone on a parts list: a balloon on each of its rows that no balloon of its view shows (hidden ones count), placed as its balloons are and clear of every balloon's circle, in one undo step; the result lists their ids (balloons) and the rows left without one (unfilled: item and reason, no\_edge, other\_list or no\_room) | default: ` false ` |
| ` along ` | ` string ` | No | A linear dimension's direction; parallel\_to\_edge and perpendicular\_to\_edge measure the picks' distance projected along or square to the straight edge given as reference (an ordinate takes horizontal or vertical only) | enum: ` ["horizontal", "vertical", "aligned", "parallel_to_edge", "perpendicular_to_edge"] ` |
| ` angle ` | ` integer ` | No | A hatch's angle, degrees | enum: ` [45, 135] ` |
| ` angular_spacing ` | ` boolean ` | No | On that line, how the holes are spaced: EQSP all the way round, else the angle between neighbors |  |
| ` arrows ` | ` string \| null ` | No | A linear, a diameter's or an angle's arrows inside pointing out or outside pointing in; null: Auto, outside where the line or the circle is too small for two arrows | enum: ` ["inside", "outside", null] ` |
| ` at ` | ` array ` of (` number `) | No | Its dimension line or text through this point; a text note's new place: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` center_text ` | ` boolean ` | No | Center Text: a linear dimension's text back in the middle between its extension lines, and the middle of its line on the grid while Snap to Grid and Center Dimension Text are on | default: ` false ` |
| ` color ` | ` string \| null ` | No | An annotation's, a text's, a surface finish symbol's or a table's own color on the sheet and in the exported files (its lines, arrows and grid; its texts too while text\_color is left out); null: Auto, the sheet's ink. A line, an arc, a hatch or a text drawn in a view takes none | enum: ` ["red", "yellow", "green", "cyan", "blue", "magenta", "gray", null] ` |
| ` custom_table_edit ` | ` object ` | No | A custom table's change in one undo step: insert\_row, insert\_column, remove\_row or remove\_column (one, by index), then columns \[\{index, width, align\}\], rows \[\{index, height\}\] and cells \[\{row, column, text, align (null: the column's), style (null: Normal)\}\] (model\_reference \{"section": "Text styles and custom tables on drawings"\}) |  |
| ` edge_break ` | ` object ` | No | An edge break symbol's type of edge and signed limits as a whole (model\_reference \{"section": "Edge break symbols on drawing views"\}) |  |
| ` finish ` | ` object \| null ` | No | A surface finish symbol; null removes it |  |
| ` format ` | ` object ` | No | What of its value's format changes (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` frame ` | ` object ` | No | A feature control frame (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` height ` | ` number \| null ` | No | Its letters' height, mm (null: the drawing's); null sets it back to its default |  |
| ` hidden ` | ` boolean ` | No | An annotation on a view hidden on the sheet (kept, not drawn, exported or printed), or shown again |  |
| ` hide_end ` | ` string \| null ` | No | One end hidden, its arrow and extension line: a linear's, a diameter's or a radius's seen from the side, by the picks' order (the drawing query's end\_names names them as the sheet shows them); null: both shown again | enum: ` ["first", "second", null] ` |
| ` inspection ` | ` object ` | No | An inspection balloon's cells typed in the tables by the columns' keys (\{name: Shaft bore\}; null clears one: name, dimension and tolerance where the annotation writes none, own:\<column\>); or an inspection table's own\_columns (all their names) and sign\_off (the final sign-off row) (model\_reference \{"section": "Inspection balloons and tables"\}) |  |
| ` inspection_outline ` | ` boolean ` | No | A rounded outline around a dimension's value, its tolerance and its own texts, whatever the inspection balloons |  |
| ` letter ` | ` string ` | No | A datum label's letter |  |
| ` line_offset ` | ` number \| null ` | No | Its dimension line's offset, mm; null sets it back to its default |  |
| ` move ` | ` array ` of (` number `) | No | Its line or text moved by this (a drag): \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` notebook_page ` | ` object ` | No | What changes of a page of the Notebook on a sheet: page, section (null: the whole page) and size (the frame's \[width, height\], mm); its words are changed with edit\_page (model\_reference \{"section": "Pages of the Notebook on drawings"\}) |  |
| ` on_grid ` | ` boolean ` | No | With move, at or picks: while the drawing's Snap to Grid and Center Dimension Text are on, a linear dimension keeps its text in the middle between its extension lines, the middle of its line on its view's grid; a move clearly beyond an extension line keeps the text there | default: ` false ` |
| ` parameter_table ` | ` object ` | No | Which parameters a parameter table lists: rows (user, published, all or chosen) and parameters (the chosen ones' names, all of them) (model\_reference \{"section": "Parameter tables on drawings"\}) |  |
| ` pattern ` | ` string \| null ` | No | A line's or an arc's pattern; a center mark's or a centerline's own (null: Auto, the drawing's) | enum: ` ["continuous", "dashed", "chain", "phantom", null] ` |
| ` pen ` | ` string ` | No | A line's or an arc's pen by its older name | enum: ` ["thin", "thick", "extra_thick", "hidden", "chain"] ` |
| ` picks ` | ` array ` of (` object \| array `) | No | What it is attached to: picks of model topology seen in the view (\{"body", "occurrence", "edge" or "face", "point": start\|end\|center, "leg": on an angled section the leg it is on, from 1 after the first bend, ...\}, as the drawing\_pick query answers), or sheet points \[x, y\] (mm) where the nearest pick of the view is found |  |
| ` pitch_circle ` | ` boolean ` | No | A hole callout's extra line with the diameter of the circle its holes lie on (@ Ø190 PCD; Ø190 B.C. under ASME) |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | No | A line's or an arc's points, as when it was added |  |
| ` reach ` | ` object \| null ` | No | A center mark's or a centerline's ends, paper mm, signed (positive runs on, negative stops short, 0 where it always ended): a line's or an arc's start and end, a cross's left, right, top and bottom arms; each given changes; with linked (Link Ends) an end given moves its opposite by as much; null: all 0, not linked |  |
| ` rectangle ` | ` array ` of (` array ` of (` number `)) | No | Given on any side of a rectangle drawn with type rectangle: its first and third corner on the sheet, mm; all four sides drawn anew along the sheet's axes in one step, each keeping its id and pen; with refs alone (four, one per corner, in a view) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` reference ` | ` object \| array ` | No | A new reference edge with along parallel\_to\_edge or perpendicular\_to\_edge: a straight edge of the same view, picked whole (\{"body", "edge"\}) or a sheet point \[x, y\] on it; along set to horizontal, vertical or aligned drops the one it has |  |
| ` refs ` | ` array ` of (` object \| null `) | No | With points: what a line's or an arc's points refer to, one per point (a pick or null); without it a point left where it was keeps its reference and one moved drops it |  |
| ` reverse_a ` | ` boolean ` | No | An angle's sector: its first line's ray from the corner away from the pick's far end (along the line's extension) |  |
| ` reverse_b ` | ` boolean ` | No | An angle's sector: its second line's ray from the corner away from the pick's far end |  |
| ` slide ` | ` array ` of (` number `) | No | A datum label's triangle, a frame's arrow, a finish symbol's tip, a weld symbol's arrow, or a note's or a balloon's arrowhead dragged by this: its tip slides along its pick (on a straight edge past its ends too, but a note's and a balloon's): \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` spacing ` | ` number ` | No | A hatch's spacing, paper mm, 0.5 to 20 |  |
| ` style ` | ` object \| null ` | No | A text's or a note's Bold, Italic and Underline as a whole (bold, italic, underline: true); null: Normal (model\_reference \{"section": "Text styles and custom tables on drawings"\}) |  |
| ` supplementary ` | ` boolean ` | No | An angle measures its supplementary angle (Flip to Supplementary Angle): one of its rays reversed, the one whose sector lies nearer its value; not with reverse\_a or reverse\_b | default: ` false ` |
| ` table ` | ` object ` | No | A hole table's, a parts list's, a bend table's or a parameter table's settings; split\_rows, repeat\_header, split\_side and split\_gap split a long table into blocks side by side (model\_reference \{"section": "Tables on drawing views"\}) |  |
| ` terminator ` | ` string \| null ` | No | A datum label's terminator; null: by its pick | enum: ` ["triangle", "dot", null] ` |
| ` text ` | ` string ` | No | Its words |  |
| ` text_align ` | ` string \| null ` | No | A note's Alignment: where its lines stand in its text's box; null: Auto, at its leader's end | enum: ` ["left", "center", "right", null] ` |
| ` text_color ` | ` string \| null ` | No | Its texts' color apart from its lines (a table's cells' texts): auto for the sheet's ink or a color; null: Same as Color. Not on a center mark, a centerline or an edge extension, which write no text | enum: ` ["auto", "red", "yellow", "green", "cyan", "blue", "magenta", "gray", null] ` |
| ` text_offset ` | ` array \| null ` | No | Its text's offset \[x, y\], mm; null sets it back |  |
| ` text_width ` | ` number \| null ` | No | A note's Width, paper mm, 5 to 1500: its lines are broken between words to fit it; null: as wide as its text; null sets it back to its default |  |
| ` tolerance ` | ` object \| null ` | No | Its tolerance; null removes it (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` type ` | ` string ` | No | With picks, re-attached: a linear, angle, radius or diameter dimension's new type; dimension lets its picks choose it as a new one's (one circle its diameter, one arc its radius, one straight edge its length, two edges not parallel an angle, any other two a linear one); the settings the new type has stay | enum: ` ["dimension", "linear", "angle", "radius", "diameter"] ` |
| ` view ` | ` integer ` | No | With picks, re-attached: the view of its sheet the picks are on; another than its own moves the annotation to it in the same step (its id and settings kept) |  |
| ` weld ` | ` object ` | No | A weld symbol's welds, sizes and tail as a whole (model\_reference \{"section": "Weld symbols on drawing views"\}) |  |
| ` width ` | ` string ` | No | A line's or an arc's width | enum: ` ["thin", "thick", "extra_thick"] ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` move `

- ` Array item ` — ` number `

### Structure: ` picks `

- ` Array item ` — ` object \| array `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` reach `

- ` bottom ` — ` number `
- ` end ` — ` number `
- ` left ` — ` number `
- ` linked ` — ` boolean `
- ` right ` — ` number `
- ` start ` — ` number `
- ` top ` — ` number `

### Structure: ` rectangle `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` refs `

- ` Array item ` — ` object \| null `

### Structure: ` slide `

- ` Array item ` — ` number `

### Structure: ` text_offset `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "annotation": 3,
    "cmd": "edit_drawing_annotation",
    "drawing": "D1",
    "move": [
      5,
      0
    ]
  },
  {
    "annotation": 4,
    "cmd": "edit_drawing_annotation",
    "drawing": "D1",
    "height": null,
    "text": "2x"
  },
  {
    "add_missing_balloons": true,
    "annotation": 6,
    "cmd": "edit_drawing_annotation",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes an annotation; what is given changes, null sets a field back to its default. Its reference: model_reference {\"command\": \"edit_drawing_annotation\"}.",
  "examples": [
    {
      "annotation": 3,
      "cmd": "edit_drawing_annotation",
      "drawing": "D1",
      "move": [
        5,
        0
      ]
    },
    {
      "annotation": 4,
      "cmd": "edit_drawing_annotation",
      "drawing": "D1",
      "height": null,
      "text": "2x"
    },
    {
      "add_missing_balloons": true,
      "annotation": 6,
      "cmd": "edit_drawing_annotation",
      "drawing": "D1"
    }
  ],
  "properties": {
    "add_missing_balloons": {
      "default": false,
      "description": "Given alone on a parts list: a balloon on each of its rows that no balloon of its view shows (hidden ones count), placed as its balloons are and clear of every balloon's circle, in one undo step; the result lists their ids (balloons) and the rows left without one (unfilled: item and reason, no_edge, other_list or no_room)",
      "type": "boolean"
    },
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
      "description": "A hatch's angle, degrees",
      "enum": [
        45,
        135
      ],
      "type": "integer"
    },
    "angular_spacing": {
      "description": "On that line, how the holes are spaced: EQSP all the way round, else the angle between neighbors",
      "type": "boolean"
    },
    "annotation": {
      "description": "The annotation by its id",
      "type": "integer"
    },
    "arrows": {
      "description": "A linear, a diameter's or an angle's arrows inside pointing out or outside pointing in; null: Auto, outside where the line or the circle is too small for two arrows",
      "enum": [
        "inside",
        "outside",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "at": {
      "description": "Its dimension line or text through this point; a text note's new place: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "center_text": {
      "default": false,
      "description": "Center Text: a linear dimension's text back in the middle between its extension lines, and the middle of its line on the grid while Snap to Grid and Center Dimension Text are on",
      "type": "boolean"
    },
    "cmd": {
      "const": "edit_drawing_annotation"
    },
    "color": {
      "description": "An annotation's, a text's, a surface finish symbol's or a table's own color on the sheet and in the exported files (its lines, arrows and grid; its texts too while text_color is left out); null: Auto, the sheet's ink. A line, an arc, a hatch or a text drawn in a view takes none",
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
    "custom_table_edit": {
      "description": "A custom table's change in one undo step: insert_row, insert_column, remove_row or remove_column (one, by index), then columns [{index, width, align}], rows [{index, height}] and cells [{row, column, text, align (null: the column's), style (null: Normal)}] (model_reference {\"section\": \"Text styles and custom tables on drawings\"})",
      "type": "object"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "edge_break": {
      "description": "An edge break symbol's type of edge and signed limits as a whole (model_reference {\"section\": \"Edge break symbols on drawing views\"})",
      "type": "object"
    },
    "finish": {
      "description": "A surface finish symbol; null removes it",
      "type": [
        "object",
        "null"
      ]
    },
    "format": {
      "description": "What of its value's format changes (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "frame": {
      "description": "A feature control frame (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "height": {
      "description": "Its letters' height, mm (null: the drawing's); null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "hidden": {
      "description": "An annotation on a view hidden on the sheet (kept, not drawn, exported or printed), or shown again",
      "type": "boolean"
    },
    "hide_end": {
      "description": "One end hidden, its arrow and extension line: a linear's, a diameter's or a radius's seen from the side, by the picks' order (the drawing query's end_names names them as the sheet shows them); null: both shown again",
      "enum": [
        "first",
        "second",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "inspection": {
      "description": "An inspection balloon's cells typed in the tables by the columns' keys ({name: Shaft bore}; null clears one: name, dimension and tolerance where the annotation writes none, own:<column>); or an inspection table's own_columns (all their names) and sign_off (the final sign-off row) (model_reference {\"section\": \"Inspection balloons and tables\"})",
      "type": "object"
    },
    "inspection_outline": {
      "description": "A rounded outline around a dimension's value, its tolerance and its own texts, whatever the inspection balloons",
      "type": "boolean"
    },
    "letter": {
      "description": "A datum label's letter",
      "type": "string"
    },
    "line_offset": {
      "description": "Its dimension line's offset, mm; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "move": {
      "description": "Its line or text moved by this (a drag): [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "notebook_page": {
      "description": "What changes of a page of the Notebook on a sheet: page, section (null: the whole page) and size (the frame's [width, height], mm); its words are changed with edit_page (model_reference {\"section\": \"Pages of the Notebook on drawings\"})",
      "type": "object"
    },
    "on_grid": {
      "default": false,
      "description": "With move, at or picks: while the drawing's Snap to Grid and Center Dimension Text are on, a linear dimension keeps its text in the middle between its extension lines, the middle of its line on its view's grid; a move clearly beyond an extension line keeps the text there",
      "type": "boolean"
    },
    "parameter_table": {
      "description": "Which parameters a parameter table lists: rows (user, published, all or chosen) and parameters (the chosen ones' names, all of them) (model_reference {\"section\": \"Parameter tables on drawings\"})",
      "type": "object"
    },
    "pattern": {
      "description": "A line's or an arc's pattern; a center mark's or a centerline's own (null: Auto, the drawing's)",
      "enum": [
        "continuous",
        "dashed",
        "chain",
        "phantom",
        null
      ],
      "type": [
        "string",
        "null"
      ]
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
      "description": "A hole callout's extra line with the diameter of the circle its holes lie on (@ Ø190 PCD; Ø190 B.C. under ASME)",
      "type": "boolean"
    },
    "points": {
      "description": "A line's or an arc's points, as when it was added",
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
    "reach": {
      "description": "A center mark's or a centerline's ends, paper mm, signed (positive runs on, negative stops short, 0 where it always ended): a line's or an arc's start and end, a cross's left, right, top and bottom arms; each given changes; with linked (Link Ends) an end given moves its opposite by as much; null: all 0, not linked",
      "properties": {
        "bottom": {
          "type": "number"
        },
        "end": {
          "type": "number"
        },
        "left": {
          "type": "number"
        },
        "linked": {
          "type": "boolean"
        },
        "right": {
          "type": "number"
        },
        "start": {
          "type": "number"
        },
        "top": {
          "type": "number"
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "rectangle": {
      "description": "Given on any side of a rectangle drawn with type rectangle: its first and third corner on the sheet, mm; all four sides drawn anew along the sheet's axes in one step, each keeping its id and pen; with refs alone (four, one per corner, in a view)",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "reference": {
      "description": "A new reference edge with along parallel_to_edge or perpendicular_to_edge: a straight edge of the same view, picked whole ({\"body\", \"edge\"}) or a sheet point [x, y] on it; along set to horizontal, vertical or aligned drops the one it has",
      "type": [
        "object",
        "array"
      ]
    },
    "refs": {
      "description": "With points: what a line's or an arc's points refer to, one per point (a pick or null); without it a point left where it was keeps its reference and one moved drops it",
      "items": {
        "type": [
          "object",
          "null"
        ]
      },
      "type": "array"
    },
    "reverse_a": {
      "description": "An angle's sector: its first line's ray from the corner away from the pick's far end (along the line's extension)",
      "type": "boolean"
    },
    "reverse_b": {
      "description": "An angle's sector: its second line's ray from the corner away from the pick's far end",
      "type": "boolean"
    },
    "slide": {
      "description": "A datum label's triangle, a frame's arrow, a finish symbol's tip, a weld symbol's arrow, or a note's or a balloon's arrowhead dragged by this: its tip slides along its pick (on a straight edge past its ends too, but a note's and a balloon's): [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "spacing": {
      "description": "A hatch's spacing, paper mm, 0.5 to 20",
      "type": "number"
    },
    "style": {
      "description": "A text's or a note's Bold, Italic and Underline as a whole (bold, italic, underline: true); null: Normal (model_reference {\"section\": \"Text styles and custom tables on drawings\"})",
      "type": [
        "object",
        "null"
      ]
    },
    "supplementary": {
      "default": false,
      "description": "An angle measures its supplementary angle (Flip to Supplementary Angle): one of its rays reversed, the one whose sector lies nearer its value; not with reverse_a or reverse_b",
      "type": "boolean"
    },
    "table": {
      "description": "A hole table's, a parts list's, a bend table's or a parameter table's settings; split_rows, repeat_header, split_side and split_gap split a long table into blocks side by side (model_reference {\"section\": \"Tables on drawing views\"})",
      "type": "object"
    },
    "terminator": {
      "description": "A datum label's terminator; null: by its pick",
      "enum": [
        "triangle",
        "dot",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "text": {
      "description": "Its words",
      "type": "string"
    },
    "text_align": {
      "description": "A note's Alignment: where its lines stand in its text's box; null: Auto, at its leader's end",
      "enum": [
        "left",
        "center",
        "right",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "text_color": {
      "description": "Its texts' color apart from its lines (a table's cells' texts): auto for the sheet's ink or a color; null: Same as Color. Not on a center mark, a centerline or an edge extension, which write no text",
      "enum": [
        "auto",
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
    "text_offset": {
      "description": "Its text's offset [x, y], mm; null sets it back",
      "items": {
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "text_width": {
      "description": "A note's Width, paper mm, 5 to 1500: its lines are broken between words to fit it; null: as wide as its text; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "tolerance": {
      "description": "Its tolerance; null removes it (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": [
        "object",
        "null"
      ]
    },
    "type": {
      "description": "With picks, re-attached: a linear, angle, radius or diameter dimension's new type; dimension lets its picks choose it as a new one's (one circle its diameter, one arc its radius, one straight edge its length, two edges not parallel an angle, any other two a linear one); the settings the new type has stay",
      "enum": [
        "dimension",
        "linear",
        "angle",
        "radius",
        "diameter"
      ],
      "type": "string"
    },
    "view": {
      "description": "With picks, re-attached: the view of its sheet the picks are on; another than its own moves the annotation to it in the same step (its id and settings kept)",
      "type": "integer"
    },
    "weld": {
      "description": "A weld symbol's welds, sizes and tail as a whole (model_reference {\"section\": \"Weld symbols on drawing views\"})",
      "type": "object"
    },
    "width": {
      "description": "A line's or an arc's width",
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
    "annotation"
  ],
  "title": "edit_drawing_annotation",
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

Drawing annotations' commands and queries > `edit_drawing_annotation`

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_annotation` | `drawing`, `annotation`, and what changes: `move` (`[dx, dy]`, a drag on the sheet), `shift`, `slide` (a leader's tip along its pick), `at`, `picks` (re-attached), `type` and `view` (with `picks`), `along`, `reference` (a new edge for `parallel_to_edge` and `perpendicular_to_edge`), `format` (the fields that change; `null` back to the default), `tolerance` (`null`: none), `text`, `height`, `letter`, `frame`, `finish`, `weld`, `edge_break`, `terminator`, `line_offset`, `text_offset` (`null`: the default), `text_width`, `text_align` (a note's box, below), `arrows` (`null`: Auto), `reverse_a`, `reverse_b`, `supplementary`, `reach`, `pattern`, `color`, `hidden`, `table`, `parameter_table`, `add_missing_balloons`, `points`, `refs`, `pen`, `width`, `angle`, `spacing`; a text note's `text`, `at`, `move`, `height` | `drawing`, `annotation`, a slide's `warning`, `add_missing_balloons`' `balloons` and `unfilled`; undo step `Move dimension 3 of Drawing1` (a move alone) or `Edit dimension 3 of Drawing1` |

## Update Link's preview and Re-attach

A drawing's annotation takes its new pick through
`edit_drawing_annotation`'s `picks`, its format, tolerance, place and
texts kept.

## Drawing settings

A value out of its range or not one of its values is refused in words.
`add_drawing_annotation` and `edit_drawing_annotation` take `height` for
every annotation (`null`: the drawing's again). File: the drawing's
`defaults` (`decimals`, `text_height`, `standard`, …) and an annotation's
`height`, each left out when none.

### Views > Hidden views

**Hidden, kept.** `edit_drawing_view` with `"hidden": true` hides a view
on its sheet, `false` shows it again; `edit_drawing_annotation` with
`hidden` does the same for an annotation on a view (dimensions, centre
marks, notes, symbols, tables, balloons). Alone, the undo step is `Hide
view 3 of Drawing1`, `Show view 3 of Drawing1`, `Hide dimension 4 of
Drawing1`, `Show note 5 of Drawing1`; with other fields it is the edit's
(`Edit view 3 of Drawing1`). Hiding or showing projects nothing and
recomputes nothing, and an annotation is hidden without its view being
worked out (so one whose view cannot be drawn hides too). A text note on
the sheet and a line, an arc or a text drawn on the sheet or in a view
are not hidden (`a text note has a text, a place and a height only`,
`only an annotation on a view is hidden or shown again`). Nothing is
removed: the view keeps its place, scale, style, subject, breaks, label,
annotations and the views from it; the annotation its picks and places.
The design file writes `"hidden": true` on them (left out when shown); a
MitCad version without the field refuses such a file.

### Local sections > Linked sketched boundaries

- **Edits follow:** every drawing change (`set_drawing`) makes a linked
  boundary's `sides` again of its lines and arcs when one of them changed
  (`edit_drawing_annotation` `points`, a move, a turn of the view): the
  loop of those lines and arcs only, from the first, their ends joining
  within 0.5 mm of paper as when picked. Lines drawn after it do not
  change it, even where they branch from it. While the lines and arcs do
  not close it (a corner moved by editing one line after the other) the
  local section keeps the sides it had, and follows again once they close.
  A change of anything else (a view's scale) leaves it as it is.

## Line styles in drawing views

**The long dash double dotted pattern.** Every pattern choice takes
`phantom` (ISO 128 type 05, the phantom line: 12, 1.5, 0.5, 1.5, 0.5,
1.5 mm), the lines and arcs drawn by hand too (`add_drawing_annotation`,
`edit_drawing_annotation`;
[Lines, arcs, texts and centre patterns](#lines-arcs-texts-and-centre-patterns)),
written as `width` and `pattern` in files. Pens of the `drawing` query:
`phantom`, `phantom_thick`, `phantom_extra_thick`.

### Shaded drawing views > A dragged balloon's preview

`drawing_snap` of a balloon's drag (`edit_drawing_annotation` with its
`move`) answers its `preview` as for a dimension or a hole callout: the
balloon's group where the drag puts it (its circle with its number, the
row's of the sheet's first parts list that lists its pick, its own view's
lists first, `?` when none does, and its leader from its anchor) and its
box. Off the grid the drag is not snapped (`snapped: false`, `move` as
given, its `text_offset`); on the grid it is snapped, with the preview.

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

### Lines, arcs, texts and centre patterns > Centre marks' and centrelines' ends and pattern

A `center_mark` or `centerline` added by hand takes a reach and a pattern
of its own: `edit_drawing_annotation`'s `reach`, an object of signed paper
mm, each end given changing and the others staying: a line's or an arc's
`start` and `end` (a centerline's first and second end by its picks,
between parallel edges along the first edge's direction; a curved slot's
arc its counter-clockwise start and its end, along the arc; a round
face's axis seen from the side from its start), a cross's `left`,
`right`, `top` and `bottom` arms on the sheet's axes it draws them along.
Positive runs the end on beyond its default end (the circle's rim or the
line's last pick and 2.5 mm), negative stops it short, 0 is the default
end. `linked` (Link Ends, off by default) is stored with them: an end
given while it is on moves the opposite end on its axis (start with end,
left with right, top with bottom) by as much, unless that one is given
too. `reach: null` sets every end back to 0 and Link Ends off. `pattern`
sets its pattern (`continuous`, `dashed`, `chain`, `phantom`, narrow);
`null` is Auto, the drawing's `center_pattern`, else long dash dotted (a
small circle's cross is continuous). They are stored as the annotation's
`reach` (its non-zero ends and `linked`) and `pattern`, left out when
unset; the `drawing` query's annotation entries list them. The drawing's
`center_reach` is added to every end ([Drawing settings](#drawing-settings)).

### Snap to Grid > What `drawing_snap` snaps

The commands place exactly where they are told; the `drawing_snap` query
([Dimension spacing](drawing-annotations.md#dimension-spacing)) says where
a placing click or a drag snaps. While the drawing's `snap_grid` is on and
the query is not `free`:

- `edit_drawing_annotation` with its `move`: the annotation's placing
  point (`mitcad_model_drawing::annotate::placing_point`: a dimension's
  line under its text, an ordinate's end, a leader's text, a table's
  place) to the grid point nearest where the drag takes it, a text note's
  or a text's place likewise. A note's, a datum label's, a frame's, a hole
  callout's or an edge break symbol's leader snaps to 45 degrees where it
  would, its text then moved along the leader to the grid's line across
  it (`angle` and `grid` in the answer; only `angle` where the leader
  would not keep its angle so). The answer's `move` is the drag that puts
  it there, with `snapped` and `grid`.

Several selected items dragged together are moved by one snap, the one of
the item the drag starts on: the application asks `drawing_snap` for that
view's or annotation's `move` and gives the answer's `move` to every
`edit_drawing_view` and `edit_drawing_annotation` of the selection (an
annotation whose view moves with the selection keeps its place on its
view's grid and is not asked).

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

**Datum letters** are one set for the model and its drawings: a datum
label of a drawing takes the first letter that neither the model's nor
any drawing's datum labels have and no frame refers to (the model's
[`next_datum_letter`](#next_datum_letter), which counts the drawings'
too), and a letter in use anywhere is refused (`datum A exists: DatumA`,
`datum B exists: a datum label of Drawing1`), in the model as on a
drawing. An edit that keeps an annotation's letter is no new claim (a file
where two drawings share a letter edits as it is). A copy of a component
(Paste New, Insert Component as a copy) gives its drawings' datum labels
the next free letters where theirs are in use in the design, and their
frames refer to the new letters. A datum's new letter reaches every frame
that refers to its old one, in the same undo step: a model datum's
(`edit_annotation` with `letter`) the model's frames and every
drawing's, a drawing datum's (`edit_drawing_annotation` with `letter`)
its own drawing's frames, the other drawings' and the model's. A frame,
of the model or of a drawing, warns of a datum no label has only when
neither the model nor any drawing has that label.

#### Annotations on drawing views > Dimensions > Angles

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "view": 1, "type": "angle", "picks": [[150, 165], [158, 163]], "at": [166, 163]}
{"cmd": "add_drawing_annotation", "drawing": "D1", "view": 1, "type": "angle", "picks": [[150, 165], [158, 163]], "reverse_a": true}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 3, "supplementary": true}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 3, "reverse_a": false, "reverse_b": true}
```

#### Annotations on drawing views > Dimensions > Arrows inside or outside

- **`arrows`**: `"inside"` or `"outside"`, kept in the file (left out for
  Auto). Taken by a linear dimension (horizontal, vertical or aligned), a
  diameter (seen end on or from the side) and an angle; anything else
  refuses it (`only a linear, a diameter or an angle dimension has its
  arrows inside or outside by choice`; a text note: `a text note has a
  text, a place and a height only`). `edit_drawing_annotation` sets it or
  sets it back to Auto (`"arrows": null`), one undo step (`Edit dimension
  3 of Drawing1`); other edits keep it. An ASME dimension on an upright
  line too short for its value (its value on an elbow) set to Inside keeps
  the line run on from its end to the elbow. An angle set to Outside has
  its arrows beyond the arc's ends, pointing in, the arc run on past each;
  where that run-on would close the arc into a circle, its arrows stay
  inside.

### Annotations on drawing views > Leaders and symbols

**Sliding the tip** (`edit_drawing_annotation`'s `slide`, `[dx, dy]`, a
drag on the sheet), for a datum label's triangle, a frame's arrow, a
surface finish symbol's tip, a weld symbol's arrow and a note's or a
balloon's arrow (any other annotation refuses it: `a … has no tip to slide
along its edge: a datum label's triangle, a feature control frame's arrow,
a surface finish symbol's tip, a weld symbol's arrow and a note's or a
balloon's arrow slide`): the tip moves to the pick's point nearest where
the drag takes it, clamped to the pick's ends (`at` and `tip_along` then
that point's), so it keeps its place along the edge when the model or the
view changes.

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 7, "slide": [0, 5]}
→ {"drawing": "D1", "annotation": 7, "warning": "the arrow is on a point and cannot slide"}
```

**Datum labels.** `terminator`: `"triangle"` or `"dot"` (a filled dot, 1
mm radius, the leader from its middle), given on `add_drawing_annotation`
and `edit_drawing_annotation` (`null`: the default); left out, a dot on a
face picked face on and a triangle on anything else. Only a datum label
has one.

**Surface finish symbols** (ISO 1302). `finish` takes `process` (`any`,
`removal`, `no_removal`), `text` (the requirement, `Ra 1.6`), `rotation`
(degrees counter-clockwise from upright, a whole turn at most either way)
and `stand` (`"left"` or `"right"`: the side of its pick it stands on, by
the pick's own direction at the tip as its view shows it: an edge's from
its start to its end, a circle's counter-clockwise, a round face's outline
along its axis). Without `rotation`, a symbol with a `stand` rises square
to its pick at its tip on that side; with `rotation` it is turned so on
the sheet whatever its pick (and turns with its view when the view is
rotated); without either (a finish on a point, one of an older file) it
stands upright. Its requirement reads from the bottom or the right: where
it would read from the top or the left, the symbol is drawn mirrored, its
long leg on the other side. A new symbol on a view gets its `stand`
unless the command gives `rotation` or `stand`: the side its symbol was
placed to when `at` puts it off its tip, else the side where the view
shows no material 1 mm of paper from the tip (inside a section's cut
face, or inside a planar face the view sees face on), else, where both
sides or neither show material, the side away from the view's middle;
none on a pick that runs no way (a point). It is worked out again when the
symbol's `picks` change and when an edit leaves its `finish` with neither
`rotation` nor `stand`. **On the sheet**: `"type": "finish"` with no
`view` makes a symbol of the sheet (a general requirement, a legend's
symbol): `sheet` (0), `at` (its root, sheet mm), `finish` (`process`,
`text`, `rotation`; no `stand`), `height`; no picks, points, pen or
`text` (`a surface finish symbol has no text of its own: its requirement
is its finish's text`). It is kept as one of the sheet's `notes` with its
`finish` and no `text`; the `drawing` query lists it with `"type":
"finish"`, `"view": null`, its `finish` and its requirement as `label`;
its group is `surface-finish`, upright or turned by its rotation, no
leader. `edit_drawing_annotation` takes its `finish`, `at`, `move` and
`height` (anything else refused, and a `finish` for a text note);
`delete_drawing_annotation` deletes it. Undo steps `Add surface finish
symbol 4 to Drawing1`, `Move surface finish symbol 4 of Drawing1`, `Edit
surface finish symbol 4 of Drawing1`. The application: Surface Finish
clicked on the sheet away from every view adds the sheet's symbol there;
its panel's Rotation (°) row (empty: Auto) sends `finish` with `rotation`;
a drag that starts on a finish symbol's root (its leader's arrow once it
has one) or on a weld symbol's arrow slides the tip.

### Annotations on drawing views > Hole callouts on drawing views

A drawing annotation of the type `hole_callout` writes a hole's size
information on a leader note, picked on the view instead of a hole table:

- **Its arrow**: on a circle seen end on its text is kept from the hole's
  centre, as a diameter dimension's is (`text_offset`: the shoulder from
  the centre, paper mm; stored with `"text_from_center": true`), and the
  arrow lands where the line from the shoulder to the centre crosses the
  circle, so the leader always points at the centre: placed left of the
  hole the arrow is on its left, and a drag of the text (`shift`) takes the
  arrow round the hole; the 45° snap of a leader's drag (`drawing_snap`)
  turns it about the centre. Without `at` its text goes up and right of
  the circle's right side. On a round face seen from the side the arrow
  stays at the pick's point nearest where it was clicked, its text kept
  from it. A callout of an older file (no `text_from_center`) keeps its
  text where it was drawn: its `text_offset` (from where its arrow was) is
  read so when it is drawn, its arrow then pointing at the centre, and
  stored from the centre at its next move. `edit_drawing_annotation`'s
  `text_offset` is from the centre.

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

- **Its own texts** are `format`'s `before`, `after` and `replace`, as a
  dimension's (no `decimals`, `prefix` or `tolerance`, no `text`:
  refused). `before` goes in front of the first line and `after` after the
  last, a space between; a line break in either makes a line of its own
  (the lines of `before` but its last stand above the first line, the
  lines of `after` but its first below the last). A line break at the end
  of `before` puts all its lines above the first line (`"TYP\n"`: `TYP` on
  a line of its own), one at the start of `after` all its lines below the
  last (`"\n2 PLACES"`); `edit_drawing_annotation` keeps such a line
  break, the spaces around it and further empty lines trimmed, and the
  sheet trims each line's spaces and drops empty lines. They are kept
  while the hole's lines change. `replace` puts the drawing's own text
  (its lines split at line breaks) in place of the hole's lines, `before`
  and `after` kept, so that its own words do not follow the hole while
  set; an empty one (`null`) is the hole's lines again.

### Annotations on drawing views > Centre marks, centrelines and extensions

**Ends and pattern of one's own.** A `center_mark` or `centerline` added
by hand takes a reach and a pattern of its own: `edit_drawing_annotation`'s
`reach`, an object of signed paper mm, each end given changing and the
others staying: a line's or an arc's `start` and `end` (a centreline's
first and second end by its picks, between parallel edges along the first
edge's direction; a curved slot's arc its counter-clockwise start and its
end, along the arc; a round face's axis seen from the side from its
start), a cross's `left`, `right`, `top` and `bottom` arms on the sheet's
axes it draws them along. Positive runs the end on beyond where it ends by
default (the circle's rim or the line's last pick and 2.5 mm), negative
stops it short, 0 is the default end. `linked` (Link Ends, off by
default) is stored with them: an end given while it is on moves the
opposite end on its axis (start with end, left with right, top with
bottom) by as much, unless that one is given too. `reach: null` sets every
end back to 0 and Link Ends off. `pattern` sets its pattern
(`continuous`, `dashed`, `chain`, `phantom`, narrow); `null` is Auto, the
drawing's `center_pattern`, else long dash dotted (a small circle's cross
continuous). They are stored as the annotation's `reach` (its non-zero
ends and `linked`) and `pattern`, left out when unset; the `drawing`
query's annotation entries list them. An edit of the ends lays the
annotation out on its picks first and is refused in words where an arm
would end at or behind its centre (`a center mark's arm is shortened past
its center`), a line's ends would meet or pass one another, or an arc's
would (`… past its other end`); every end moves at most 500 mm either way.
A reach or a pattern on another annotation, a pattern of Auto or a reach
on a line or an arc drawn in a view, is refused in words. The undo step is
`Edit <kind> <id> of <drawing>`. The drawing's `center_reach` is added to
every end of the centre marks and centrelines added by hand
([Drawing center line ends, section letters and Drawing
settings](drawing-views.md#drawing-settings)).
The pattern and the colour combine; the SVG, the PDF, the DXF and the DWG
draw the pen the group carries.

### Annotations on drawing views > Lines, arcs, texts, rectangles and hatches

- **A hatch** (`"type": "hatch"`) with a `view`, `at` (a sheet point
  inside the area), `angle` (45 (default) or 135 degrees) and `spacing`
  (paper mm, 0.5 to 20; default 2.5, section hatching's plain one): the
  area of the view around `at` that its visible edges (lines, arcs and
  circles as they are, polylines as lines, B-splines as themselves) and
  its own lines and arcs as drawn close, found with the sketches' region
  finder (`mitcad_model::sketch::regions`): the area the point lies in,
  its holes left out. The point is kept in the view's coordinates and the
  area found again on every draw, so it follows the design. Drawn by
  `hatching::draw` on the hatch pen in its group (`sketch`, `A<id>`), so
  it is in the sheet and in every export and print as section hatching is
  (DXF and DWG on the `HATCH` layer). Where no area closes around the
  point it is `broken: true` with `no closed area lies around its point:
  …` and listed beside the view. `edit_drawing_annotation` takes `angle`,
  `spacing`, `at` and `move`. Refused: on the sheet (`a hatch is drawn in
  a view`), `points`, a pen, a text or a height, a spacing out of range,
  `angle` or `spacing` on anything else. File: `{"type": "hatch", "id": 7,
  "at": [x, y], "angle": 45, "spacing": 2.5}` in a view's `sketch`.

### Annotations on drawing views > Colours, letters and hidden annotations

**Colour.** Every annotation on a view takes a colour of its own
(`AnnotationType::takes_color`): a dimension (`linear`, `angle`,
`radius`, `diameter`, `ordinate`), `hole_callout`, `center_mark`,
`centerline` and `center_pattern`, a leader `note`, the symbols (`datum`, `frame`, `finish`,
`weld`, `edge_break`), a `balloon`, an `edge_extension` and the tables
(`hole_table`, `parts_list`, `bend_table`); so does a text, a surface
finish symbol and a custom table on the sheet (stored as the note's
`color`). An annotation of what is drawn on the sheet takes one too.
`edit_drawing_annotation`'s `color`, one of `red`, `yellow`, `green`,
`cyan`, `blue`, `magenta`, `gray`; `null` sets it back to Auto (the
sheet's ink). It is stored as the annotation's `color` (left out for Auto)
and listed in the `drawing` query's annotation entries, each of which says
whether it takes one (`takes_color`) and a text colour
(`takes_text_color`), what the Drawing panel shows its rows by. A line,
an arc, a hatch or a text drawn in a view or on the sheet keeps its pen in
the sheet's ink and is refused a colour (`only an annotation, a text on
the sheet, a symbol or a table has a color of its own: …`). A table's
colour is its grid's and its texts'; a balloon's its circle's, leader's
and number's; a symbol's its lines', leader's and texts'.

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

**Text colour.** What takes a colour and writes a text
(`AnnotationType::takes_text_color`: all but a centre mark, a centreline,
a centre pattern and an edge extension, which are refused one in words:
`a center mark, a centerline or an edge extension writes no text: …`; a
text, a finish symbol and a table on the sheet take one) has its texts'
colour apart from its lines: `edit_drawing_annotation`'s `text_color`,
`auto` (the sheet's ink) or one of the colours above; `null` sets it back
to Same as Color, its texts in its `color`. Stored as `text_color`, left
out for Same as Color, so files saved before read and write the same.
`color` then paints the lines, extension lines, leaders, arrows and a
table's grid, and the texts too while `text_color` is left out: `"color":
"red", "text_color": "auto"` is a dimension or a note with red lines and
arrows and a black text; a table's `text_color` is its cells' texts'.
A colour or a text colour alone (or with `hidden`)
changes nothing else and is one undo step, `Color <kind> <id> of
<drawing>` (a text on the sheet `Color note <id> of <drawing>`, a custom
table `Color table <id> of <drawing>`), without working the view out, so
a broken annotation takes one too; several annotations are coloured or
reset as one step by running one edit each and `merge_undo` (the Drawing
panel's multiple selection, `Set the color of …` and `Set the text color
of the selected annotations of <drawing>`).
The model's annotations a view brings in and the centre marks and
centrelines a view draws by itself are always in Auto. The annotation's
group on the sheet carries it: the `drawing` query's group has `color`
(`#rrggbb`) when it has one and `text_color` (`#rrggbb`, `#000000` for
Auto) when its texts' ink differs from it, the drag preview's group too,
and the query
(with its geometry) lists the palette as `annotation_colors`: `[{"color":
"red", "rgb": "#ff0000", "index": 1}, …]` in the panel's order, `rgb` the
true colour of the standard colour `index` (1 to 6, gray 8). Every writer
starts from that group (`mitcad_model_drawing::sheet::Group::color` for
its lines and arrows, `Group::text_color` for its texts, set by
`Group::paint`): the
SVG writes its lines' `stroke` and its arrows' `fill` in the colour and
its texts' `fill` in the text colour (Auto writes black lines and texts
without a `fill`); the
PDF sets the stroke and fill colour (`RG`, `rg`) before the group and
black again after it, and a text of another ink in a state of its own
(`q … rg … Q`); the DXF puts its lines and arrow outlines on
layers of their own, `<category>_<COLOR>_<pen's layer>`, and its texts on
`<category>_<TEXT COLOR>_TEXT` (on `TEXT` when the text colour is Auto),
with the category from the group's class
(`DIMENSION`, `HOLE_CALLOUT`, `CENTER_MARK` for centre marks, centrelines
and centre patterns; `NOTE` for a leader note and a text, `DATUM`,
`FEATURE_CONTROL_FRAME`, `SURFACE_FINISH`, `WELD_SYMBOL`,
`EDGE_BREAK_SYMBOL`, `BALLOON`, `EDGE_EXTENSION`, `HOLE_TABLE`,
`PARTS_LIST`, `BEND_TABLE`, `CUSTOM_TABLE`), e.g. `DIMENSION_RED_THIN`,
`CENTER_MARK_BLUE_SECTION_LINE`, `HOLE_CALLOUT_GREEN_TEXT`, each layer of
the colour's index and the pen's line type and line weight, the entities
by layer; the DWG writes that drawing, its entities' colours by layer. An
annotation in Auto stays on the pens' layers and `TEXT`. Code:
`AnnotationColor`, `TextColor`, `ViewAnnotation::color`,
`ViewAnnotation::text_color`, `SheetNote::color` (`annotate_def.rs`),
`paint`, `lay_out`, `lay_out_note` (`annotate.rs`), `svg.rs`, `pdf.rs`,
`dxf.rs` (`annotation_layer`), `group_json`, `annotation_colors_json`
(`drawings.rs`), `color_rows` (`drawing_annotations.rs`). Tests:
`core/model-drawing/src/annotation_color_tests.rs` (the groups and the
four writers, the DWG read back, the new kinds and the text colour),
`core/model-tests/drawing/src/annotation_color_tests.rs` (two dimensions
in two colours, a multiple selection set and reset in one step, save and
reopen, a model and a view change, the exported files read back; a
leader note, a text, the symbols, a balloon and each table kind coloured
and set back, red lines with a black text in every writer). The
panel: [app/COMMANDS.md](../../../../app/COMMANDS-3.md#drawing-annotation-colors-mitcad3188).

**Hidden annotations.** `edit_drawing_annotation` with `"hidden": true`
hides an annotation on a view (dimensions, centre marks, notes, symbols,
tables, balloons), `false` shows it again. Alone, the undo step is `Hide
dimension 4 of Drawing1`, `Show note 5 of Drawing1`; with other fields it
is the edit's. Hiding or showing recomputes nothing, and an annotation is
hidden without its view being worked out (so one whose view cannot be
drawn hides too). A text note on the sheet and a line, an arc or a text
drawn on the sheet or in a view are not hidden (`a text note has a text,
a place and a height only`, `only an annotation on a view is hidden or
shown again`). Nothing is removed: the annotation keeps its picks and
places; the file writes `"hidden": true` (left out when shown). An
annotation not drawn (its own `hidden`, or its view hidden) is listed
among the sheet's `annotations` with `shown: false` (`hidden`: its own
flag), `broken` false and no `box` or `label`, and is not laid out (no
warning about it); a drawn one has `shown: true`, `hidden: false`. The
export and File › Print draw the sheet as the query does, so they leave
hidden items out ([Hidden views and annotations, and the sheets'
contents](drawing-views.md#hidden-views)).

## Edge break symbols on drawing views

- **Edited** (`edit_drawing_annotation`): `edge_break` (the whole
  requirement: what is not given goes), `move`, `at`, `picks`, `height`;
  `Edit edge break symbol 3 of Drawing1`, `Move edge break symbol 3 of
  Drawing1`.

## Weld symbols on drawing views

- **Edited** (`edit_drawing_annotation`): `weld` (the whole symbol: what
  is not given goes), `move`, `at`, `picks`, `height`, `slide` (its
  arrow along its pick); `Edit weld symbol 3 of Drawing1`, `Move weld
  symbol 3 of Drawing1`.

## Tables on drawing views

`edit_drawing_annotation` takes `table` with what changes, `picks` (a
hole table's origin; `[]`: none), and `move` or `at` (a table's place on
the sheet: whatever its picks), and for a parts list
`add_missing_balloons` ([Missing balloons](#missing-balloons)); undo steps
`Add hole table 5 to Drawing1`, `Edit parts list 6 of Drawing1`, `Move
balloon 7 of Drawing1`. A balloon is dragged as a note is: its circle's
place is kept from its pick (`text_offset`, 12, 10 mm when left out), so it
moves with its component; its arrow slides along its edge ([Leaders and
symbols](#leaders-and-symbols)).

### Tables on drawing views > A table's columns and rows

A hole table's, a parts list's and a bend table's `table` take each
column's own formatting and the rows' least height:

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 7,
 "table": {"column_formats": {
             "item": {"align": "center"},
             "quantity": {"align": "right", "header": "QTD"},
             "description": {"width": 60, "header": "DESCRIÇÃO"}},
           "row_height": 8}}
```

### Tables on drawing views > Missing balloons

A parts list's rows follow the design, its balloons do not: a row added
after the list was placed with `"balloons": true` (or after its balloons
were placed by hand) has none. `edit_drawing_annotation` on a parts list
with `"add_missing_balloons": true` fills the gaps once, on the list's own
view; the model never does it on its own when the design changes.

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 6, "add_missing_balloons": true}
```

The app's Bill of Materials has **Add Missing Balloons** in its context
menu on the sheet (app/COMMANDS.md). Code:
`core/model-api/src/drawing_annotations/balloon_fill.rs`
(`BalloonFill::add_missing_balloons`; `balloon_edge`, shared with
`balloons_for`). Test: `core/model-tests/drawing/src/missing_balloons_3646_tests.rs`
(rows added after the list renumbering its balloons and filled once, a
second call adding none, undo and redo; an empty column filled as
`"balloons": true` fills it; a hidden balloon covering its row and the new
circle clear of it; a subassembly in a part's place at both row levels;
grouped rows and a Reference; rows without an edge and rows another parts
list numbers named; the refusals).

### Drawing annotations' commands and queries > `edit_drawing_annotation`

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 3,
 "type": "dimension", "picks": [{"body": "F2.b0", "edge": "E{F2:side0|F2:end}"}]}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 5, "view": 2,
 "picks": [{"body": "F2.b0", "edge": "E{F2:side1|F2:end}"}]}
```

Code: `edit_drawing_annotation`, `retyped`, `EditAnnotationCommand::kind`
and `view` (`core/model-api/src/drawing_annotations.rs`). Tests:
`core/model-tests/drawing-views/src/reattach_4574_tests.rs` (a dimension's
tolerance, format, line and text offsets kept with a new second pick,
undone in one step; a note's text kept where it stands with its arrow on
another edge; a weld symbol's welds kept; `drawing_pick` of a pick, of one
the view does not find, and its refusals),
`core/model-tests/drawing-views/src/reattach_5246_tests.rs` (a linear
dimension between two points re-attached with Auto to a hole, a diameter,
undone to the linear one in one step, and to a single edge, its length;
the type kept where the picks fit it, a Radius given; a dimension and a
note moved to another view, the note's text where it stands, moving with
its new view; the refusals), `tools/ui-drawing-reattach-test.sh`.

### Drawing annotations' commands and queries > `drawing_snap`

| Query | Fields | Result |
|---|---|---|
| `drawing_snap` | `command`: an `add_drawing_annotation` with its `at`, an `edit_drawing_annotation` with its `move`, an `add_drawing_view` with its `at` or an `edit_drawing_view` with its `move` or its `arrow_move` ([Snap to Grid for views and arrows](#snap-to-grid-for-views-and-arrows)); or `point`: `{"drawing", "at": [x, y], "view"?: id, "along"?: "x" \| "y", "slide"?: [dx, dy]}` ([A point sliding along a line](drawing-views.md#a-point-sliding-along-a-line)); `free` (false): placed as given, only the result's description | `at` (a new one) or `move` (a drag): the snapped place, or the one given; `snapped`; what that place gives (below) |

#### Drawing annotations' commands and queries > `drawing_snap` > Leader angles

A drag of a note's text, a datum label's square, a feature control frame,
a hole callout's text or an edge break symbol's reference line
(`edit_drawing_annotation` with `move`) snaps so that its leader runs at a
multiple of 45 degrees (0, 45, 90, … 315, counter-clockwise from the
sheet's x) when it would run within 4 degrees of one, its length kept: a
note's leader from its arrow to its shoulder, a frame's from its arrow to
the side of the frame it leaves, a datum's from its triangle's apex to the
side of its square it meets; a hole callout on a circle seen end on turns
about the centre. `free`: as dragged. The answer: `move`, `snapped`,
`text_offset`, and when snapped `angle`. A weld symbol's drag does not
snap its leader. The logic is `core/model-drawing/src/annotate.rs`
(`leader_line`, `snap_leader`, `datum_label`); tests there (a datum on a
horizontal edge with its square below left, above, left and right; a frame
left, right, above and below its arrow; drags near 45, 90 and 180 degrees
and ten degrees off) and in `spacing_tests.rs`.

#### Drawing annotations' commands and queries > `drawing_snap` > Snap to Grid

While the drawing's `snap_grid` is on ([Snap to Grid on a drawing's
sheets](drawing-views.md#snap-to-grid):
the step `grid`; the sheet's grid through the sheet's lower left corner,
a view's through its `place`) and the query is not `free`:

- `edit_drawing_annotation` with its `move`: the annotation's placing
  point (`mitcad_model_drawing::annotate::placing_point`: a dimension's
  line under its text, an ordinate's end, a leader's text, a table's place)
  to the grid point nearest where the drag takes it, a text note's or a
  text's place likewise. A leader that snaps to 45 degrees ([Leader
  angles](#leader-angles)) does so where it would, its text then moved
  along the leader to the grid's line across it (`angle` and `grid` in the
  answer; only `angle` where the leader would not keep its angle so). The
  answer's `move` is the drag that puts it there, with `snapped` and
  `grid`.

While Snap to Grid is off or the query is `free`, the place as given with
`"snapped": false` (the spacing snap of dimensions and the leader's 45
degree snap still apply while Snap to Grid is off). Several selected items
dragged together are moved by one snap, the one of the item the drag
starts on: the application asks for that view's or annotation's `move`
and gives the answer's `move` to every `edit_drawing_view` and
`edit_drawing_annotation` of the selection (an annotation whose view moves
with the selection keeps its place on its view's grid and is not asked).
Tests: `core/model-tests/drawing-views/src/grid_snap_tests.rs` (a view
dragged lands its place on a 5 mm point, free and off as dragged; a
projected view snaps along its parent only and stays in line; a
dimension's line and text, and a note's text, land on the view's grid and
stay on it when the view is dragged onto the sheet's grid; a text on the
sheet snaps to the sheet's grid), the unit tests of `grid.rs`,
`tools/ui-drawing-snap-grid-test.sh`.

## Drawn rectangles edited as one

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

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 6,
 "table": {"title": ""}}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 6,
 "table": {"title": null}}
```

Code: `core/model-api/src/drawing_tables.rs` (`TableEdit::apply`,
`own_title`), `core/model-drawing/src/tables.rs` (`title_room`,
`lay_out_table`, `table_edges`), `core/model-leaves/src/drawing/tables_def.rs`
(`TableSettings::has_title`), `core/model-api/src/drawing_annotations.rs`
(the place kept on an edit, `title_entry`). Tests:
`core/model-tests/drawing/src/table_title_5427_tests.rs` (mock kernel: a
bill of materials' title cleared, spaces only, typed, `null`; the grid
kept, undone and redone, saved and read; SVG, PDF and DXF without the
title; a design without `title` unchanged; a table added without a
title; a hole table), `tables::tests::a_table_without_a_title_starts_its_grid_at_its_place`,
`cli.drawing_bend_table_title` (a bend table through OCCT) and the UI
test `tools/ui-drawing-table-columns-test.sh`. The application:
[app/COMMANDS.md](../../../../app/COMMANDS.md#a-drawing-tables-title-field-mitcad5427).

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

- `edit_drawing_annotation`: `along` set to `horizontal`, `vertical` or
  `aligned` drops the reference edge; switched between the two edge
  directions it keeps it; `reference` gives a new one. Re-attached to
  another type, the dimension drops it.

## Text styles and custom tables on drawings

`add_drawing_annotation` takes `style`; `edit_drawing_annotation` takes
`style` as a whole (`null`: Normal), one undo step (`Edit note 4 of
Drawing1`). Anything else given a style is refused (`only a note, a text,
a title block field or a table's cell has a style of its own`), a surface
finish symbol too.

`edit_drawing_annotation`'s `custom_table_edit` changes it in one undo
step: first at most one of `insert_row`, `insert_column` (the new row's
or column's index: before the one there, the count adds one after the
last; it takes its neighbour's height, or width and alignment, its cells
empty), `remove_row` or `remove_column` (the last row and the last column
stay); then `columns` (`[{"index", "width", "align"}]`), `rows`
(`[{"index", "height"}]`) and `cells` (`[{"row", "column", "text",
"align", "style"}]`, `align` `null`: the column's, `style` `null`:
Normal), by the indices after the change. The undo labels say what
changed: `Add a row to table 7 of Drawing1`, `Remove a column of …`,
`Edit table 7 of Drawing1`. Refused in words: two changes of rows or
columns at once, a cell, row or column the table has not, a width or a
height that is no length.

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 7,
 "custom_table_edit": {"insert_row": 2, "rows": [{"index": 2, "height": 10}],
                       "cells": [{"row": 2, "column": 0, "text": "HEIGHT"}]}}
```

Laid out (`custom-table` group, `A<id>`): its border and its cells' lines
in the drawing's thin line; each cell's lines stacked as a note's (1.6
times the text height apart), their block in the middle of the row,
1.5 mm off the cell's left or right edge or in its middle; a text keeps
the table's text height and runs over a cell too narrow for it until its
column is widened. The `drawing` query's entry has `type`
`custom_table`, the stored `table`, `label` (its first texts), `columns`
(the column indices as texts) and `grid` (`x`: the columns' borders left
to right, `y`: the rows' borders top to bottom, `top`, `bottom`), which a
drag of a column's or a row's border takes.

## Pages of the Notebook on drawings

- **Changed** with `edit_drawing_annotation`: `notebook_page` with what
  changes (`"section": null` shows the whole page; another `page` is shown
  whole unless its section is given too), and `move`, `at`, `height`,
  `style` and the colors as for a text. Each is one undo step. The words are
  changed on the page.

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

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 3,
 "hide_end": "first"}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 3,
 "hide_end": null}
```

Code: `core/model-drawing/src/annotate.rs` (`dimension_line`,
`shown_end`, `half_line_end`, `diameter_half_end_on`, `end_names`,
`side_on`, `radius_way`, `half_at`, `flip_half`, `placed_at`, `moved`),
`core/model/src/drawing/annotate_def.rs` (`hide_end`, `DimensionEnd`,
`other_half`, `takes_hide_end`), `core/model-api/src/drawing_annotations.rs`
(the commands, `end_names` in the entry). Tests:
`core/model-drawing/src/annotate_hide_end_5481_tests.rs` (each type with
each end hidden, ISO and ASME, arrows inside and outside; the end-on
diameter; the refusals), `core/model-drawing/src/annotate_radius_half_5481_tests.rs`
(a groove's wall in a detail at 2:1: the half by click and by drag, kept
in the file; arcs seen from the side; a side-on diameter unchanged),
`core/model-tests/drawing/src/hide_end_5481_tests.rs` (the commands, the
undo step, saving and opening, the refusals, a side-on radius placed and
dragged across the axis).
The application: [app/COMMANDS.md](../../../../app/COMMANDS.md#a-dimensions-ends-in-the-drawing-panel-and-its-menu-mitcad5481).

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

## Docked tables

- **`drawing_snap`** of an `edit_drawing_annotation` with its `move` on a
  table: where the drag puts the box within 3 mm (`table_dock::REACH`) of
  a corner (both its sides within reach), the nearest such corner, else
  of a side, the nearest such side: the answer `{"move", "snapped": true,
  "dock": {"outline": "frame" | "title_block", "at": …}}` puts the box
  flush there. A box that would then overlap the title block (the frame's
  lower right corner while the block is drawn), or that lies beside a
  side rather than along it, does not snap to it. This snap goes before
  Snap to Grid; out of every outline's reach the grid's snap (or none)
  as before. `free` (Shift or Alt) skips both; `together` (several
  selected items dragged by one snap) keeps to the grid.

- **The dock** is kept in the table's settings (`table.dock`, `{"outline",
  "at"}`; `at` one of `upper_left`, `upper_right`, `lower_left`,
  `lower_right`, `top`, `bottom`, `left`, `right`; the title block takes
  only `top`, `left`, `upper_left`, `upper_right` and `lower_left`, the
  others refused in words). `edit_drawing_annotation`'s `table.dock` sets
  it (`null` sets the table free where it is drawn); a `move` or an `at`
  without it leaves the table free (a drag dropped off every snap), each
  starting from where the sheet draws the table. A drag dropped on a
  snap is one step named as a move (`Move parts list 1 of Drawing1`):
  the application gives the answer's `move` and `{"table": {"dock": …}}`.

```json
{"query": "drawing_snap", "command": {"cmd": "edit_drawing_annotation",
  "drawing": "D1", "annotation": 1, "move": [58.5, 166]}}
→ {"move": [60, 167], "snapped": true,
   "dock": {"outline": "frame", "at": "upper_right"}}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 1,
 "move": [60, 167], "table": {"dock": {"outline": "frame", "at": "upper_right"}}}
```

Code: `core/model-leaves/src/drawing/tables_def.rs` (`TableDock`, `DockOutline`,
`DockSpot`, `TableSettings::dock`), `core/model-drawing/src/table_dock.rs`
(`Outlines`, `table_box`, `shift`, `docked_place`, `snap`),
`core/model-api/src/drawing_annotations/table_dock.rs` (`drawn_place`,
`drawn_table_place`, `snap_table_drag`), `drawing_spacing.rs`
(`snap_moved`), `drawing_tables.rs` (`TableEdit::dock`). Tests: the unit
tests of `table_dock.rs` and
`core/model-tests/drawing/src/table_dock_5473_tests.rs` (mock kernel: a
Bill of Materials on an ISO and an ANSI sheet docked on the frame's upper
right corner and on the title block's top, flush after a column and a
component are added, free after a drag off every snap and as dropped
with Shift, undone, saved and read again; a hole table and a bend table
docked and flush as their columns change; a Blank sheet snapping
nothing; a dock the title block has no side of refused). The
application:
[app/COMMANDS.md](../../../../app/COMMANDS.md#drawing-tables-docked-to-the-frame-and-the-title-block-mitcad5473).

## Annotations of what is drawn on the sheet

**`edit_drawing_annotation`** of one takes `picks`, `color`, `along`,
the value's format and tolerance, `line_offset`, `text_offset`,
`height`, `at`, `shift`, `supplementary` and the dimension's own fields
of a view's dimension; others are refused in words ("… has a value's
format, a tolerance, a height, a color and a place only").

## Notes on sheet geometry, snapping drags

**`edit_drawing_annotation`** of one takes `text` (a balloon's number),
a note's `style`, `height`, `at`, `move`, `text_offset`, `picks`
(re-attached, its arrow then on its new pick's point nearest its text)
and `slide`: the arrow slides along the drawn line, arc or circle it
points at, its text or circle staying (`at` and `tip_along` set as a
view's leader's). A slide on a point, or past a line's end, changes
nothing and answers its `warning` (`the arrow is on a point and cannot
slide`). Others are refused in words ("… has its text, a height, a place
and its arrow's place only"). The undo label of a move or a slide:
`Move note 10 of D1`.

**`drawing_snap` of a drag** (`edit_drawing_annotation` with `move`) of
an annotation of what is drawn on the sheet snaps as a view's
annotation's does ([`drawing_snap`](#drawing_snap)), on the sheet at 1:1,
the box beyond which a dimension is placed that of the drawn items it
picks (a rectangle's side with the whole rectangle):

- a linear, angle, radius or diameter dimension to the spacing of the
  dimension of its family placed by hand last in the drawing, a view's
  or one of what is drawn (the higher id), and to multiples of it:
  `{"move", "snapped": true, "spacing", "multiple", "from"}`; while Snap
  to Grid is on, to the sheet's grid instead (`"grid": step`); with its
  `preview` (`group` and `box`) where it goes;

- a note's leader to multiples of 45 degrees (`"angle"`), its text on
  the grid's line across it while Snap to Grid is on;

- a balloon's circle to the sheet's grid while it is on, with its
  `preview`;

- `"free": true`: as dragged.

## Inspection balloons and tables

**`edit_drawing_annotation`** moves them (`at`, `move`), sets `height`,
`color` and `text_color`, a table's `table`, and takes `inspection`:

| Field of `inspection` | Of | Meaning |
|---|---|---|
| `cells` | a balloon | what is typed for its item in the tables, by the columns' keys: `{"name": "Width", "own:Gauge": "Caliper"}`; `null` or a blank text clears one |
| `own_columns` | a table | the names of its own columns, all of them in their order |
| `sign_off` | a table | the final sign-off row, on or off |

## Centered dimension text on the grid

What follows it, with the `on_grid` of
[`add_drawing_annotation`](#add_drawing_annotation) and
[`edit_drawing_annotation`](#edit_drawing_annotation):

| With `on_grid` | Fields | Result |
|---|---|---|
| `add_drawing_annotation` | `at`, `on_grid` | placed so, in place of the text's slide along the line; every text of a `series` in the middle, the first line on the grid, the others from it as always |
| `edit_drawing_annotation` | `move` (or `at`), `on_grid` | dragged (placed) so |
| `edit_drawing_annotation` | `picks`, `on_grid` | re-attached: from where its line is with the new picks |

**Center Text.** `edit_drawing_annotation` with `"center_text": true` puts
a linear dimension's text back in the middle, and its line's middle on the
grid while Snap to Grid and Center Dimension Text are both on; one undo
step. Refused on any other type: `only a linear dimension's text goes back
to the middle between its extension lines`.

```json
{"cmd": "edit_drawing", "drawing": "D1", "snap_grid": true, "center_dimension_text": true}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 3, "center_text": true}
```

Files: the drawing's `center_dimension_text`, left out when false.

## An outline around a dimension's value

- Taken by a linear, an angle, a radius, a diameter and an ordinate
  dimension, of a view or of what is drawn on the sheet; anything else
  refuses it (`only a dimension has an inspection outline around its
  value`). `add_drawing_annotation` takes it, `edit_drawing_annotation`
  sets it with `true` and removes it with `false`, one undo step. A
  dimension re-attached as another type keeps it.

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 3,
 "inspection_outline": true}
```

Files: the annotation's `inspection_outline`, left out when false (designs
saved before have none and are drawn as before).

## Parameter tables on drawings

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "sheet": 0, "type": "parameter_table",
 "at": [20, 250], "parameter_table": {"rows": "chosen", "parameters": ["length", "material"]},
 "table": {"columns": ["name", "value"], "title": "DATA"}}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 1,
 "parameter_table": {"rows": "all"}}
```
