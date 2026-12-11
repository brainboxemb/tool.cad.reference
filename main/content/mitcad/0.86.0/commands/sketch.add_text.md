{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.add_text",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.add_text.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.add_text.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.add_text.json)

## Native command JSON Schema

A text whose glyphs bound profiles. Its reference: model\_reference \{"command": "sketch.add\_text"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.add_text" ` | Yes |  |  |
| ` height ` | ` number ` | Yes | Its height, mm |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` align ` | ` string ` | No | Horizontal alignment | enum: ` ["left", "center", "right"] ` |
| ` angle ` | ` number ` | No | Its angle, radians |  |
| ` at ` | ` array ` of (` number `) | No | Where it starts (a text has no point there): \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` bold ` | ` boolean ` | No | Bold | default: ` false ` |
| ` cap_height ` | ` boolean ` | No | height is the capitals' height | default: ` false ` |
| ` flip_x ` | ` boolean ` | No | Mirrored across | default: ` false ` |
| ` flip_y ` | ` boolean ` | No | Mirrored up and down | default: ` false ` |
| ` font ` | ` string ` | No | An installed font's family |  |
| ` font_file ` | ` string ` | No | A font file's path instead of font |  |
| ` frame ` | ` array \| object ` | No | Instead of at: three point ids, or \{"corner": \[x, y\], "diagonal": \[x, y\]\} |  |
| ` glyphs ` | ` object ` | No | Stored outlines (as the sketch definition's texts) |  |
| ` ink_top ` | ` boolean ` | No | Top at the ink | default: ` false ` |
| ` italic ` | ` boolean ` | No | Italic | default: ` false ` |
| ` line_spacing ` | ` number ` | No | Line spacing |  |
| ` no_kerning ` | ` boolean ` | No | Without kerning | default: ` false ` |
| ` path ` | ` object ` | No | Along a curve: \{"curve", "above", "fit"\} |  |
| ` pen_align ` | ` boolean ` | No | Aligned by the pen | default: ` false ` |
| ` spacing ` | ` number ` | No | Extra letter spacing |  |
| ` text ` | ` string ` | No | The text; may be left out with value |  |
| ` valign ` | ` string ` | No | Vertical alignment | enum: ` ["baseline", "bottom", "middle", "top"] ` |
| ` value ` | ` number \| string ` | No | A text parameter's name or a text expression the text follows: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` wrap ` | ` boolean ` | No | Wrapped in its frame | default: ` false ` |


### Structure: ` at `

- ` Array item ` — ` number `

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
      "description": "Its angle, radians",
      "type": "number"
    },
    "at": {
      "description": "Where it starts (a text has no point there): [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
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
    "glyphs": {
      "description": "Stored outlines (as the sketch definition's texts)",
      "type": "object"
    },
    "height": {
      "description": "Its height, mm",
      "type": "number"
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
      "description": "Line spacing",
      "type": "number"
    },
    "no_kerning": {
      "default": false,
      "description": "Without kerning",
      "type": "boolean"
    },
    "path": {
      "description": "Along a curve: {\"curve\", \"above\", \"fit\"}",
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
      "description": "Extra letter spacing",
      "type": "number"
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.add_text` | `text`, `at` (or `frame`; `at` is a position [x, y] only: a text has no point there), `height`, `angle`, `font`, `bold`, `italic`, `align`, `valign`, `spacing`, `frame` (three point ids, or `{"corner": [x, y], "diagonal": [x, y]}`: a new construction rectangle, turned by `angle`), `path`, `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing`, `pen_align`, `ink_top`, `no_kerning`, `glyphs` (stored outlines, see the sketch definition's `texts`), `font_file` (a font file's path instead of `font`, mitcad#473: the file's family becomes `font`, its outlines of the text are stored; a file that cannot be read or is not a font is refused), `value` (a text parameter's name or a text expression the text follows, [Text parameters](commands-2.md#text-parameters); `text` may then be left out) | the glyphs bound profiles |

### Feature definitions > sketch

- `texts`: `{"id": "t9", "text": "…", "at": [x, y], "height": h,
  "angle": a, "font": "…", "bold": false, "italic": false}`, optional
  `align` (`left`, `center`, `right`), `valign` (`baseline`, `bottom`,
  `middle`, `top`), `spacing` (extra character spacing, % of the height),
  `frame` (three point ids: a corner and its neighbours along the text's
  x and y, the corners of a construction rectangle the text fills; `at`
  and `angle` follow it), `path` (`{"curve": "c4", "above": true, "fit":
  false}`: the text runs along the curve, fitted to its length when
  `fit`; `above` puts its baseline on the curve, on the curve's left,
  `false` hangs it on the right from its top, the capitals' top with
  `cap_height`, else the ascender, mitcad#1177; `align` places it from the
  curve's start, a circle's `start_angle`; on a path the flips act in
  the curve's own frame, mitcad#1946: `flip_y` mirrors the text across
  the curve, so its baseline, or a hanging text's top, stays on the curve
  and the text moves to the curve's other side, `flip_x` mirrors it along
  the curve about the middle of the text block, and both turn it half
  round about that middle point, reading from the curve's other end,
  with `fit`, `align` and closed curves alike), `no_kerning` (the characters
  advance by their own widths, without the font's kerning of pairs; the
  `.f3d` import sets it for a text on a path, mitcad#1177), `flip_x`, `flip_y`, `cap_height` (`height` is the capital letters' height, measured at the top of an A; a frame aligns the first line's capitals to its top and the last baseline to its bottom, a line aligns by its outlines, and lines are one ascender plus descender apart; several lines in a frame align with each other by their advances, and the block by the outlines of those of its lines that fit the frame's width, mitcad#3554) and `wrap` (a text in a frame breaks its lines at spaces to the frame's width; with `cap_height` and without `pen_align` a line is measured by its outlines and kept whole while they overrun the frame by at most a twentieth of the em, mitcad#3554); the `.f3d` import sets both. `line_spacing` (mm from one baseline to the next; 0, the default, for the font's), `pen_align` (lines align by their pens, from the first pen to the end of the last advance, also with `cap_height`) and `ink_top` (the top of the lines, a frame's top or `valign` top or middle, is the first line's highest outline point instead of the capitals' top or the ascender); the `.ipt` import sets all three (mitcad#414). Multi-line text breaks at `\n`. Each glyph
  contour (`t9.g<k>.c<j>`, from the font's outlines through the kernel's
  `font_glyphs`; the bundled Droid Sans when the font is missing) bounds
  profile regions like a closed curve: a letter is a region with its
  counters as holes, a counter a region of its own. A contour whose
  pieces do not join end to end bounds no profile; the sketch warns
  "an outline of the letter … of a text is not closed, so it bounds no
  profile", a box about the letter its place (mitcad#1993).
  `glyphs` (mitcad#416): the outlines a file stores for the text's
  characters, `{"text": "…", "font": "…", "bold": false, "italic": false,
  "glyphs": [{"advance": a, "contours": [[piece, …], …]}, …]}`, one per
  character of `text` (newlines included), each piece the control points
  of a line or a quadratic or cubic Bézier curve (`[[x, y], …]`, two to
  four), each piece starting where the one before it ends; lengths in
  units of the text's `height`, from the character's pen on the baseline,
  y up; `advance` to the next character's pen. While the text's font is
  not installed and its `text`, `font`, `bold` and `italic` are still
  those of its `glyphs`, these outlines and advances take the place of
  the substitute font's: the text is laid out from them with all its
  options (height, frame, alignment, spacing, flips, path), so moving or
  resizing its frame, a new height or alignment keep the file's shapes,
  and the sketch has no font warning. The vertical metrics a file does
  not store (the ascender and descender, the font's line spacing) stay
  the substitute font's, relative to its capitals with `cap_height`. On a
  computer with the font the font is used. A new string, font or style
  (`sketch.edit_text`) drops `glyphs`: the text is laid out in its font,
  or in Droid Sans with the warning. The `.ipt` import sets it from the
  glyph contours the file keeps; `.f3d` files keep none in the text, see
  `own` below.
  `glyphs` may also hold the font's vertical metrics in the same units,
  `ascender`, `descender` and `line_spacing`; then they are used instead
  of the substitute font's.
  `glyphs.own` (mitcad#3875): true for the design's own outlines, the
  letters the design file was made with where the installed version of
  the font draws them otherwise. They are used whether the font is
  installed or not, while the text's `text`, `font`, `bold` and `italic`
  are still theirs (then `stored_outlines` is true); a new string, font
  or style drops them as above. The `.f3d` import sets them, with the
  installed font's advances and vertical metrics, for a text whose
  letters in the file (the edges of the file's bodies after the text's
  first extrusion that lie in a plane parallel to the sketch's where the
  extrusion starts or ends) lie beyond the import's geometric tolerance
  from the installed font's. A stored glyph's `runs` (mitcad#3875): per
  contour, how many of its pieces in a row make one curve (the import's:
  one of the file's edges, a B-spline of several spans); the pieces of a
  run are laid out as one cubic B-spline, so an extrusion of the text has
  one face per run. Without `runs` each piece is a curve.
  `font_file` (mitcad#473, `sketch/fonts.rs`): `{"path": "…/Font.ttf",
  "index": 0, "licence": "…"}`, the font file the text's font comes from
  instead of an installed font (`.ttf`, `.otf`, a collection `.ttc` with
  the face `index`, `.woff` or `.woff2`), and what the file's name table
  says of its copyright and licence. `font` is then the file's family, and
  the text's `glyphs` (with the metrics) are the file's outlines of the
  text, stored when the file is chosen and whenever the string or the
  style changes: while they fit the text, the text is laid out from them
  and the file is not read, so the design is the same on every computer
  (`stored_outlines` is true). Outlines that do not fit are read from the
  file again only when the file was chosen in this session (`font_file`
  of `sketch.add_text` or `sketch.edit_text`); a file that is not there
  then fails the sketch with "choose the font file again". A path that
  came with a design file (opened, or a definition given as JSON) is never
  read (mitcad#929): without fitting outlines the sketch fails with "the
  text has no outlines stored for its font file …; choose the font file
  again", and a new string or style of `sketch.edit_text` without
  `font_file` is refused the same way, so a design cannot make the
  application read a file it names. The model reads the file itself (`skrifa`; `wuff`
  decodes WOFF and WOFF2), not through the kernel. A font file is one
  face: `bold` does not change it, `italic` slants an upright face by 0.2
  of the height.
  Shaping and both directions (mitcad#473): a text in a font file, and a
  text in an installed font with characters of right-to-left or joining
  scripts, combining marks or bidirectional controls (Hebrew, Arabic,
  Syriac, the Indic scripts, Thai, …; `sketch::fonts::needs_shaping`), is
  shaped by the model (`harfrust`: joined forms, ligatures, marks,
  kerning) from the font's file (an installed font's through the kernel's
  `font_source`), in runs of one direction by the Unicode bidirectional
  algorithm (`unicode-bidi`), each line on its own. Characters that shape
  together (a ligature, a letter and its marks) are one glyph `g<k>`, `k`
  the first character's index, with all their contours; the others of
  the cluster have none. Every line's characters are laid out in their
  visual order (`text::visual_lines`): a right-to-left run reads from
  right to left, numbers in it from left to right, and alignment,
  frames, paths and flips work on the visual line. Other installed-font
  text keeps the kernel's glyphs. Glyphs of joined letters overlap a
  little, as fonts draw them, so a letter's contour can cut its
  neighbour's region in two: extrude the whole word.
  `code` (mitcad#473, `sketch/code.rs`): `{"kind": "qr", "ecc": "M"}`, the
  text is a QR code of its `text` (the `qrcode` crate; error correction
  `L`, `M` the default, `Q` or `H`) instead of characters: `height` is a
  module's size (mm), `at` the lower left corner of the modules, turned
  by `angle`; fonts, alignment, frames and paths do not apply (a frame or
  a path is refused). The dark modules that share sides are one area,
  bounded by one contour along their outside and one round each light
  island in it, glyph contours `t9.g0.c<j>` numbered from the lowest
  leftmost one up; modules that touch only at a corner are apart there
  (their contours meet at that point). A region bounded by several such
  contours (a light island that meets another at a corner) still has
  the region's `text`, and `letter` true when a point inside it lies
  within an odd number of the text's contours (the material).

## Text parameters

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
