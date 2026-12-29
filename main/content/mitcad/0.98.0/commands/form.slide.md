{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "form.slide",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/form.slide.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/form.slide.json)

Form: an edge or loop slid over the faces beside it

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/form.slide.json)

## Native command JSON Schema

Slides a cage edge, or a chain or loop of edges that meet, over the faces beside it: each vertex goes that part of the way along its own edge leading away on the chosen side, so a loop on a curved cage follows the cage (Edit Form's Slide Edge). Faces, ids and creases stay. Refused when the edges branch or do not meet, or when a vertex has no edge or more than one leading away on that side. Result: moved; undo step Slide Edge in \<Form\>. Its reference: model\_reference \{"command": "form.slide"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by ` | ` number ` | Yes | The part of the way to the next edge: positive to the left of the first edge from a to b, seen from outside; negative to its right | minimum: ` -0.99 `; maximum: ` 0.99 ` |
| ` cmd ` | ` "form.slide" ` | Yes |  |  |
| ` edges ` | ` array ` of (` array ` of (` integer `)) | Yes | The edges: one, or one chain or loop; the first one's direction says which side is which |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |


### Structure: ` edges `

- ` Array item ` — ` array ` of (` integer `): An edge: \[a, b\], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them); minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "by": 0.25,
    "cmd": "form.slide",
    "edges": [
      [
        9,
        10
      ],
      [
        10,
        11
      ]
    ],
    "form": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Slides a cage edge, or a chain or loop of edges that meet, over the faces beside it: each vertex goes that part of the way along its own edge leading away on the chosen side, so a loop on a curved cage follows the cage (Edit Form's Slide Edge). Faces, ids and creases stay. Refused when the edges branch or do not meet, or when a vertex has no edge or more than one leading away on that side. Result: moved; undo step Slide Edge in <Form>. Its reference: model_reference {\"command\": \"form.slide\"}.",
  "examples": [
    {
      "by": 0.25,
      "cmd": "form.slide",
      "edges": [
        [
          9,
          10
        ],
        [
          10,
          11
        ]
      ],
      "form": "F1"
    }
  ],
  "properties": {
    "by": {
      "description": "The part of the way to the next edge: positive to the left of the first edge from a to b, seen from outside; negative to its right",
      "maximum": 0.99,
      "minimum": -0.99,
      "type": "number"
    },
    "cmd": {
      "const": "form.slide"
    },
    "edges": {
      "description": "The edges: one, or one chain or loop; the first one's direction says which side is which",
      "items": {
        "description": "An edge: [a, b], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
        "items": {
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "form": {
      "description": "The Form (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "preview": {
      "default": false,
      "description": "Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "form",
    "edges",
    "by"
  ],
  "title": "form.slide",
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

Form: an edge or loop slid over the faces beside it

| Command | Fields | Result |
|---|---|---|
| `form.slide` | `form`, `edges` ([a, b], ids in the whole cage: one edge, or one chain or loop), `by` (-0.99 to 0.99: the part of the way to the next edge), `preview` | `moved`: the stored vertices that moved; undo step `Slide Edge in Form1` |

## Form: an edge or loop slid over the faces beside it

`form.slide` moves an edge of a Form's cage, or a chain or loop of edges
that meet, towards the next edges without a change of the cage's
connectivity (Edit Form's Slide Edge):

| Command | Fields | Result |
|---|---|---|
| `form.slide` | `form`, `edges` ([a, b], ids in the whole cage: one edge, or one chain or loop), `by` (-0.99 to 0.99: the part of the way to the next edge), `preview` | `moved`: the stored vertices that moved; undo step `Slide Edge in Form1` |

Refused in words, with nothing changed:

```json
{"cmd": "form.slide", "form": "F1", "edges": [[9, 10], [10, 11]], "by": 0.25}
```

Code: `slide_edges` in `core/subdiv/src/slide.rs`, the command in
`core/model-api/src/form.rs`. Tests: `core/subdiv/src/slide.rs` (a loop on
an uneven cage both ways, one edge, each refusal, a symmetric cage) and
`a_loop_slides_as_one_step` in `core/model-tests/api/src/form_tests.rs`
(the preview equal to the edit, one undo step).
