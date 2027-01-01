{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "hide_drawing_center_mark",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/hide_drawing_center_mark.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/hide_drawing_center_mark.json)

Hidden lines and center marks

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/hide_drawing_center_mark.json)

## Native command JSON Schema

Hides one automatic center mark or centerline of a view (mitcad#5933), kept by the model's name of its circle's edge or its round face so it stays hidden when the model changes and while Center Marks is off. One undo step. Refused where the view's Center Marks is off or none lies at at. Result: drawing, view, mark. Its reference: model\_reference \{"command": "hide\_drawing\_center\_mark"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "hide_drawing_center_mark" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |
| ` at ` | ` array ` of (` number `) | No | A point on the mark's or the centerline's line on the sheet: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` body ` | ` string ` | No | Instead of at: the body (F2.b0) |  |
| ` edge ` | ` string ` | No | With body: an edge of the circle a center mark marks |  |
| ` face ` | ` string ` | No | With body: a round face a centerline runs along |  |
| ` occurrence ` | ` string ` | No | With body: the occurrence path that places it (O1/O4) |  |
| ` within ` | ` number ` | No | With at: how far from it the line may lie, sheet mm (default 1.5) |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      110,
      140
    ],
    "cmd": "hide_drawing_center_mark",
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
  "description": "Hides one automatic center mark or centerline of a view (mitcad#5933), kept by the model's name of its circle's edge or its round face so it stays hidden when the model changes and while Center Marks is off. One undo step. Refused where the view's Center Marks is off or none lies at at. Result: drawing, view, mark. Its reference: model_reference {\"command\": \"hide_drawing_center_mark\"}.",
  "examples": [
    {
      "at": [
        110,
        140
      ],
      "cmd": "hide_drawing_center_mark",
      "drawing": "D1",
      "view": 1
    }
  ],
  "properties": {
    "at": {
      "description": "A point on the mark's or the centerline's line on the sheet: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "body": {
      "description": "Instead of at: the body (F2.b0)",
      "type": "string"
    },
    "cmd": {
      "const": "hide_drawing_center_mark"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "edge": {
      "description": "With body: an edge of the circle a center mark marks",
      "type": "string"
    },
    "face": {
      "description": "With body: a round face a centerline runs along",
      "type": "string"
    },
    "occurrence": {
      "description": "With body: the occurrence path that places it (O1/O4)",
      "type": "string"
    },
    "view": {
      "description": "The view by its id in the drawing (the drawing query lists them)",
      "minimum": 1,
      "type": "integer"
    },
    "within": {
      "description": "With at: how far from it the line may lie, sheet mm (default 1.5)",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "view"
  ],
  "title": "hide_drawing_center_mark",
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
| `hide_drawing_center_mark` | `drawing`, `view`; `at` (a sheet point on the mark's arms or on the centreline as drawn, its gaps too) with `within` (sheet mm, default 1.5), or `body` (with `occurrence`) and `edge` (a circle the mark marks) or `face` (a round face the centreline runs along) | `drawing`, `view`, `mark` (as kept); undo step `Hide center mark in view 1 of Drawing1`; one hidden already changes nothing |

## Hidden lines and center marks

| Query | Fields | Result |
|---|---|---|
| `drawing_center_mark` | `drawing`, `view`, `at`, `within` (as `hide_drawing_center_mark`'s) | `drawing`, `view`, `mark`: what `hide_drawing_center_mark` would keep, null where the view draws no automatic mark there or its Center Marks is off (the menu's Hide) |

```json
{"cmd": "edit_drawing_line", "drawing": "D1", "view": 1, "shown": false,
 "edges": [{"body": "F2.b0", "edge": "E{…}"}, {"body": "F2.b0", "edge": "E{…}"}]}
{"cmd": "hide_drawing_center_mark", "drawing": "D1", "view": 1, "at": [110, 140]}
{"query": "drawing_center_mark", "drawing": "D1", "view": 1, "at": [110, 140], "within": 1.5}
```

- **Centre marks.** `hide_drawing_center_mark` keeps the mark in the
  view's `hidden_marks` (`DrawingView::hidden_marks`, `HiddenMark`): a
  centre mark by an edge of its circle (concentric circles share one mark:
  any of them names it), a centreline by a round face along it (the faces
  of a stepped shaft share one: the whole centreline goes), each of its
  body where its occurrence places it, so it stays hidden when the model
  changes and while Center Marks is off and on again. The picks, the
  snaps and the ends a dimension takes no longer find it. A component's
  copied drawing maps them, an occurrence moved takes their paths along.
  The `drawing` query's view gives `hidden_marks`.

Refused: `hide_drawing_center_mark` on a view whose Center Marks is off,
where no automatic mark lies within `within` of `at`, `at` together with
names, a body without an edge or a face or with both; a cut sheet.
