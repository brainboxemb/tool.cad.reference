{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_close_xref_edit",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_close_xref_edit.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_close_xref_edit.json)

2D drafting \> References clipped, opened and edited \> \`drafting\_close\_xref\_edit\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_close_xref_edit.json)

## Native command JSON Schema

Closes the external reference edited in place in a drawing's 2D drafting (mitcad#5215), one undo step. save false discards the changes and writes nothing. Save (the default) writes the working set back into the reference's file and reloads every reference of it: file IO, which MCP refuses; give save false. Result: drawing, saved (null when discarded). Its reference: model\_reference \{"command": "drafting\_close\_xref\_edit"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_close_xref_edit" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` base ` | ` string ` | No | The design's folder, which Save needs. File IO: MCP refuses it; leave it out |  |
| ` leave_out_bodies ` | ` boolean ` | No | Save also without the 3D content of a .dwg that cannot be put back into it unchanged (default false: such a save is refused, nothing written) |  |
| ` save ` | ` boolean ` | No | Save back (the default, file IO: refused through MCP) or discard (false) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_close_xref_edit",
    "drawing": "D1",
    "save": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Closes the external reference edited in place in a drawing's 2D drafting (mitcad#5215), one undo step. save false discards the changes and writes nothing. Save (the default) writes the working set back into the reference's file and reloads every reference of it: file IO, which MCP refuses; give save false. Result: drawing, saved (null when discarded). Its reference: model_reference {\"command\": \"drafting_close_xref_edit\"}.",
  "examples": [
    {
      "cmd": "drafting_close_xref_edit",
      "drawing": "D1",
      "save": false
    }
  ],
  "properties": {
    "base": {
      "description": "The design's folder, which Save needs. File IO: MCP refuses it; leave it out",
      "type": "string"
    },
    "cmd": {
      "const": "drafting_close_xref_edit"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "leave_out_bodies": {
      "description": "Save also without the 3D content of a .dwg that cannot be put back into it unchanged (default false: such a save is refused, nothing written)",
      "type": "boolean"
    },
    "save": {
      "description": "Save back (the default, file IO: refused through MCP) or discard (false)",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_close_xref_edit",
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

#### `drafting_close_xref_edit`

```json
{"cmd": "drafting_close_xref_edit", "drawing": "D1", "base": "C:/projects/house"}
{"cmd": "drafting_close_xref_edit", "drawing": "D1", "save": false}
{"cmd": "drafting_close_xref_edit", "drawing": "D1", "base": "C:/projects/house", "leave_out_bodies": true}
```

Closes the reference edited in place, one undo step: `save` (the
default; file IO, `base` needed) writes it back as above, `false`
discards it. Refused in words when no reference is edited, or when the
file cannot be written (the edit stays open). Result: `drawing`, `saved`
(null when discarded; else `name`, `file`, `backup`, `changed`,
`added`, `erased`, `reloaded`, and `bodies_left_out` when any were). The
3D bodies of a `.dwg` go back into it unchanged; when one cannot, Save is
refused, nothing is written and the message names them, unless
`leave_out_bodies` (default false) says to save without them.

`drafting_xrefs` adds, for each external reference, `writable` (its file
and folder) and `references` (each reference of it in the spaces:
`handle`, `paper` (a paper space's key, null for the model space),
`clip`), and for the drawing `clip_frame` and `editing` (as above, null
when no reference is edited). The command line's `drafting_command_line`
takes `unsaved` too, for Edit Reference.

**MCP and the CLI.** MCP may clip, set the clip frame and open and
discard an edit (without `base`); Save, an edit opened with `base` and
`drafting_xref_file` read or write files, which MCP refuses by their
class (`classes.rs`, `command_class_with`). The app does them, and so
does `mitcad-cli run --open design.mitcad --save …` with a command
script whose lines give `base`.

Code: `core/drafting/src/xref/clip.rs` (with `clip/dxf.rs`,
`dxf/write/clips.rs`), `core/drafting/src/xref/edit.rs`,
`core/drafting/src/command/xref_edit_cmds.rs`, `render.rs`,
`snap/points.rs`, `core/dwg/src/to_dxf/objects.rs`,
`core/dwg/src/from_dxf/objects.rs`, `core/dwg/src/header.rs`,
`core/model-api/src/drafting_xref_edit.rs`. Tests:
`core/drafting/src/xref/clip/tests.rs`,
`core/drafting/src/xref/edit/tests.rs`,
`core/drafting/src/command/xref_edit_cmds_tests.rs`,
`core/dwg/src/from_dxf/tests.rs`,
`core/model-tests/api/src/drafting_xref_edit_5215_tests.rs`, the UI test
`tools/ui-scripts/drafting-xref-clip-edit.mitcad-ui`.
