{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drawing_center_mark",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/drawing_center_mark.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/drawing_center_mark.json)

Hidden lines and center marks in drawing views

## Native reference text

Hidden lines and center marks in drawing views

| Query | Fields | Result |
|---|---|---|
| `drawing_center_mark` | `drawing`, `view`, `at`, `within` (as `hide_drawing_center_mark`'s) | `drawing`, `view`, `mark`: what `hide_drawing_center_mark` would keep, null where the view draws no automatic mark there or its Center Marks is off (the menu's Hide) |

## Hidden lines and center marks in drawing views

```json
{"cmd": "edit_drawing_line", "drawing": "D1", "view": 1, "shown": false,
 "edges": [{"body": "F2.b0", "edge": "E{…}"}, {"body": "F2.b0", "edge": "E{…}"}]}
{"cmd": "hide_drawing_center_mark", "drawing": "D1", "view": 1, "at": [110, 140]}
{"query": "drawing_center_mark", "drawing": "D1", "view": 1, "at": [110, 140], "within": 1.5}
```
