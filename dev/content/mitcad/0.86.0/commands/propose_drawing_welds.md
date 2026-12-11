{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "propose_drawing_welds",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/propose_drawing_welds.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/propose_drawing_welds.json)

Weld symbols on drawing views

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/propose_drawing_welds.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Weld symbols on drawing views

| Command | Fields | Result |
|---|---|---|
| `propose_drawing_welds` | `drawing`, `view`, `members` (components of BUILD parts) and/or `picks` (annotation picks on the view, each the member its body is of); every joint the view shows when both are left out; `weld` (what each new proposal gets; a fillet on the arrow side when left out) | `annotations` (the new ids), `updated` (proposals whose edge was found again), `removed` (proposals of joints no longer there), `skipped` (`{"joint", "why"}`); one undo step `Propose weld symbol 3 in Drawing1`, `Propose 4 weld symbols in Drawing1`, `Update the proposed weld symbols of Drawing1`; nothing changed, no step |

## Weld symbols on drawing views

Weld symbols (mitcad#2350): a drawing annotation of the type `weld` on a
view, drawn by the drawing's standard (`edit_drawing`'s `standard`, a
template's default): **ISO 2553** under `iso`, **AWS A2.4** under `asme`.
For a drawing of a BUILD design, `propose_drawing_welds` proposes one for
each joint of the chosen members.

Code: `core/model/src/drawing/annotate_def.rs` (`AnnotationType::Weld`,
`WeldSymbol`, `WeldSide` and their checks), `core/model-drawing/src/weld.rs`
(the layout by both standards), `core/model-drawing/src/annotate.rs` (its
place, move and turn), `core/model-api/src/drawing_annotations.rs` (the
commands' `weld`, the label), `core/model-api/src/drawing_welds.rs`
(`propose_drawing_welds`). Tests: `core/model-drawing/src/weld_tests.rs`
(every basic symbol on its side by both standards, mirrored from one to
the other, each its own shape; the identification line; sizes and
lengths by each standard; all around, the flag, the tail; a line running
left; contours, finishes, blended toes; staggered: AWS A2.4's offset,
ISO 2553's staggered mark and its place between the texts; the checks),
`core/model-tests/drawing-views/src/weld_symbol_tests.rs` (a weld symbol
on an edge under ISO and ASME, the default fillet, edited, moved, the
design file, the SVG, DXF and PDF exports, refusals),
`core/model-tests/build-frames/src/weld_proposal_tests.rs` (a two-member
T: one fillet all around keyed by its joint, a member picked, proposing
again keeping an edited one, a deleted one back with the weld asked
for; two members crossing side by side: a fillet all around where they
touch; a joint touching along no edge skipped in words naming it),
`app/tests/drawing_weld_tools.cpp` and the UI test
`tools/ui-scripts/drawing-weld.mitcad-ui` (Linux, Windows, macOS). With
`"from_model": true` the proposals come from the model's Weld features
instead (mitcad#2644, [Weld](#weld)).
Pictures of every symbol by both standards: `tools/look-drawing-weld.sh`
(the example `core/model-drawing/examples/weld_look.rs`).

### Weld > Weld symbols from the model's welds

`propose_drawing_welds` with `"from_model": true` (see [Weld symbols on
drawing views](#weld-symbols-on-drawing-views)) proposes the symbols of the model's welds instead of
BUILD's joints: each Weld feature that is built and whose first part the
view shows gets the symbol its definition gives, its arrow on one of its
joint edges the view draws as a visible line (the longest seen), keyed by
the weld (`joint`: `"weld:<uid>"`). A fillet is written by its leg (`z`),
a groove as a V (a square butt at an angle of 0) of its depth, spots as
a spot of their diameter with their count on the arrow's joint edge, a
stake weld as a seam of its width; an intermittent weld with its count on
that edge, its length and pitch; on the arrow side, the other side or
both as the weld's `side`; all around when its joint edges close; its
process as the tail. Sizes are in the sheet's length unit (else the
design's). `picks` (picks of parts on the view) limits the proposal to
the welds of those parts; `weld` and `members` are refused with
`from_model`. Proposing again keeps a symbol as edited, finds its edge
again when its pick is gone, and removes those of welds no longer built
or no longer in the design; all in one undo step.
