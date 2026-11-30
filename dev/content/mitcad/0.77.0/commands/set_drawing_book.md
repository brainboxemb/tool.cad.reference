{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "set_drawing_book",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/set_drawing_book.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/set_drawing_book.json)

The drawing book

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/set_drawing_book.json)

## Native command JSON Schema

Sets the design's drawing book: existing drawings of the design and of the designs it links, in the book's order, printed as one job with an optional cover page. Each field given replaces the book's. The drawings are references, checked by the drawing\_book query (a drawing that is gone, a design no longer linked). One undo step that recomputes nothing. Result: changed, drawings (the count). Its reference: model\_reference \{"command": "set\_drawing\_book"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_drawing_book" ` | Yes |  |  |
| ` cover ` | ` boolean ` | No | A cover page with the title before the first sheet | default: ` false ` |
| ` drawings ` | ` array ` of (` object `) | No | The book's drawings in its order; a drawing once |  |
| ` title ` | ` string ` | No | The book's title, on its cover page |  |


### Structure: ` drawings `

- ` Array item ` — ` object `
    - ` drawing ` — ` string ` (required in this object): The drawing's id in that design (D3); pattern: ` "^D[0-9]+$" `
    - ` name ` — ` string `: Its name, to name it if it is gone; the design's own drawing's when left out
    - ` source ` — ` string \| null `: The linked design's file as its link saves it (the drawing\_book query's sources' source); left out or null for the design's own drawing

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_drawing_book",
    "cover": true,
    "drawings": [
      {
        "drawing": "D1"
      },
      {
        "drawing": "D2",
        "name": "Drawing1",
        "source": "part.mitcad"
      }
    ],
    "title": "Project"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the design's drawing book: existing drawings of the design and of the designs it links, in the book's order, printed as one job with an optional cover page. Each field given replaces the book's. The drawings are references, checked by the drawing_book query (a drawing that is gone, a design no longer linked). One undo step that recomputes nothing. Result: changed, drawings (the count). Its reference: model_reference {\"command\": \"set_drawing_book\"}.",
  "examples": [
    {
      "cmd": "set_drawing_book",
      "cover": true,
      "drawings": [
        {
          "drawing": "D1"
        },
        {
          "drawing": "D2",
          "name": "Drawing1",
          "source": "part.mitcad"
        }
      ],
      "title": "Project"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_drawing_book"
    },
    "cover": {
      "default": false,
      "description": "A cover page with the title before the first sheet",
      "type": "boolean"
    },
    "drawings": {
      "description": "The book's drawings in its order; a drawing once",
      "items": {
        "additionalProperties": false,
        "properties": {
          "drawing": {
            "description": "The drawing's id in that design (D3)",
            "pattern": "^D[0-9]+$",
            "type": "string"
          },
          "name": {
            "description": "Its name, to name it if it is gone; the design's own drawing's when left out",
            "type": "string"
          },
          "source": {
            "description": "The linked design's file as its link saves it (the drawing_book query's sources' source); left out or null for the design's own drawing",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "drawing"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "title": {
      "description": "The book's title, on its cover page",
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_drawing_book",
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

## The drawing book

A design keeps a **drawing book**: a print set of drawings that already
exist, of the design itself and of the designs it links (its linked
components' files; library parts are not offered), in the book's order,
with a title and an optional cover page. It keeps references, never
copies: each drawing by `source`, the linked design's file as its link
saves it (relative to the design's folder; left out for the design's own
drawing), and `drawing`, its id there, with `name`, its name when it was
chosen. Cut sheets are not offered. It is saved with the design
(`drawing_book`, when anything of it is set).

```json
{"cmd": "set_drawing_book", "title": "Project", "cover": true,
 "drawings": [{"source": "b.mitcad", "drawing": "D1", "name": "Drawing1"},
              {"source": "a.mitcad", "drawing": "D1", "name": "Drawing1"},
              {"drawing": "D1"}]}
```

`set_drawing_book`: each field given replaces the book's (`drawings` all
of them, in their order; a design's own drawing without `name` takes its
name). One undo step, `Edit Drawing Book`, that recomputes nothing; a
book as it was is no step. Result: `changed`, `drawings` (the count). A
drawing listed twice, or a `source` that is empty, is refused. The
drawings are not looked up here: a linked file may be unreadable for now.

`{"query": "drawing_book", "base": "<the design file's folder>"}` (`base`
left out: the folder the design was read from):

| Field | Meaning |
|---|---|
| `title`, `cover` | as kept |
| `drawings` | the book's drawings in its order: `source`, `design` (the file's name; empty for the design itself), `drawing`, `name` (its name now, or as kept when it is gone), `sheets` (now; 0 when it is gone), `source_index` (its source in `sources`; null when its design is no longer linked), `problem` when it cannot be printed |
| `problems` | the drawings' problems: `Drawing1 is no longer in b.mitcad`, `Drawing1 of b.mitcad: b.mitcad is no longer linked in this design`, `Drawing1 of a.mitcad: cannot read a.mitcad: …`, `Assembly is no longer in this design` |
| `sources` | what can go into the book: the design itself first (`source` null), then each linked design once, in the order of the components that link it (several components or placements linked to one file are one source): `source` (the first link's path), `design`, `file` (the file it is followed to), `components` (the linked components' names), `drawings` (`drawing`, `name`, `component_name`, `sheets`), `problem` when the file is not followed (outside the project, mitcad#929) or cannot be read |

A linked design's drawings are read from its file as it is now (read
only), so a drawing added, renamed or deleted there and saved shows in
the next answer.

`{"query": "drawing_book_sheets", "folder": "<folder>", "base": "…",
"title": "<the design's name>"}` writes every sheet of the book's drawings
as an SVG file into `folder` (made when missing), in the book's order and
each drawing's sheets in theirs, drawn as `export_drawing` draws them: the
design's own drawings on a copy of the design (`title`: their title where
they have none of their own), a linked design's on the design read from
its file and evaluated on a kernel of its own (its file's name as that
title). No design changes. Result: `title`, `cover`, `drawings` (as the
`drawing_book` query's, `sheets` the sheets written) and `files` (`file`,
`source`, `design`, `drawing`, `name`, `sheet` from 1). Refused while the
book is empty ("the drawing book has no drawing; choose its drawings
first") or names a drawing that cannot be printed ("the drawing book
cannot be printed: Drawing1 is no longer in b.mitcad").

Both queries read other designs' files (API class file IO); the command
is the model's own. The application's File › Drawing Book…
(`app/COMMANDS.md`, "Drawing book") shows the first query, sets the book
and prints the second's sheets with an optional cover page first.

Code: `core/model/src/document/drawing_book.rs` (`DrawingBook`,
`Document::set_drawing_book`, `drawing_book_sources`,
`drawing_book_entries`), `core/model-api/src/drawing_book.rs`,
`core/model/src/file/v2.rs` (`drawing_book`). Tests: `core.model`
(`core/model-tests/drawing/src/drawing_book_tests.rs`): the design and
each linked design once as sources, a linked design placed twice offered
once; same-named drawings of two designs chosen apart; the book an undo
step and read back from the design file; the sheets in the book's order,
the unchosen drawing left out, a sheet saved to a source in the next
print, the source files unchanged; a drawing deleted from its design and
an unreadable file named before printing and refused by the sheets.
