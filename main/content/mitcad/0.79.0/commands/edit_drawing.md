{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "edit_drawing",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/edit_drawing.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/edit_drawing.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/edit_drawing.json)

## Native command JSON Schema

Renames a drawing and sets the defaults of its dimensions and annotations. Result: drawing. Its reference: model\_reference \{"command": "edit\_drawing"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` decimals ` | ` integer \| null ` | No | The decimals of its dimensions and annotations without their own; null sets it back to its default |  |
| ` name ` | ` string ` | No | Its new name |  |
| ` standard ` | ` string ` | No | The dimensioning standard: iso (ISO 129-1, values along their dimension lines) or asme (ASME Y14.5, values horizontal in a break of the line; inch values without a leading zero or the unit); every dimension of the drawing follows | enum: ` ["iso", "asme"] ` |
| ` text_height ` | ` number \| null ` | No | The letters' height of its annotations without their own, mm; null sets it back to its default |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_drawing",
    "decimals": 1,
    "drawing": "D1",
    "name": "Bracket"
  },
  {
    "cmd": "edit_drawing",
    "drawing": "D1",
    "standard": "asme"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a drawing and sets the defaults of its dimensions and annotations. Result: drawing. Its reference: model_reference {\"command\": \"edit_drawing\"}.",
  "examples": [
    {
      "cmd": "edit_drawing",
      "decimals": 1,
      "drawing": "D1",
      "name": "Bracket"
    },
    {
      "cmd": "edit_drawing",
      "drawing": "D1",
      "standard": "asme"
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_drawing"
    },
    "decimals": {
      "description": "The decimals of its dimensions and annotations without their own; null sets it back to its default",
      "type": [
        "integer",
        "null"
      ]
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "name": {
      "description": "Its new name",
      "type": "string"
    },
    "standard": {
      "description": "The dimensioning standard: iso (ISO 129-1, values along their dimension lines) or asme (ASME Y14.5, values horizontal in a break of the line; inch values without a leading zero or the unit); every dimension of the drawing follows",
      "enum": [
        "iso",
        "asme"
      ],
      "type": "string"
    },
    "text_height": {
      "description": "The letters' height of its annotations without their own, mm; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "edit_drawing",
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

Drawings in the design

| Command | Fields | Result |
|---|---|---|
| `edit_drawing` | `drawing`, `name` | undo step `Rename Drawing1` |

## Drawings: the dimensioning standard

- **Commands.** `add_drawing` takes `standard` (`iso`, `asme`); left out,
  the template's (`template`), else `iso`. `edit_drawing` takes `standard`
  (undo step `Edit Drawing1`): every dimension of the drawing follows. The
  `drawing` query gives `standard`. File: the drawing's
  `defaults.standard`, left out for `iso`, so drawings and files of before
  open as ISO and are written as they were.

## Weld symbols on drawing views

Weld symbols (mitcad#2350): a drawing annotation of the type `weld` on a
view, drawn by the drawing's standard (`edit_drawing`'s `standard`, a
template's default): **ISO 2553** under `iso`, **AWS A2.4** under `asme`.
For a drawing of a BUILD design, `propose_drawing_welds` proposes one for
each joint of the chosen members.

## Drawing defaults, sketches, patterns and turned views

**The drawing's decimals and letters.** `add_drawing` and
`edit_drawing` take `decimals` (0 to 6) and `text_height` (paper mm,
more than 0 and at most 100); `edit_drawing` takes `null` for none (undo
step `Edit Drawing1`; `Rename Drawing1` for a name alone). They are what
every dimension and annotation of the drawing takes unless it has its
own: a dimension's value its `format`'s `decimals` (else the drawing's,
else as many as it needs, up to three), and the retrieved sketch
dimensions the drawing's; an annotation's letters (dimensions, leaders,
datum labels, frames, finish symbols, balloons, tables, whose cells and
rows grow with them) its own `height`, else the drawing's, else 3.5 mm;
a text note's and a text's likewise. `add_drawing_annotation` and
`edit_drawing_annotation` take `height` for every annotation now
(`null`: the drawing's again; before, a text note's only). The
`drawing` query gives the drawing's `decimals` and `text_height` (null
when none). File: the drawing's `defaults` (`decimals`, `text_height`),
an annotation's `height`; left out when none.

## Cut sheets

The generic drawing commands work on a cut sheet's parts as on views:
`edit_drawing_view` with `place`, `move` or `rotation` (any other field
is refused), `delete_drawing_view`, `edit_drawing` (its name),
`delete_drawing`; `add_drawing_view` is refused. `export_drawing` with
the cut sheet as `drawing` writes it as `export_cut_sheet` does, without
labels.
