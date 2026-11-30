{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "keep_drawing_model_items",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/keep_drawing_model_items.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/keep_drawing_model_items.json)

The model's items in drawing views

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/keep_drawing_model_items.json)

## Native command JSON Schema

Keeps the model's annotations a view draws as the drawing's own annotations of that view, to be moved and edited without changing the model (the design's drawings only). One undo step. Its reference: model\_reference \{"command": "keep\_drawing\_model\_items"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "keep_drawing_model_items" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |
| ` names ` | ` array ` of (` string `) | No | The model's annotations by the names the drawing query lists; all of the view's when left out |  |


### Structure: ` names `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "keep_drawing_model_items",
    "drawing": "D1",
    "view": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keeps the model's annotations a view draws as the drawing's own annotations of that view, to be moved and edited without changing the model (the design's drawings only). One undo step. Its reference: model_reference {\"command\": \"keep_drawing_model_items\"}.",
  "examples": [
    {
      "cmd": "keep_drawing_model_items",
      "drawing": "D1",
      "view": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "keep_drawing_model_items"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "names": {
      "description": "The model's annotations by the names the drawing query lists; all of the view's when left out",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "view": {
      "description": "The view by its id in the drawing (the drawing query lists them)",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "view"
  ],
  "title": "keep_drawing_model_items",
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

The model's items in drawing views

| Command | Fields | Result |
|---|---|---|
| `keep_drawing_model_items` | `drawing`, `view`, `names` (the model annotations the view draws; all of them when left out) | `annotations` (the new ids), `kept`; one undo step `Keep Offset1 in Drawing1`, `Keep 3 model annotations in Drawing1` |

## The model's items in drawing views

**Kept as the drawing's own.** `keep_drawing_model_items` makes each
model annotation the view draws an annotation of that view, of the type
that drew it, with its format, tolerance, letter, frame or words, and
`kept_from` (the model annotation's name; a rename in the model follows
it, in the same undo step), so that it is moved, dragged and edited as
the drawing's own without changing the model. Its picks are the model's
picks as the view picks them: an edge by its name (with the end or middle
at the measured point where there is one), a round face by its name, a
planar face at the measured point on it (`on_face`), a vertex as the end
of an edge there; refused (with why) for construction geometry or a
whole body, for a view that does not draw it, and for a datum letter the
drawing has already. A kept note keeps its words as they were. A hole
callout is kept as the drawing's own `hole_callout` on the same pick
(mitcad#2054), not as a note of its words: it follows the hole and takes
Text Before, Text After and Replace Value. Files: an annotation's
`kept_from`, left out when none.

## A drawing's own hole callouts

A drawing annotation of the type `hole_callout` (`add_drawing_annotation`
on a view, as the other leaders) writes a hole's size information on a
leader note, picked on the view instead of a hole table:

- `keep_drawing_model_items` keeps a model hole callout as a drawing
  `hole_callout` on the same pick (*The model's items in drawing views*).
