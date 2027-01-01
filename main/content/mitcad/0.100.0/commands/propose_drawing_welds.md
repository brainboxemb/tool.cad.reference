{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "propose_drawing_welds",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/propose_drawing_welds.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/propose_drawing_welds.json)

Weld symbols on drawing views \> \`propose\_drawing\_welds\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/propose_drawing_welds.json)

## Native command JSON Schema

Proposes a weld symbol for each BUILD joint of the given members (all the view shows when left out) whose parts the view shows: a fillet round the meeting part's section, all around where the joint closes, on an edge of the joint. Proposing again keeps edited proposals, adds new joints' and removes those of joints no longer there. One undo step. Its reference: model\_reference \{"command": "propose\_drawing\_welds"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "propose_drawing_welds" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |
| ` from_model ` | ` boolean ` | No | The symbols of the model's Weld features instead of BUILD's joints (mitcad#2644): each built weld whose first part the view shows, as its definition gives it; picks limit them to the welds of the parts picked; members and weld are refused |  |
| ` members ` | ` array ` of (` string `) | No | The members (BUILD parts) by their components; every joint the view shows when left out |  |
| ` picks ` | ` array ` of (` object `) | No | Instead of members or with them: picks on the view (as an annotation's), each the member its body is of |  |
| ` weld ` | ` object ` | No | The weld each new proposal gets (sizes, tail); a fillet on the arrow side when left out (model\_reference \{"section": "Weld symbols on drawing views"\}) |  |


### Structure: ` members `

- ` Array item ` — ` string `

### Structure: ` picks `

- ` Array item ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "propose_drawing_welds",
    "drawing": "D1",
    "view": 1
  },
  {
    "cmd": "propose_drawing_welds",
    "drawing": "D1",
    "members": [
      "C2",
      "C3"
    ],
    "view": 1,
    "weld": {
      "arrow_side": {
        "size": 4,
        "symbol": "fillet"
      },
      "tail": "135"
    }
  },
  {
    "cmd": "propose_drawing_welds",
    "drawing": "D1",
    "from_model": true,
    "view": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Proposes a weld symbol for each BUILD joint of the given members (all the view shows when left out) whose parts the view shows: a fillet round the meeting part's section, all around where the joint closes, on an edge of the joint. Proposing again keeps edited proposals, adds new joints' and removes those of joints no longer there. One undo step. Its reference: model_reference {\"command\": \"propose_drawing_welds\"}.",
  "examples": [
    {
      "cmd": "propose_drawing_welds",
      "drawing": "D1",
      "view": 1
    },
    {
      "cmd": "propose_drawing_welds",
      "drawing": "D1",
      "members": [
        "C2",
        "C3"
      ],
      "view": 1,
      "weld": {
        "arrow_side": {
          "size": 4,
          "symbol": "fillet"
        },
        "tail": "135"
      }
    },
    {
      "cmd": "propose_drawing_welds",
      "drawing": "D1",
      "from_model": true,
      "view": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "propose_drawing_welds"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "from_model": {
      "description": "The symbols of the model's Weld features instead of BUILD's joints (mitcad#2644): each built weld whose first part the view shows, as its definition gives it; picks limit them to the welds of the parts picked; members and weld are refused",
      "type": "boolean"
    },
    "members": {
      "description": "The members (BUILD parts) by their components; every joint the view shows when left out",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "picks": {
      "description": "Instead of members or with them: picks on the view (as an annotation's), each the member its body is of",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "view": {
      "description": "The view by its id in the drawing (the drawing query lists them)",
      "minimum": 1,
      "type": "integer"
    },
    "weld": {
      "description": "The weld each new proposal gets (sizes, tail); a fillet on the arrow side when left out (model_reference {\"section\": \"Weld symbols on drawing views\"})",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "view"
  ],
  "title": "propose_drawing_welds",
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

Weld symbols on drawing views > `propose_drawing_welds`

| Command | Fields | Result |
|---|---|---|
| `propose_drawing_welds` | `drawing`, `view`, `members` (components of BUILD parts) and/or `picks` (annotation picks on the view, each the member its body is of); every joint the view shows when both are left out; `weld` (what each new proposal gets; a fillet on the arrow side when left out); `from_model` (the model's Weld features instead of BUILD's joints) | `annotations` (the new ids), `updated` (proposals whose edge was found again), `removed` (proposals of joints no longer there), `skipped` (`{"joint", "why"}`); one undo step `Propose weld symbol 3 in Drawing1`, `Propose 4 weld symbols in Drawing1`, `Update the proposed weld symbols of Drawing1`; nothing changed, no step |

#### Feature definitions > weld > Weld symbols from the model's welds

The symbols proposed from the model's Weld features (`propose_drawing_welds`
with `"from_model": true`):
[`propose_drawing_welds`](drawing-annotations.md#propose_drawing_welds).
welds that are not built or not in the design; all in one undo step.

# Drawing annotations

Each command and query of this topic has one entry, a heading with its
name: [`add_annotation`](#add_annotation), [`edit_annotation`](#edit_annotation),
[`delete_annotation`](#delete_annotation), [`annotations`](#annotations-1),
[`next_datum_letter`](#next_datum_letter),
[`geometric_characteristics`](#geometric_characteristics),
[`set_annotation_text_height`](#set_annotation_text_height),
[`annotation_text_height`](#annotation_text_height) (the model's
annotations); [`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation),
[`delete_drawing_annotation`](#delete_drawing_annotation),
[`propose_drawing_welds`](#propose_drawing_welds),
[`drawing_pick`](#drawing_pick), [`drawing_snap`](#drawing_snap),
[`drawing`](#drawing) (a drawing's annotations, picks and sheets);
[`edit_drawing_sheet`](#edit_drawing_sheet),
[`edit_drawing_title_block`](#edit_drawing_title_block) (sheets and title
blocks); [`sheet_metal_list`](#sheet_metal_list). The sections before
the entries say what the entries share: the annotations' fields, the
picks on a drawing's views, the annotation types and how they are drawn.

## Weld symbols on drawing views

A drawing annotation of the type `weld` on a view, drawn by the drawing's
standard (`edit_drawing`'s `standard`, a template's default): **ISO 2553**
under `iso`, **AWS A2.4** under `asme`. [`propose_drawing_welds`](#propose_drawing_welds)
proposes them for BUILD's joints or the model's welds.
