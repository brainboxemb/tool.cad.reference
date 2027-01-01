{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.edit_text",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.edit_text.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.edit_text.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.edit_text.json)

## Native command JSON Schema

Changes a text; the fields left out stay. Its reference: model\_reference \{"command": "sketch.edit\_text"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.edit_text" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The text (t\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` align ` | ` string ` | No | Horizontal alignment | enum: ` ["left", "center", "right"] ` |
| ` angle ` | ` number \| string ` | No | Its angle; a parameter or expression is followed, a number replaces one. A text in a frame: turns the frame about its corner (the value of a driving angle dimension on the frame's side changes): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` at ` | ` array ` of (` number \| string `) | No | Where it starts: \[x, y\], sketch coordinates; each a number in mm, or a parameter or expression ("w / 2") the text follows | minItems: ` 2 `; maxItems: ` 2 ` |
| ` bold ` | ` boolean ` | No |  |  |
| ` cap_height ` | ` boolean ` | No |  |  |
| ` fit_frame ` | ` boolean ` | No | Laid out smaller where it would not fit its frame |  |
| ` flip_x ` | ` boolean ` | No |  |  |
| ` flip_y ` | ` boolean ` | No |  |  |
| ` font ` | ` string ` | No | An installed font's family |  |
| ` font_file ` | ` string ` | No | A font file's path; "" leaves the file for font |  |
| ` frame_margin ` | ` number \| string ` | No | A text in a frame: the space kept free inside each side of the frame, mm; a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` height ` | ` number \| string ` | No | Its height; a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` ink_top ` | ` boolean ` | No |  |  |
| ` italic ` | ` boolean ` | No |  |  |
| ` line_spacing ` | ` number \| string ` | No | From one baseline to the next, mm; 0 for the font's; a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` no_kerning ` | ` boolean ` | No |  |  |
| ` path ` | ` object ` | No | Along a curve |  |
| ` pen_align ` | ` boolean ` | No |  |  |
| ` spacing ` | ` number \| string ` | No | Extra letter spacing, percent (a plain number); a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` text ` | ` string ` | No | Its new text |  |
| ` valign ` | ` string ` | No | Vertical alignment | enum: ` ["baseline", "bottom", "middle", "top"] ` |
| ` value ` | ` number \| string ` | No | A text parameter or expression to follow; "" stops it following one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` width_scale ` | ` number \| string ` | No | The characters' width, percent of the font's; a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` wrap ` | ` boolean ` | No |  |  |


### Structure: ` at `

- ` Array item ` — ` number \| string `

### Structure: ` path `

- ` above ` — ` boolean `: Without valign: the baseline on the curve (true) or hanging from the top (false); default: ` true `
- ` curve ` — ` string ` (required in this object): The curve the text runs along (c\<n\>)
- ` fit ` — ` boolean `: Spread over the whole length of the curve; default: ` false `
- ` valign ` — ` string `: Which height of the text is on the curve: its baseline, its top, its middle (centered on the curve) or its bottom; left out, above decides; enum: ` ["baseline", "top", "middle", "bottom"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "bold": true,
    "cmd": "sketch.edit_text",
    "id": "t5",
    "sketch": "F1",
    "text": "v2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a text; the fields left out stay. Its reference: model_reference {\"command\": \"sketch.edit_text\"}.",
  "examples": [
    {
      "bold": true,
      "cmd": "sketch.edit_text",
      "id": "t5",
      "sketch": "F1",
      "text": "v2"
    }
  ],
  "properties": {
    "align": {
      "description": "Horizontal alignment",
      "enum": [
        "left",
        "center",
        "right"
      ],
      "type": "string"
    },
    "angle": {
      "description": "Its angle; a parameter or expression is followed, a number replaces one. A text in a frame: turns the frame about its corner (the value of a driving angle dimension on the frame's side changes): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "at": {
      "description": "Where it starts: [x, y], sketch coordinates; each a number in mm, or a parameter or expression (\"w / 2\") the text follows",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "bold": {
      "type": "boolean"
    },
    "cap_height": {
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.edit_text"
    },
    "fit_frame": {
      "description": "Laid out smaller where it would not fit its frame",
      "type": "boolean"
    },
    "flip_x": {
      "type": "boolean"
    },
    "flip_y": {
      "type": "boolean"
    },
    "font": {
      "description": "An installed font's family",
      "type": "string"
    },
    "font_file": {
      "description": "A font file's path; \"\" leaves the file for font",
      "type": "string"
    },
    "frame_margin": {
      "description": "A text in a frame: the space kept free inside each side of the frame, mm; a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "height": {
      "description": "Its height; a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "id": {
      "description": "The text (t<n>)",
      "type": "string"
    },
    "ink_top": {
      "type": "boolean"
    },
    "italic": {
      "type": "boolean"
    },
    "line_spacing": {
      "description": "From one baseline to the next, mm; 0 for the font's; a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "no_kerning": {
      "type": "boolean"
    },
    "path": {
      "additionalProperties": false,
      "description": "Along a curve",
      "properties": {
        "above": {
          "default": true,
          "description": "Without valign: the baseline on the curve (true) or hanging from the top (false)",
          "type": "boolean"
        },
        "curve": {
          "description": "The curve the text runs along (c<n>)",
          "type": "string"
        },
        "fit": {
          "default": false,
          "description": "Spread over the whole length of the curve",
          "type": "boolean"
        },
        "valign": {
          "description": "Which height of the text is on the curve: its baseline, its top, its middle (centered on the curve) or its bottom; left out, above decides",
          "enum": [
            "baseline",
            "top",
            "middle",
            "bottom"
          ],
          "type": "string"
        }
      },
      "required": [
        "curve"
      ],
      "type": "object"
    },
    "pen_align": {
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "spacing": {
      "description": "Extra letter spacing, percent (a plain number); a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "text": {
      "description": "Its new text",
      "type": "string"
    },
    "valign": {
      "description": "Vertical alignment",
      "enum": [
        "baseline",
        "bottom",
        "middle",
        "top"
      ],
      "type": "string"
    },
    "value": {
      "description": "A text parameter or expression to follow; \"\" stops it following one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "width_scale": {
      "description": "The characters' width, percent of the font's; a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "wrap": {
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "id"
  ],
  "title": "sketch.edit_text",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.edit_text` | `id`, and any of `text`, `at`, `height`, `angle`, `spacing` (each a number, or a parameter or expression the text follows; a number replaces one; the `angle` of a text in a frame turns the frame, [Text numbers as parameters](#text-numbers-as-parameters)), `font`, `bold`, `italic`, `align`, `valign`, `path` (the whole path, with its `valign`; a path given drops the place's parameters), `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing`, `width_scale`, `frame_margin` (each a number or a parameter or expression the text follows), `fit_frame`, `pen_align`, `ink_top`, `no_kerning`, `font_file` (a font file's path; `""` leaves the file for `font`), `value` (a text parameter's name or a text expression the text follows; `""` stops it following one and keeps its string, [Text parameters](parameters.md#text-parameters)) | the fields left out stay; a new `text`, `font`, `bold` or `italic` drops the text's stored `glyphs`; for a text in a font file it stores the file's outlines again (refused when the file is not there, or when its path came with the design and no `font_file` is given), and another `font` leaves the file; see [Sketch texts and QR codes](#sketch-texts-and-qr-codes) |

### Parameters > Text parameters

- **Sketch text.** A sketch text can follow a text parameter: the sketch
  definition's `text_values`, or `value` in `sketch.add_text` and
  `sketch.edit_text`: a text parameter's name (`"value": "Label"`), or a
  text expression (`"value": "'Box ' & GridX"`), which becomes the
  sketch's own text parameter of the text (the next free `d<n>`, comment
  `Sketch1 t9 text`, deleted with the sketch; a new expression changes
  it). `""` in `sketch.edit_text` stops the text following one; it keeps
  its string. A number parameter or a number expression there is refused.
  The text is laid out with the parameter's text, and so is an emboss or
  an extrusion of it: a change of the parameter (or of what its expression
  uses) lays the sketch out again and recomputes what uses it, and a
  change that leaves its text as it was recomputes nothing. The `sketch`
  query gives such a text its parameter's `text` and `value`:
  `{"parameter": "Label", "expression": "'6qt'", "own": false}` (`own`:
  the sketch's own parameter).

#### Feature definitions > sketch > Texts of a sketch

  **Stored outlines** (`glyphs`): the outlines a file stores for the
  text's characters, `{"text": "…", "font": "…", "bold": false, "italic":
  false, "glyphs": [{"advance": a, "contours": [[piece, …], …]}, …]}`, one
  per character of `text` (newlines included), each piece the control
  points of a line or a quadratic or cubic Bézier curve (`[[x, y], …]`,
  two to four), each piece starting where the one before it ends; lengths
  in units of the text's `height`, from the character's pen on the
  baseline, y up; `advance` to the next character's pen.
  - While the text's font is not installed and its `text`, `font`, `bold`
    and `italic` are still those of its `glyphs`, these outlines and
    advances take the place of the substitute font's: the text is laid
    out from them with all its options (height, frame, alignment, spacing,
    flips, path), so moving or resizing its frame, a new height or
    alignment keep the file's shapes, and the sketch has no font warning.
    The vertical metrics a file does not store (the ascender and
    descender, the font's line spacing) stay the substitute font's,
    relative to its capitals with `cap_height`; `glyphs` may hold them in
    the same units (`ascender`, `descender`, `line_spacing`), which are
    then used instead. On a computer with the font the font is used.
  - A new string, font or style (`sketch.edit_text`) drops `glyphs`: the
    text is laid out in its font, or in Droid Sans with the warning.
  - The `.ipt` import sets `glyphs` from the glyph contours the file
    keeps; `.f3d` files keep none in the text (see `own`).
  - `own: true`: the design's own outlines, the letters the design file
    was made with where the installed version of the font draws them
    otherwise. They are used whether the font is installed or not, while
    the text's `text`, `font`, `bold` and `italic` are still theirs (then
    the `sketch` query's `stored_outlines` is true); a new string, font or
    style drops them as above. The `.f3d` import sets them, with the
    installed font's advances and vertical metrics, for a text whose
    letters in the file (the edges of the file's bodies after the text's
    first extrusion that lie in a plane parallel to the sketch's where the
    extrusion starts or ends) lie beyond the import's geometric tolerance
    from the installed font's.
  - A stored glyph's `runs`: per contour, how many of its pieces in a row
    make one curve (the import's: one of the file's edges, a B-spline of
    several spans); the pieces of a run are laid out as one cubic
    B-spline, so an extrusion of the text has one face per run. Without
    `runs` each piece is a curve.
  - `"as_drawn": true`: the outlines are those the file drew the text
    with, its own widths and spacing, and stand for the font also on a
    computer that has it, while they fit the text (the `.sldprt` import
    sets it: its file lays a text out otherwise than the font would).
  - A stored glyph's `edges`: per contour a list of counts adding up to
    its pieces (`[[2, 1, 3]]`), taking that many pieces at a time as one
    edge of the letter's profile (one curve of them, smooth where they meet
    tangentially, one side face of a solid made from it), where an edge is
    otherwise a piece (the `.sldprt` import sets it to the file's curves,
    which it cuts into pieces). Edges that do not take a contour's pieces
    are refused.

  **Font files** (`font_file`, `sketch/fonts.rs`): `{"path": "…/Font.ttf",
  "index": 0, "licence": "…"}`, the font file the text's font comes from
  instead of an installed font (`.ttf`, `.otf`, a collection `.ttc` with
  the face `index`, `.woff` or `.woff2`), and what the file's name table
  says of its copyright and licence. `font` is then the file's family, and
  the text's `glyphs` (with the metrics) are the file's outlines of the
  text, stored when the file is chosen and whenever the string or the
  style changes: while they fit the text, the text is laid out from them
  and the file is not read, so the design is the same on every computer
  (`stored_outlines` is true).
  - Outlines that do not fit are read from the file again only when the
    file was chosen in this session (`font_file` of `sketch.add_text` or
    `sketch.edit_text`); a file that is not there then fails the sketch
    with "choose the font file again".
  - A path that came with a design file (opened, or a definition given as
    JSON) is never read: without fitting outlines the sketch fails with
    "the text has no outlines stored for its font file …; choose the font
    file again", and a new string or style of `sketch.edit_text` without
    `font_file` is refused the same way, so a design cannot make the
    application read a file it names.
  - The model reads the file itself (`skrifa`; `wuff` decodes WOFF and
    WOFF2), not through the kernel. A font file is one face: `bold` does
    not change it, `italic` slants an upright face by 0.2 of the height.

### Sketch commands > Sketch texts and QR codes

A sketch text (`sketch.add_text`, `sketch.edit_text`) and a QR code (a
text with `code`, `sketch.add_code`, `sketch.edit_code`) are kept in the
sketch's `texts` (see the sketch definition) and laid out at every solve;
their glyph contours bound profiles, but they are no sketch geometry:
Trim, Offset and the other sketch tools do not take them until
`sketch.explode_text` turns them into curves ([Explode
Text](#explode-text)). A text's place moves with `sketch.move`'s `texts`
([Moving and copying texts](#moving-and-copying-texts)).

#### Sketch commands > Sketch texts and QR codes > Text numbers as parameters

A sketch text's height, the x and y of its anchor (`at`), its angle and
its character spacing take a parameter's name or an expression of
parameters, and the text follows it: `sketch.add_text`'s `height`,
`angle`, `spacing` and each of `at`'s two coordinates, and the same in
`sketch.edit_text`, are a number (mm, radians, percent) or a text
(`"height": "TextH"`, `"at": [0, "Width / 2 + 3 mm"]`, `"angle": "30 deg"`).
`sketch.add_code` and `sketch.edit_code` take `module` (the module size,
the code's `height`) and `at` (the corner of its modules) so too ([QR
codes](#qr-codes)). So do `line_spacing` (mm), `width_scale`
(a plain number, percent) and `frame_margin` (mm) do too (slots
`texts[t9].line_spacing`, `texts[t9].width_scale`,
`texts[t9].frame_margin`); a negative line spacing or frame margin and a
width scale of 0 % or less are refused in words.

- The place (x, y and angle) is that of a text without a frame or a path:
  a text in a frame or along a path follows its frame or path, and a path
  given in `sketch.edit_text` drops the place's parameters.

- The `angle` of `sketch.edit_text` turns the frame of a text in a frame:
  its rectangle turns about its corner (`frame`'s first point), as `sketch.move`'s `rotate` about that corner does, so that the
  text runs at the angle; the frame's size and its other constraints stay.
  Where a driving angle dimension between a side of the frame and a line
  that is no side of it holds the direction, that dimension's value
  changes, to an expression where the angle is one (`Slope`, or
  `90 deg - (Slope)` where the dimension measures from another direction),
  and the frame follows it. Without such a dimension an expression is read once
  and not kept. A frame that other constraints or dimensions hold is
  refused, `the text's frame cannot turn to this angle: other constraints
  or dimensions of the sketch hold it`, and nothing changes.

#### Sketch commands > Sketch texts and QR codes > Text on a path across the curve

A text on a path (`path` of a sketch definition's `texts`,
`sketch.add_text` and `sketch.edit_text`) can be placed across its curve
at four heights, so that the curve runs through the middle of the text,
as a part number centered on a part's centerline:

```json
{"cmd": "sketch.edit_text", "sketch": "F1", "id": "t1",
 "path": {"curve": "c3", "valign": "middle"}}
```

`path` is `{"curve", "valign", "above", "fit"}` (`curve` required; `fit`,
default false, spreads the text over the whole length of the curve).
`path.valign` says which height of the text's one row is on the curve:
