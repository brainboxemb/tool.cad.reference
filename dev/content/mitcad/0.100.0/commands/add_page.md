{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_page",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_page.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_page.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_page.json)

## Native command JSON Schema

Makes a page in a component's Notebook, one undo step. Every checkbox becomes a to-do with a number. A name the folder has gets a number. What an agent writes waits for the user's review before agents read it again. Result: id, name. Its reference: model\_reference \{"command": "add\_page"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_page" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The page's name |  |
| ` author ` | ` string ` | No | Set by MCP to the client's name; a value given is replaced |  |
| ` component ` | ` string ` | No | The component whose Notebook it is (C2); left out: the root's |  |
| ` files ` | ` array ` of (` object `) | No | Pictures and files the text shows or links to, kept with it in one undo step |  |
| ` folder ` | ` string ` | No | The folder's path (Tests/Loads), made when it is not there; left out: the top |  |
| ` links ` | ` array ` of (` object `) | No | What links of the text are about, needed only where a name fits several items: such a link stays unresolved, it is never guessed. A target given for a link that has one already takes its place |  |
| ` may_resolve ` | ` boolean ` | No | Set by MCP from the user's preference; a value given is replaced |  |
| ` text ` | ` string ` | No | Markdown. - \[ \], - \[?\] and - \[x\] are to-dos: open, to check, done. A to-do's line ends in ^C\<n\>, which names it: keep it with the line. \[\[Rib 3\]\] links to an item of the design by its name, \[\[Bracket/Hole 1\]\] to one of another component, !\[\[Width\]\] shows a value or a picture in place |  |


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
    "cmd": "add_page",
    "name": "Test results",
    "text": "# Load test\n[[Rib 3]] bent at 40 N.\n- [ ] Make [[Rib 3]] 4 mm"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a page in a component's Notebook, one undo step. Every checkbox becomes a to-do with a number. A name the folder has gets a number. What an agent writes waits for the user's review before agents read it again. Result: id, name. Its reference: model_reference {\"command\": \"add_page\"}.",
  "examples": [
    {
      "cmd": "add_page",
      "name": "Test results",
      "text": "# Load test\n[[Rib 3]] bent at 40 N.\n- [ ] Make [[Rib 3]] 4 mm"
    }
  ],
  "properties": {
    "author": {
      "description": "Set by MCP to the client's name; a value given is replaced",
      "type": "string"
    },
    "cmd": {
      "const": "add_page"
    },
    "component": {
      "description": "The component whose Notebook it is (C2); left out: the root's",
      "type": "string"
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
    "folder": {
      "description": "The folder's path (Tests/Loads), made when it is not there; left out: the top",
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
    "name": {
      "description": "The page's name",
      "type": "string"
    },
    "text": {
      "description": "Markdown. - [ ], - [?] and - [x] are to-dos: open, to check, done. A to-do's line ends in ^C<n>, which names it: keep it with the line. [[Rib 3]] links to an item of the design by its name, [[Bracket/Hole 1]] to one of another component, ![[Width]] shows a value or a picture in place",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "add_page",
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
| `add_page` | `name`; `component` (default the root), `folder` (`Tests/Loads`), `text`, `links` (`[{"name", "target", "line", "column"}]`, the last two optional), `files` (`[{"name", "data"}]`, base64), `author`, `may_resolve` | `id` (`N1`), `name` |
