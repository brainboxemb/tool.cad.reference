{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.add_text",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.add_text.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.add_text.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.add_text.json)

## Native command JSON Schema

A text whose glyphs bound profiles. Its reference: model\_reference \{"command": "sketch.add\_text"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.add_text" ` | Yes |  |  |
| ` height ` | ` number \| string ` | Yes | Its height; a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` align ` | ` string ` | No | Horizontal alignment | enum: ` ["left", "center", "right"] ` |
| ` angle ` | ` number \| string ` | No | Its angle; a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` at ` | ` array ` of (` number \| string `) | No | Where it starts (a text has no point there): \[x, y\], sketch coordinates; each a number in mm, or a parameter or expression ("w / 2") the text follows | minItems: ` 2 `; maxItems: ` 2 ` |
| ` bold ` | ` boolean ` | No | Bold | default: ` false ` |
| ` cap_height ` | ` boolean ` | No | height is the capitals' height | default: ` false ` |
| ` fit_frame ` | ` boolean ` | No | A text in a frame that would not fit it is laid out smaller until it does, never larger than its height | default: ` false ` |
| ` flip_x ` | ` boolean ` | No | Mirrored across | default: ` false ` |
| ` flip_y ` | ` boolean ` | No | Mirrored up and down | default: ` false ` |
| ` font ` | ` string ` | No | An installed font's family |  |
| ` font_file ` | ` string ` | No | A font file's path instead of font |  |
| ` frame ` | ` array \| object ` | No | Instead of at: three point ids, or \{"corner": \[x, y\], "diagonal": \[x, y\]\} |  |
| ` frame_margin ` | ` number \| string ` | No | A text in a frame: the space kept free inside each side of the frame, mm; a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` glyphs ` | ` object ` | No | Stored outlines (as the sketch definition's texts) |  |
| ` ink_top ` | ` boolean ` | No | Top at the ink | default: ` false ` |
| ` italic ` | ` boolean ` | No | Italic | default: ` false ` |
| ` line_spacing ` | ` number \| string ` | No | From one baseline to the next, mm; 0 for the font's; a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` no_kerning ` | ` boolean ` | No | Without kerning | default: ` false ` |
| ` path ` | ` object ` | No | Along a curve |  |
| ` pen_align ` | ` boolean ` | No | Aligned by the pen | default: ` false ` |
| ` spacing ` | ` number \| string ` | No | Extra letter spacing, percent (a plain number); a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` text ` | ` string ` | No | The text; may be left out with value |  |
| ` valign ` | ` string ` | No | Vertical alignment | enum: ` ["baseline", "bottom", "middle", "top"] ` |
| ` value ` | ` number \| string ` | No | A text parameter's name or a text expression the text follows: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` width_scale ` | ` number \| string ` | No | The characters' width, percent of the font's (default 100); a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` wrap ` | ` boolean ` | No | Wrapped in its frame | default: ` false ` |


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
    "at": [
      0,
      0
    ],
    "cmd": "sketch.add_text",
    "height": 5,
    "sketch": "F1",
    "text": "MitCad"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A text whose glyphs bound profiles. Its reference: model_reference {\"command\": \"sketch.add_text\"}.",
  "examples": [
    {
      "at": [
        0,
        0
      ],
      "cmd": "sketch.add_text",
      "height": 5,
      "sketch": "F1",
      "text": "MitCad"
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
      "description": "Its angle; a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "at": {
      "description": "Where it starts (a text has no point there): [x, y], sketch coordinates; each a number in mm, or a parameter or expression (\"w / 2\") the text follows",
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
      "default": false,
      "description": "Bold",
      "type": "boolean"
    },
    "cap_height": {
      "default": false,
      "description": "height is the capitals' height",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.add_text"
    },
    "fit_frame": {
      "default": false,
      "description": "A text in a frame that would not fit it is laid out smaller until it does, never larger than its height",
      "type": "boolean"
    },
    "flip_x": {
      "default": false,
      "description": "Mirrored across",
      "type": "boolean"
    },
    "flip_y": {
      "default": false,
      "description": "Mirrored up and down",
      "type": "boolean"
    },
    "font": {
      "description": "An installed font's family",
      "type": "string"
    },
    "font_file": {
      "description": "A font file's path instead of font",
      "type": "string"
    },
    "frame": {
      "description": "Instead of at: three point ids, or {\"corner\": [x, y], \"diagonal\": [x, y]}",
      "type": [
        "array",
        "object"
      ]
    },
    "frame_margin": {
      "description": "A text in a frame: the space kept free inside each side of the frame, mm; a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "glyphs": {
      "description": "Stored outlines (as the sketch definition's texts)",
      "type": "object"
    },
    "height": {
      "description": "Its height; a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "ink_top": {
      "default": false,
      "description": "Top at the ink",
      "type": "boolean"
    },
    "italic": {
      "default": false,
      "description": "Italic",
      "type": "boolean"
    },
    "line_spacing": {
      "description": "From one baseline to the next, mm; 0 for the font's; a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "no_kerning": {
      "default": false,
      "description": "Without kerning",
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
      "default": false,
      "description": "Aligned by the pen",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "spacing": {
      "description": "Extra letter spacing, percent (a plain number); a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "text": {
      "description": "The text; may be left out with value",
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
      "description": "A text parameter's name or a text expression the text follows: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "width_scale": {
      "description": "The characters' width, percent of the font's (default 100); a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "wrap": {
      "default": false,
      "description": "Wrapped in its frame",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "height"
  ],
  "title": "sketch.add_text",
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
| `sketch.add_text` | `text` (may be left out with `value`), `height` (required), `at` (or `frame`; `at` is a position [x, y] only: a text has no point there), `angle`, `spacing` (percent) — `height`, `angle`, `spacing` and each coordinate of `at` a number or a parameter's name or an expression the text follows (see [Text numbers as parameters](#text-numbers-as-parameters)) — `font`, `bold`, `italic`, `align` (`left`, `center`, `right`), `valign` (`baseline`, `bottom`, `middle`, `top`), `frame` (three point ids, or `{"corner": [x, y], "diagonal": [x, y]}`: a new construction rectangle, turned by `angle`), `path` (`{"curve", "valign", "above", "fit"}`, see [Text on a path across the curve](#text-on-a-path-across-the-curve)), `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing` (mm), `width_scale` (percent, default 100) and `frame_margin` (mm) — each a number or a parameter or expression the text follows —, `fit_frame`, `pen_align`, `ink_top`, `no_kerning`, `glyphs` (stored outlines, see the sketch definition's `texts`), `font_file` (a font file's path instead of `font`: the file's family becomes `font`, its outlines of the text are stored; a file that cannot be read or is not a font is refused), `value` (a text parameter's name or a text expression the text follows, [Text parameters](parameters.md#text-parameters)) | a text whose glyphs bound profiles; result `texts` [its id]; undo step `Add Text to Sketch1`; see [Sketch texts and QR codes](#sketch-texts-and-qr-codes) |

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

The application's Edit Text sends Height, Angle, Position X and Y and
Character Spacing (%) as their expressions and shows a number that follows
a parameter by its formula; Edit QR Code does so for Module Size and
Position; the Text tool's panel (`sketch.place_text` in the application)
sends the same in one `sketch.add_text`. Edit Text shows the Angle of a
text in a frame as the frame's direction and sends it only when it was
changed. A drag of a text
whose Position X or Y is a formula leaves it there, and the hint names the
formula.

#### Sketch commands > Sketch texts and QR codes > Text on a path across the curve

A text on a path (`path` of a sketch definition's `texts`,
`sketch.add_text` and `sketch.edit_text`) can be placed across its curve
at four heights, so that the curve runs through the middle of the text,
as a part number centered on a part's centerline:

```json
{"cmd": "sketch.edit_text", "sketch": "F1", "id": "t1",
 "path": {"curve": "c3", "valign": "middle"}}
```
