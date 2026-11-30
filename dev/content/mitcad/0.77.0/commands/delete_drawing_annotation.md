{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "delete_drawing_annotation",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/delete_drawing_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/delete_drawing_annotation.json)

Annotations on drawing views

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/delete_drawing_annotation.json)

## Native command JSON Schema

Deletes annotations (one, or several at once). Its reference: model\_reference \{"command": "delete\_drawing\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_drawing_annotation" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` annotation ` | ` integer ` | No | One annotation by its id |  |
| ` annotations ` | ` array ` of (` integer `) | No | Instead of annotation: several by their ids |  |


### Structure: ` annotations `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "annotation": 3,
    "cmd": "delete_drawing_annotation",
    "drawing": "D1"
  },
  {
    "annotations": [
      3,
      4
    ],
    "cmd": "delete_drawing_annotation",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes annotations (one, or several at once). Its reference: model_reference {\"command\": \"delete_drawing_annotation\"}.",
  "examples": [
    {
      "annotation": 3,
      "cmd": "delete_drawing_annotation",
      "drawing": "D1"
    },
    {
      "annotations": [
        3,
        4
      ],
      "cmd": "delete_drawing_annotation",
      "drawing": "D1"
    }
  ],
  "properties": {
    "annotation": {
      "description": "One annotation by its id",
      "type": "integer"
    },
    "annotations": {
      "description": "Instead of annotation: several by their ids",
      "items": {
        "type": "integer"
      },
      "type": "array"
    },
    "cmd": {
      "const": "delete_drawing_annotation"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "delete_drawing_annotation",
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

Annotations on drawing views

| Command | Fields | Result |
|---|---|---|
| `delete_drawing_annotation` | `drawing`, `annotation` or `annotations` | `deleted`; undo step `Delete annotation 3 of Drawing1` |

## Drawing defaults, sketches, patterns and turned views

**Lines, arcs and texts outside the model.** `add_drawing_annotation`
takes `"type": "line"` (`points`: its two ends), `"arc"` (`points`: its
centre, its start and its end, counter-clockwise from the start; an end
the way the start lies makes a whole circle) and `"text"` with a `view`
(`at`, `text`, `height`), each with `pen` (`thin` (default), `thick`,
`extra_thick` (0.7 mm, ISO 128's extra wide line, mitcad#1402), `hidden`,
`chain`; not a text's) and, instead of a view, a `sheet` (0):
points are sheet millimetres. On the sheet they are kept in sheet
millimetres (a text on the sheet is a text note); in a view in its
coordinates (model millimetres in the view's plane), so that they move,
scale and turn with the view; they pick nothing of the model and follow
nothing else. Their ids are the drawing's annotation ids:
`edit_drawing_annotation` takes `points` (as when added), `pen`, `text`,
`height`, `at` (a text's place) and `move` (a drag on the sheet), undo
steps `Add line 4 to Drawing1`, `Move arc 5 of Drawing1`, `Edit text 6
of Drawing1`; `delete_drawing_annotation` deletes them, and a view's
deletion takes its own along. The `drawing` query lists them among the
sheet's `annotations` in their file form (`type`, `id`, `from` and `to`;
`center`, `radius`, `start`, `end` in radians; `text`, `at`, `height`;
`pen`) with `view` (null on the sheet), `label` (a text's lines joined by
` / `, else `line` or `arc`) and `box`; a view lists their ids under
`sketch`. Group: `sketch` (`A<id>`). Files: a sheet's and a view's
`sketch`, left out when empty. Refused: other annotations' fields on
them, a line of no length, an arc of no size or turning backwards, a
text without its text or place, a pen for a text, `points` or `pen` for
other annotations, a text in a sheet's `sketch` in a file.
