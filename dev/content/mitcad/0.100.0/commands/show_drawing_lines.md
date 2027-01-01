{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "show_drawing_lines",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/show_drawing_lines.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/show_drawing_lines.json)

Hidden lines and center marks

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/show_drawing_lines.json)

## Native command JSON Schema

Show All Lines (mitcad#5933): every line a view's choices leave out (edit\_drawing\_line's shown false) drawn again, one undo step; nothing to show changes nothing. Result: drawing, view, shown (how many choices). Its reference: model\_reference \{"command": "show\_drawing\_lines"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "show_drawing_lines" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "show_drawing_lines",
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
  "description": "Show All Lines (mitcad#5933): every line a view's choices leave out (edit_drawing_line's shown false) drawn again, one undo step; nothing to show changes nothing. Result: drawing, view, shown (how many choices). Its reference: model_reference {\"command\": \"show_drawing_lines\"}.",
  "examples": [
    {
      "cmd": "show_drawing_lines",
      "drawing": "D1",
      "view": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "show_drawing_lines"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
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
  "title": "show_drawing_lines",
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

Hidden lines and center marks

| Command | Fields | Result |
|---|---|---|
| `show_drawing_lines` | `drawing`, `view` | `drawing`, `view`, `shown` (how many choices drew their lines again); undo step `Show all lines in view 1 of Drawing1`; none left out changes nothing |

## Hidden lines and center marks

- **Back again.** `show_drawing_lines` (*Show All Lines*) sets every
  choice of the view shown; `reset` of a body's or an occurrence's choice
  (*Reset to View Style* of Its Body or Its Component) also draws again
  the lines of the edges (and bodies) it covers that were left out.

## Hide one edge of a view

An edge given `shown` alone in `edit_drawing_line` is left out of one view,
or drawn there again, and nothing else of its lines is chosen (the
application's Hide Edge and Show Edge…):

- **What is kept.** The view's `lines` get a choice with `shown: false` and
  `plain: true` (`LineStyle::plain`, written only when true): only whether
  the lines are drawn is chosen. Shown again its choice goes (`line` null),
  unless its body's or its component's lines are left out: then it stays,
  so that the edge is drawn. While a plain choice is shown (after
  `show_drawing_lines` too) the edge's lines keep the view's own pens, a
  tangent edge's narrow one. A `width`, a `pattern` or a `color` given makes
  it a choice of a look, as before; an edge that has one keeps it while it
  is hidden and shown.
