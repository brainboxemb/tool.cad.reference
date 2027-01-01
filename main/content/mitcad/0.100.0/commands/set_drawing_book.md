{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_drawing_book",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_drawing_book.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_drawing_book.json)

The drawing book

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_drawing_book.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

The drawing book

| Command | Fields | Result |
| --- | --- | --- |
| `set_drawing_book` | `title` (on the cover page), `cover` (false: a cover page with the title before the first sheet), `drawings` (`[{source, drawing, name}]`, all of them in the book's order); each field given replaces the book's | `changed`, `drawings` (the count); undo step `Edit Drawing Book` |

## The drawing book

```json
{"cmd": "set_drawing_book", "title": "Project", "cover": true,
 "drawings": [{"source": "b.mitcad", "drawing": "D1", "name": "Drawing1"},
              {"source": "a.mitcad", "drawing": "D1", "name": "Drawing1"},
              {"drawing": "D1"}]}
```

A design's own drawing without `name` takes its name. The undo step
recomputes nothing; a book as it was is no step. A drawing listed twice,
or a `source` that is empty, is refused. The drawings are not looked up by
the command (a linked file may be unreadable for the moment); the
`drawing_book` query checks them.
