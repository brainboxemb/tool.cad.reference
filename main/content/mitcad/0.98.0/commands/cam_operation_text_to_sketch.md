{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_operation_text_to_sketch",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/cam_operation_text_to_sketch.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/cam_operation_text_to_sketch.json)

CAM: V-Carve's whole sketches, typed text and letters

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/cam_operation_text_to_sketch.json)

## Native command JSON Schema

Edit as Sketch of a V-Carve's typed text: makes the operation's typed text a sketch of its own in the design's root, on the work plane at the text's height (a text along an edge or curve along a fixed construction copy of it), and replaces the typed text by that sketch's whole text, so the V-Carve carves the same and follows edits of the sketch. One undo step. Result: sketch, text. Its reference: model\_reference \{"command": "cam\_operation\_text\_to\_sketch"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_operation_text_to_sketch" ` | Yes |  |  |
| ` operation ` | ` integer ` | Yes | The V-Carve operation's id; it must have a typed text | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_operation_text_to_sketch",
    "operation": 4
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edit as Sketch of a V-Carve's typed text: makes the operation's typed text a sketch of its own in the design's root, on the work plane at the text's height (a text along an edge or curve along a fixed construction copy of it), and replaces the typed text by that sketch's whole text, so the V-Carve carves the same and follows edits of the sketch. One undo step. Result: sketch, text. Its reference: model_reference {\"command\": \"cam_operation_text_to_sketch\"}.",
  "examples": [
    {
      "cmd": "cam_operation_text_to_sketch",
      "operation": 4
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_operation_text_to_sketch"
    },
    "operation": {
      "description": "The V-Carve operation's id; it must have a typed text",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "operation"
  ],
  "title": "cam_operation_text_to_sketch",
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

## CAM: V-Carve's whole sketches, typed text and letters

Two inputs of an operation, the V-Carve's letters and a command:

- `{"kind": "sketch", "sketch": "F5"}`: every closed area of a sketch in
  one pick, its outline set (the regions at an even nesting depth, holes
  and islands even-odd, as the profiles query's outline set has them), as
  the sketch is at each evaluation, so that curves and texts drawn,
  edited or deleted later carry over. Any 2D operation takes it, not the
  3-axis ones. Refused in words when its closed curves cross ("Curves of
  a sketch of the operation cross each other, so its areas are not known:
  repair the crossing or pick its profiles one by one.") or it has no
  closed area ("A sketch of the operation has no closed areas.").
- `{"kind": "text", "text": {"words", "font", "font_file", "height",
  "angle", "align", "valign", "bold", "italic"}, "at": <reference>}`: a text typed in a
  V-Carve, kept with the operation (only a V-Carve takes it: "Only a
  V-Carve carves a typed text: pick a sketch text for this operation.";
  `words` not blank: "The typed text has no words."). It is laid out as a
  sketch text (`mitcad_sketch::text::layout`, the design's fonts):
  `height` its em (mm, a number or an expression), `angle` its turn from
  the work X (degrees), `align` `left` (default), `center` or `right`,
  `valign` `baseline` (default), `bottom`, `middle` or `top`. `at` is a
  point (a vertex, a sketch point, `{"point": [x, y, z]}`): the anchor;
  a planar face level with the work plane: the middle of its outlines; or
  one straight or round edge or sketch curve level with the work plane:
  the text runs along it, read left to right (along a line from its left
  end; over the top of an arc or a circle from its other end, so that it
  stands upright; under the bottom as drawn), `align` along it, `valign`
  the height on it, `angle` not used. Its ink (the regions inside an odd
  number of its glyph contours) is carved.
- The typed text's font is `font`, an installed family (left out: the
  bundled default font; one that is not installed is kept and drawn in the
  default font), or `font_file`, a font file. A command gives
  the file's path (`.ttf`, `.otf`, `.ttc`, `.woff`, `.woff2`); the design
  keeps `font` (the file's family), `font_file` as `{"path", "licence"}`
  and the outlines of the letters, which `cam_operations` leaves out. An
  edit that gives the same file, by its path or as `cam_operations` answers
  it, with the same words and style keeps the letters without reading the
  file; new words or another style need the file's path and read it. A path
  that came with a design file is never read. Refused in words: "The font
  file of the typed text cannot be read: choose another font or font file."
  and "The letters of the typed text are not stored with the design in its
  font file: choose the font file again." Through MCP a path is refused, as
  for a sketch text.
- Letters: the regions of a whole sketch text (`r{t<n>}`) and of a typed
  text are carved in the text's order (left to right for a left-to-right
  script), and where a letter's stroke is narrower than the V-bit's flat
  tip the note names the letter and the text's height ("Strokes of the
  letter “a” of the text 10 mm high are narrower than the V-bit's flat
  tip: they are not cut there. Use a V-bit with a smaller tip or a larger
  text."); other areas keep the general note. The way into a corner or a
  sharp tip, which no flat tip reaches, is no narrow stroke.
- `cam_operation_text_to_sketch` (Edit as Sketch, the field
  `operation`): the operation's typed text made a sketch of its own in the
  design's root, on the work plane at the text's height (the sketch's x
  and y the work's), a text along an edge or curve along a fixed
  construction copy of it; the input becomes that sketch's whole text
  (`r{t<n>}`), so the V-Carve carves the same and follows edits of the
  sketch. One undo step (`Edit V-Carve 1 Text as Sketch`). Answers
  `{"sketch": "F7", "text": "t1"}`; refused when the operation has no
  typed text ("The operation has no typed text to edit as a sketch.").
- A DXF layer is not offered as a pick: Insert DXF keeps no layer on the
  sketch's curves (`mitcad_sketch::dxf::insert_drawing_as`). A layer goes
  into a sketch of its own (Insert DXF's one sketch per layer,
  `sketch.import_dxf_layers`), which is then picked whole.

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "v_carve"}, "tool": 3, "inputs": [{"kind": "sketch", "sketch": "F5"}, {"kind": "text", "text": {"words": "MitCad", "height": 10, "align": "center"}, "at": {"body": "F2.b0", "face": "F2:end(r{c1})"}}], "depths": {"top": 0}}}
```

```json
{"cmd": "cam_operation_text_to_sketch", "operation": 4}
```

Tests: `v_carve_5836_tests.rs` (`core/model-tests/cam`: "MitCad" at Sharp
Corner Angle 120°, 160° and 170°, letters named left to right, a whole
sketch even-odd, live text and whole-sketch edits after save and reopen,
typed text at a point and along a line, Edit as Sketch and its undo),
`v_carve_font_file_6177_tests.rs` (beside it: a typed text in a font file,
without a font and in a missing family),
`typed_text_tests.rs` (`core/model-cam/src/document/cam`, where a typed text
runs) and `letters_too_narrow_for_the_tip_are_named_with_the_text_height`
and `corners_a_flat_tip_cannot_reach_are_no_narrow_strokes`
(`core/cam/src/ops/vcarve_tests.rs`); the panel in
`tools/ui-cam-v-carve-test.sh`.
