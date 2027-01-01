{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_page",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_page.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_page.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_page.json)

## Native command JSON Schema

Changes a page's text, one undo step: give text (the whole page), find with replace, or append. Prefer find and append: they leave the rest, also what you may not read (withheld in the notebook\_page answer), as it is. A new checkbox becomes a to-do; one an agent leaves out moves to the To-dos page; an agent's \[x\] is to check unless the user allows it. To say what was done on a to-do use address\_comment. Result: changed. Its reference: model\_reference \{"command": "edit\_page"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_page" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The page (N3), as the notebook query lists it | minLength: ` 1 ` |
| ` append ` | ` string ` | No | Lines written at the page's end |  |
| ` author ` | ` string ` | No | Set by MCP to the client's name; a value given is replaced |  |
| ` continues ` | ` boolean ` | No | The application's: more of the stretch of writing that the last undo step is, taken into that step. Leave it out | default: ` false ` |
| ` files ` | ` array ` of (` object `) | No | Pictures and files the text shows or links to, kept with it in one undo step |  |
| ` find ` | ` string ` | No | Words that are on the page exactly once; goes with replace |  |
| ` links ` | ` array ` of (` object `) | No | What links of the text are about, needed only where a name fits several items: such a link stays unresolved, it is never guessed. A target given for a link that has one already takes its place |  |
| ` may_resolve ` | ` boolean ` | No | Set by MCP from the user's preference; a value given is replaced |  |
| ` replace ` | ` string ` | No | What takes their place |  |
| ` text ` | ` string ` | No | Markdown. - \[ \], - \[?\] and - \[x\] are to-dos: open, to check, done. A to-do's line ends in ^C\<n\>, which names it: keep it with the line. \[\[Rib 3\]\] links to an item of the design by its name, \[\[Bracket/Hole 1\]\] to one of another component, !\[\[Width\]\] shows a value or a picture in place |  |
| ` unmarked ` | ` boolean ` | No | The application's: text is without the to-dos' ^C\<n\> markers, and each to-do keeps the record it had by its words. Leave it out and keep the markers | default: ` false ` |


### Structure: ` files `

- ` Array item ` — ` object `
    - ` data ` — ` string ` (required in this object): The file's bytes in base64: a PNG or JPEG of at most 4 MB, another file of at most 32 MB
    - ` name ` — ` string ` (required in this object): The file's name, which the text's !\[\[name\]\] or \[\[name\]\] has; not one of another file of the design

### Structure: ` links `

- ` Array item ` — ` object `
    - ` column ` — ` integer `: Its place in that line, as the notebook\_page query's links have it, where the line has several links of the name; minimum: ` 0 `
    - ` line ` — ` integer `: Which link of the name: its line in the page's new text, from 0, as the notebook\_page query's links have it. Left out: the only link of the name, or those without a target; with as many entries as links of the name, each in its order; minimum: ` 0 `
    - ` name ` — ` string ` (required in this object): The link's name in the text, between the brackets
    - ` target ` — ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` (required in this object): What it is about, as the link\_items query gives an item's target
        - ` oneOf 1 ` — ` object `
            - ` item ` — ` object ` (required in this object): What the comment is pinned to: \{"feature"\}, \{"body"\} with face, edge or vertex, \{"sketch"\} with curve, point, constraint or dimension, \{"parameter"\}, \{"at": \[x, y, z\]\} (mm in its component's coordinates) with component, \{"cam\_setup"\}, \{"cam\_operation"\} or \{"cam\_pattern"\} with an id, or \{"design": true\} (the whole design, also an empty one); occurrence places a body or a point's component
                - Further nesting: see exact JSON Schema.
        - ` oneOf 2 ` — ` object `
            - ` component ` — ` string ` (required in this object): A component (C2)
        - ` oneOf 3 ` — ` object `
            - ` annotation ` — ` integer ` (required in this object): An annotation's number; minimum: ` 1 `
        - ` oneOf 4 ` — ` object `
            - ` place ` — ` integer ` (required in this object): A Named Place's number: 2 for P2; minimum: ` 1 `
        - ` oneOf 5 ` — ` object `
            - ` todo ` — ` integer ` (required in this object): A to-do's number: 3 for C3; minimum: ` 1 `
        - ` oneOf 6 ` — ` object `
            - ` page ` — ` integer ` (required in this object): A page's number: 1 for N1; minimum: ` 1 `
        - ` oneOf 7 ` — ` object `
            - ` file ` — ` integer ` (required in this object): A file's number: 1 for F1; minimum: ` 1 `
        - ` oneOf 8 ` — ` object `
            - ` drawing ` — ` not specified ` (required in this object): A drawing's id

### Upstream examples (not replay-verified)

```json
[
  {
    "append": "\n## Plan\n- [ ] Thicken [[Rib 3]]",
    "cmd": "edit_page",
    "id": "N1"
  },
  {
    "cmd": "edit_page",
    "find": "3 mm",
    "id": "N1",
    "replace": "4 mm"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a page's text, one undo step: give text (the whole page), find with replace, or append. Prefer find and append: they leave the rest, also what you may not read (withheld in the notebook_page answer), as it is. A new checkbox becomes a to-do; one an agent leaves out moves to the To-dos page; an agent's [x] is to check unless the user allows it. To say what was done on a to-do use address_comment. Result: changed. Its reference: model_reference {\"command\": \"edit_page\"}.",
  "examples": [
    {
      "append": "\n## Plan\n- [ ] Thicken [[Rib 3]]",
      "cmd": "edit_page",
      "id": "N1"
    },
    {
      "cmd": "edit_page",
      "find": "3 mm",
      "id": "N1",
      "replace": "4 mm"
    }
  ],
  "properties": {
    "append": {
      "description": "Lines written at the page's end",
      "type": "string"
    },
    "author": {
      "description": "Set by MCP to the client's name; a value given is replaced",
      "type": "string"
    },
    "cmd": {
      "const": "edit_page"
    },
    "continues": {
      "default": false,
      "description": "The application's: more of the stretch of writing that the last undo step is, taken into that step. Leave it out",
      "type": "boolean"
    },
    "files": {
      "description": "Pictures and files the text shows or links to, kept with it in one undo step",
      "items": {
        "additionalProperties": false,
        "properties": {
          "data": {
            "description": "The file's bytes in base64: a PNG or JPEG of at most 4 MB, another file of at most 32 MB",
            "type": "string"
          },
          "name": {
            "description": "The file's name, which the text's ![[name]] or [[name]] has; not one of another file of the design",
            "type": "string"
          }
        },
        "required": [
          "name",
          "data"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "find": {
      "description": "Words that are on the page exactly once; goes with replace",
      "type": "string"
    },
    "id": {
      "description": "The page (N3), as the notebook query lists it",
      "minLength": 1,
      "type": "string"
    },
    "links": {
      "description": "What links of the text are about, needed only where a name fits several items: such a link stays unresolved, it is never guessed. A target given for a link that has one already takes its place",
      "items": {
        "additionalProperties": false,
        "properties": {
          "column": {
            "description": "Its place in that line, as the notebook_page query's links have it, where the line has several links of the name",
            "minimum": 0,
            "type": "integer"
          },
          "line": {
            "description": "Which link of the name: its line in the page's new text, from 0, as the notebook_page query's links have it. Left out: the only link of the name, or those without a target; with as many entries as links of the name, each in its order",
            "minimum": 0,
            "type": "integer"
          },
          "name": {
            "description": "The link's name in the text, between the brackets",
            "type": "string"
          },
          "target": {
            "description": "What it is about, as the link_items query gives an item's target",
            "oneOf": [
              {
                "additionalProperties": false,
                "properties": {
                  "item": {
                    "additionalProperties": false,
                    "description": "What the comment is pinned to: {\"feature\"}, {\"body\"} with face, edge or vertex, {\"sketch\"} with curve, point, constraint or dimension, {\"parameter\"}, {\"at\": [x, y, z]} (mm in its component's coordinates) with component, {\"cam_setup\"}, {\"cam_operation\"} or {\"cam_pattern\"} with an id, or {\"design\": true} (the whole design, also an empty one); occurrence places a body or a point's component",
                    "properties": {
                      "at": {
                        "description": "A free point, mm",
                        "items": {
                          "type": "number"
                        },
                        "maxItems": 3,
                        "minItems": 3,
                        "type": "array"
                      },
                      "body": {
                        "description": "A body (F2.b0)",
                        "type": "string"
                      },
                      "cam_operation": {
                        "description": "A CAM operation, by its id, alone",
                        "minimum": 1,
                        "type": "integer"
                      },
                      "cam_pattern": {
                        "description": "A toolpath pattern, by the id of one of its operations, alone",
                        "minimum": 1,
                        "type": "integer"
                      },
                      "cam_setup": {
                        "description": "A CAM setup, by its id, alone",
                        "minimum": 1,
                        "type": "integer"
                      },
                      "component": {
                        "description": "The component a free point is in; left out, \"\" or null: the root",
                        "type": [
                          "string",
                          "null"
                        ]
                      },
                      "constraint": {
                        "description": "A sketch's constraint (k<n>)",
                        "type": "string"
                      },
                      "curve": {
                        "description": "A sketch's curve (c<n>)",
                        "type": "string"
                      },
                      "design": {
                        "const": true,
                        "description": "The whole design, alone: no place, never orphaned",
                        "type": "boolean"
                      },
                      "dimension": {
                        "description": "A sketch's dimension (k<n>)",
                        "type": "string"
                      },
                      "edge": {
                        "description": "An edge of the body, by its name",
                        "type": "string"
                      },
                      "face": {
                        "description": "A face of the body, by its name",
                        "type": "string"
                      },
                      "feature": {
                        "description": "A feature (F3)",
                        "type": "string"
                      },
                      "occurrence": {
                        "description": "The occurrence that places the body or the point's component (O1/O4); \"\" the root's",
                        "type": "string"
                      },
                      "parameter": {
                        "description": "A parameter, by its name",
                        "type": "string"
                      },
                      "point": {
                        "description": "A sketch's point (p<n>)",
                        "type": "string"
                      },
                      "sketch": {
                        "description": "A sketch (its uid), with one of curve, point, constraint and dimension",
                        "type": "string"
                      },
                      "vertex": {
                        "description": "A vertex of the body, by its name",
                        "type": "string"
                      }
                    },
                    "type": "object"
                  }
                },
                "required": [
                  "item"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "component": {
                    "description": "A component (C2)",
                    "type": "string"
                  }
                },
                "required": [
                  "component"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "annotation": {
                    "description": "An annotation's number",
                    "minimum": 1,
                    "type": "integer"
                  }
                },
                "required": [
                  "annotation"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "place": {
                    "description": "A Named Place's number: 2 for P2",
                    "minimum": 1,
                    "type": "integer"
                  }
                },
                "required": [
                  "place"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "todo": {
                    "description": "A to-do's number: 3 for C3",
                    "minimum": 1,
                    "type": "integer"
                  }
                },
                "required": [
                  "todo"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "page": {
                    "description": "A page's number: 1 for N1",
                    "minimum": 1,
                    "type": "integer"
                  }
                },
                "required": [
                  "page"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "file": {
                    "description": "A file's number: 1 for F1",
                    "minimum": 1,
                    "type": "integer"
                  }
                },
                "required": [
                  "file"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "drawing": {
                    "description": "A drawing's id"
                  }
                },
                "required": [
                  "drawing"
                ],
                "type": "object"
              }
            ]
          }
        },
        "required": [
          "name",
          "target"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "may_resolve": {
      "description": "Set by MCP from the user's preference; a value given is replaced",
      "type": "boolean"
    },
    "replace": {
      "description": "What takes their place",
      "type": "string"
    },
    "text": {
      "description": "Markdown. - [ ], - [?] and - [x] are to-dos: open, to check, done. A to-do's line ends in ^C<n>, which names it: keep it with the line. [[Rib 3]] links to an item of the design by its name, [[Bracket/Hole 1]] to one of another component, ![[Width]] shows a value or a picture in place",
      "type": "string"
    },
    "unmarked": {
      "default": false,
      "description": "The application's: text is without the to-dos' ^C<n> markers, and each to-do keeps the record it had by its words. Leave it out and keep the markers",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "edit_page",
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

Notebook

| Command | Fields | Result |
|---|---|---|
| `edit_page` | `id` and one of `text` (the whole page), `find` with `replace` (words that are there once) and `append`; `links`, `files`, `author`, `may_resolve`; the application's `unmarked` (`text` is without the to-dos' markers) and `continues` (more of the writing that the last undo step is) | `changed` |

## Notebook

| Query | Fields | Result |
|---|---|---|
| `notebook` | `component` (optional) | `pages` (each with `id`, `name`, `component`, `folder`, its `open`, `to_check` and `done` to-dos and its `pin`; `todos_page` for the To-dos page), `folders`, `places` (the Named Places, each with the `target` behind the name), `files` (`id`, `name`, `bytes`, `picture`, `program`), `todos` (the `page` and `line` of each), `component_todos`, `hidden_pins` |
| `notebook_page` | `id`; `text` (optional: the page as it would be with it, and with the `links` given as `edit_page` takes them); `editor` (the application's: `text` without the to-dos' markers, and `editor` in place of `blocks` and `pieces`) | the page with its `text`, `properties`, `blocks` (how it is shown), its `headings`, `links` (each with its `line`, its `column` and its `state`: `found`, `value`, `several`, `missing` or `broken`), `todos` and `pieces` |
| `link_items` | `text`, `component`, `at` (what is at that spot), `limit` | `items`, each with its `target` and the `link` to write; `total` |
| `notebook_search` | `text`, `limit` | `found`: `page`, `line`, `text` |
| `notebook_file` | `name` | its `data` in base64, `picture`, `program` |
| `notebook_pieces` | `drawing` (optional: only what this drawing's sheets show) | the `pieces` of every page, and the `files` |
| `linked_notebook` | `component` (a linked design) | `path`, and the `pages` of that design as its file has them, to be read only; MCP refuses it |
