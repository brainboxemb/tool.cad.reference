{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "edit_drawing_line",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/edit_drawing_line.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/edit_drawing_line.json)

Line styles in drawing views

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/edit_drawing_line.json)

## Native command JSON Schema

A width and a pattern for the lines of an edge, a body or an occurrence in one view, or (reset) the view's own lines again. Not on a cut sheet. Its reference: model\_reference \{"command": "edit\_drawing\_line"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_line" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |
| ` at ` | ` array ` of (` number `) | No | A point on the view: the edge a click there picks: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` body ` | ` string ` | No | Instead of at: the body (F2.b0) |  |
| ` edge ` | ` string ` | No | With body: the edge's topological name |  |
| ` occurrence ` | ` string ` | No | With body: the occurrence path that places it (O1/O4) |  |
| ` of ` | ` string ` | No | What of the edge picked at at: its lines (the default), its body's or its occurrence's | enum: ` ["edge", "body", "component"] ` |
| ` pattern ` | ` string ` | No | The lines' pattern | enum: ` ["continuous", "dashed", "chain", "phantom"] ` |
| ` reset ` | ` boolean ` | No | The view's own lines again: the choice removed | default: ` false ` |
| ` width ` | ` string ` | No | The lines' width | enum: ` ["thin", "thick", "extra_thick"] ` |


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
    "cmd": "edit_drawing_line",
    "drawing": "D1",
    "of": "body",
    "view": 1,
    "width": "thick"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A width and a pattern for the lines of an edge, a body or an occurrence in one view, or (reset) the view's own lines again. Not on a cut sheet. Its reference: model_reference {\"command\": \"edit_drawing_line\"}.",
  "examples": [
    {
      "at": [
        110,
        140
      ],
      "cmd": "edit_drawing_line",
      "drawing": "D1",
      "of": "body",
      "view": 1,
      "width": "thick"
    }
  ],
  "properties": {
    "at": {
      "description": "A point on the view: the edge a click there picks: [x, y] in sheet mm",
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
      "const": "edit_drawing_line"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "edge": {
      "description": "With body: the edge's topological name",
      "type": "string"
    },
    "occurrence": {
      "description": "With body: the occurrence path that places it (O1/O4)",
      "type": "string"
    },
    "of": {
      "description": "What of the edge picked at at: its lines (the default), its body's or its occurrence's",
      "enum": [
        "edge",
        "body",
        "component"
      ],
      "type": "string"
    },
    "pattern": {
      "description": "The lines' pattern",
      "enum": [
        "continuous",
        "dashed",
        "chain",
        "phantom"
      ],
      "type": "string"
    },
    "reset": {
      "default": false,
      "description": "The view's own lines again: the choice removed",
      "type": "boolean"
    },
    "view": {
      "description": "The view by its id in the drawing (the drawing query lists them)",
      "minimum": 1,
      "type": "integer"
    },
    "width": {
      "description": "The lines' width",
      "enum": [
        "thin",
        "thick",
        "extra_thick"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "view"
  ],
  "title": "edit_drawing_line",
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

Line styles in drawing views

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_line` | `drawing`, `view`; what: `body`, `occurrence`, `edge` (as a pick names them: an edge of a body by its topological name, a body alone, or an `occurrence` alone: every body it and its occurrences place), or `at` (a sheet point on the view: the edge a click there picks, `drawing_pick`'s `"want": "edge"`) with `of` (`edge` (default), `body`, `component`: the occurrence that places the picked body); `width` (`thin`, `thick`, `extra_thick`) and `pattern` (`continuous`, `dashed`, `chain`, `phantom`), one or both (a new choice starts wide and continuous, an existing one keeps the part not given); or `reset: true` | `drawing`, `view`, `line` (the choice as kept, null after a reset); undo step `Edit line in view 1 of Drawing1` or `Reset line in view 1 of Drawing1`; a reset of what has no choice changes nothing |

## Line styles in drawing views

```json
{"cmd": "edit_drawing_line", "drawing": "D1", "view": 1, "body": "F2.b0",
 "edge": "E{F2:end(r{…})|F2:side(c1[c4,c2])}", "width": "thick", "pattern": "phantom"}
```

The application: Edit Line… in a projected edge's menu (app/COMMANDS.md,
"Drawings"). Tests: `core/model-tests/drawing-views/src/line_style_tests.rs`
(mock kernel: an edge's lines following its edge when the model changes;
a body's lines and the edge's choice winning; a click's edge, its body,
the refusals; the ranks of occurrences; the file and undo; the SVG, PDF
and DXF exports with the DXF line types and weights),
`core/dxf/tests/files/write.rs` (line types and weights written and read back,
scaled, R12), `app/tests/drawing_tools.cpp` (the patterns, the command
and the log line), `tools/ui-drawing-edge-line-test.sh` and
`tools/ui-windows-drawing-edge-line-test.ps1`
(`app.ui-windows-drawing-edge-line`) on the shared steps
`tools/ui-scripts/drawing-edge-line.mitcad-ui`.
