{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_insert_block",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_insert_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_insert_block.json)

2D drafting: a block from a list or a file

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_insert_block.json)

## Native command JSON Schema

Inserts a reference of a 2D drafting block (mitcad#4747) on top of a drawing's model space or a sheet's paper space: its insertion point, scale, rotation and a rectangular array of copies, and its attributes' values (those left out take their defaults). The block stays one definition however many references show it. One undo step. Result: drawing, handle. Its reference: model\_reference \{"command": "drafting\_insert\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` block ` | ` string ` | Yes | The block, by name or handle |  |
| ` cmd ` | ` "drafting_insert_block" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` base ` | ` string ` | No | The design's folder a relative file is read against. Goes with file; leave it out |  |
| ` column_spacing ` | ` number ` | No | Between the columns, in the reference's own directions |  |
| ` columns ` | ` integer ` | No |  | minimum: ` 1 ` |
| ` file ` | ` string ` | No | A .dxf, .dwg or .mitcad file the block is taken from by its name there, copied in with what it needs (mitcad#5810). File IO: MCP refuses it; leave it out |  |
| ` file_drawing ` | ` string ` | No | The drawing of a .mitcad file holding the block, by id or name. Goes with file; leave it out |  |
| ` layer ` | ` string ` | No | Its layer, by name or handle; left out, the current one |  |
| ` rotation ` | ` number ` | No | Radians, counter-clockwise |  |
| ` row_spacing ` | ` number ` | No |  |  |
| ` rows ` | ` integer ` | No |  | minimum: ` 1 ` |
| ` scale ` | ` number ` \| ` array ` of (` number `) | No | One scale for both directions, or \[x, y\]; not 0; 1 by default |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |
| ` values ` | ` object ` | No | Attribute values by tag (any case) |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` scale `

- ` oneOf 1 ` — ` number `
- ` oneOf 2 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      100,
      0
    ],
    "block": "Door",
    "cmd": "drafting_insert_block",
    "drawing": "D1",
    "rotation": 0.5,
    "scale": 2,
    "values": {
      "NUMBER": "D7"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Inserts a reference of a 2D drafting block (mitcad#4747) on top of a drawing's model space or a sheet's paper space: its insertion point, scale, rotation and a rectangular array of copies, and its attributes' values (those left out take their defaults). The block stays one definition however many references show it. One undo step. Result: drawing, handle. Its reference: model_reference {\"command\": \"drafting_insert_block\"}.",
  "examples": [
    {
      "at": [
        100,
        0
      ],
      "block": "Door",
      "cmd": "drafting_insert_block",
      "drawing": "D1",
      "rotation": 0.5,
      "scale": 2,
      "values": {
        "NUMBER": "D7"
      }
    }
  ],
  "properties": {
    "at": {
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "base": {
      "description": "The design's folder a relative file is read against. Goes with file; leave it out",
      "type": "string"
    },
    "block": {
      "description": "The block, by name or handle",
      "type": "string"
    },
    "cmd": {
      "const": "drafting_insert_block"
    },
    "column_spacing": {
      "description": "Between the columns, in the reference's own directions",
      "type": "number"
    },
    "columns": {
      "minimum": 1,
      "type": "integer"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "file": {
      "description": "A .dxf, .dwg or .mitcad file the block is taken from by its name there, copied in with what it needs (mitcad#5810). File IO: MCP refuses it; leave it out",
      "type": "string"
    },
    "file_drawing": {
      "description": "The drawing of a .mitcad file holding the block, by id or name. Goes with file; leave it out",
      "type": "string"
    },
    "layer": {
      "description": "Its layer, by name or handle; left out, the current one",
      "type": "string"
    },
    "rotation": {
      "description": "Radians, counter-clockwise",
      "type": "number"
    },
    "row_spacing": {
      "type": "number"
    },
    "rows": {
      "minimum": 1,
      "type": "integer"
    },
    "scale": {
      "description": "One scale for both directions, or [x, y]; not 0; 1 by default",
      "oneOf": [
        {
          "type": "number"
        },
        {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    },
    "values": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "Attribute values by tag (any case)",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "block",
    "at"
  ],
  "title": "drafting_insert_block",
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

## 2D drafting: a block from a list or a file

Insert places a block of the drawing or of another file: a `.dxf` or
`.dwg` file's drawing, or a drawing of a MitCad design (`.mitcad`, read
only: its saved definitions, nothing built). A file's block is copied
into the drawing with the blocks it holds and the layers, line types,
text, dimension and other styles they use, merged by name as
`drafting_bind_xref`'s `insert` mode merges: an entry the drawing has of
a name stays the drawing's, a missing one is copied. Nothing stays
linked to the file and the file is not changed. A block whose name the
drawing has already is the drawing's own (nothing is copied), and the
answer says so in words. A block that holds an external reference is
refused in words (attach its drawing instead). The reference is scaled
from the file's unit to the space's (25.4 for an inch file's block in a
millimetre model space; 1 when either is unitless), times the scale
given.

The blocks offered are the named ones: neither anonymous (a dimension's,
a hatch's), nor an external reference, nor one an external reference
brought (`<reference>|<name>`). `drafting_blocks` marks them in the
drawing with `"insertable": true`.

`drafting_insert_block` takes three more fields:

```json
{"cmd": "drafting_insert_block", "drawing": "D1", "block": "Door",
 "at": [100, 0], "file": "library/doors.dxf", "base": "/home/me/project"}
{"cmd": "drafting_insert_block", "drawing": "D1", "block": "Door",
 "at": [100, 0], "file": "library.mitcad", "file_drawing": "Drawing2",
 "base": "/home/me/project"}
```

- `file`: the `.dxf`, `.dwg` or `.mitcad` file, a relative path against
  `base` (the design's folder); `block` is then the block's name in the
  file (any case). `file_drawing`: a design's drawing, by id or name;
  left out, the one drawing of the design that has a block of that name
  (refused in words when several have one). `file_drawing` without
  `file` is refused.
- The copy and the reference are one undo step. Answer with `file`:
  `drawing`, `handle` (the reference), `block` (the drawing's block
  placed), `kept` (the drawing's own block of that name was used) and
  `note` (what a person is told then, or null).
- With `file` it reads a file: class file IO (MCP refuses it).

The command line's Insert does the same: at **Block name** a file's path
(where the app lets the command line read files, `drafting_command_line`'s
`base`) gives **Drawing of the design** (a design with more than one
drawing that has blocks; its id or name) and **Block name in the file**
(the file's only block offered as the default), then the insertion point
and the rest as for a block of the drawing; its note says when the
drawing's own block of the name was placed. A name of the drawing's own
blocks is found first, in any case and with spaces around it.

### `drafting_file_blocks` query

```json
{"query": "drafting_file_blocks", "file": "library.mitcad",
 "base": "/home/me/project"}
```

- `file` (a relative path against `base`): `.dxf`, `.dwg` or `.mitcad`.
- Answer: `file` (absolute), `design` (a `.mitcad` file), `drawings`:
  a DXF or DWG file's one (`id` null, `name` the file's name without its
  extension) or each drawing of the design (`id`, `name`), each with its
  `blocks` (the blocks offered, by name without case): `name`,
  `description`, `entities` (how many), `attributes` (how many values a
  reference asks for), `blocks` (the names of the blocks it holds).
- Refused in words for a file that is not there or not one of these, or
  that cannot be read. Class file IO.

Code: `core/drafting/src/blocks/import.rs`,
`core/drafting/src/command/block_cmds.rs` (`InsertCommand`),
`core/model/src/file/mod.rs` (`read_design_drawings`),
`core/model-api/src/drafting_blocks.rs`, the app's chooser
`app/drawings/DrawingWorkspaceInsertBlock.cpp`. Tests:
`core/drafting/src/blocks/import/tests.rs`,
`core/model-tests/api/src/drafting_blocks_5810_tests.rs`, the UI test
`tools/ui-drafting-blocks-test.sh`.


#### 2D drafting > Blocks > `drafting_insert_block`

```json
{"cmd": "drafting_insert_block", "drawing": "D1", "block": "Door",
 "at": [100, 0], "scale": 2, "rotation": 1.5707963267948966,
 "values": {"NUMBER": "D7"}}
```
