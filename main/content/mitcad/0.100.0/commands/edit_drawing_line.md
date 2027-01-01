{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_drawing_line",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_drawing_line.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_drawing_line.json)

Line styles in drawing views

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_drawing_line.json)

## Native command JSON Schema

A width, a pattern, a color and whether they are drawn for the lines of an edge, a body or an occurrence in one view, or (reset) the view's own lines again; several edges at once with edges, one undo step (mitcad#5933). A new choice starts as its lines are drawn. An edge given only shown is hidden or drawn again and nothing else (Hide Edge, Show Edge…); the drawing query's view lists such edges in hidden\_edges. Not on a cut sheet. Its reference: model\_reference \{"command": "edit\_drawing\_line"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_line" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |
| ` at ` | ` array ` of (` number `) | No | A point on the view: the edge a click there picks: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` body ` | ` string ` | No | Instead of at: the body (F2.b0) |  |
| ` color ` | ` string ` | No | The visible lines' color; auto: the sheet's ink | enum: ` ["auto", "red", "yellow", "green", "cyan", "blue", "magenta", "gray"] ` |
| ` edge ` | ` string ` | No | With body: the edge's topological name |  |
| ` edges ` | ` array ` of (` object `) | No | Instead of at, body, occurrence and edge: several edges of the view, each by its body, occurrence and topological name, given the same choice (result: lines) |  |
| ` occurrence ` | ` string ` | No | With body: the occurrence path that places it (O1/O4) |  |
| ` of ` | ` string ` | No | What of the edge picked at at: its lines (the default), its body's or its occurrence's | enum: ` ["edge", "body", "component"] ` |
| ` pattern ` | ` string ` | No | The lines' pattern | enum: ` ["continuous", "dashed", "chain", "phantom"] ` |
| ` reset ` | ` boolean ` | No | The view's own lines again: the choice removed (of a body or an occurrence: the lines of its edges left out drawn again too) | default: ` false ` |
| ` shown ` | ` boolean ` | No | Whether the lines are drawn: false leaves them out of the view (its hidden lines too), on the sheet, in print and in the exported files | default: ` true ` |
| ` width ` | ` string ` | No | The lines' width | enum: ` ["thin", "thick", "extra_thick"] ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` edges `

- ` Array item ` — ` object `
    - ` body ` — ` string ` (required in this object)
    - ` edge ` — ` string ` (required in this object)
    - ` occurrence ` — ` string `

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
  "description": "A width, a pattern, a color and whether they are drawn for the lines of an edge, a body or an occurrence in one view, or (reset) the view's own lines again; several edges at once with edges, one undo step (mitcad#5933). A new choice starts as its lines are drawn. An edge given only shown is hidden or drawn again and nothing else (Hide Edge, Show Edge…); the drawing query's view lists such edges in hidden_edges. Not on a cut sheet. Its reference: model_reference {\"command\": \"edit_drawing_line\"}.",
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
    "color": {
      "description": "The visible lines' color; auto: the sheet's ink",
      "enum": [
        "auto",
        "red",
        "yellow",
        "green",
        "cyan",
        "blue",
        "magenta",
        "gray"
      ],
      "type": "string"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "edge": {
      "description": "With body: the edge's topological name",
      "type": "string"
    },
    "edges": {
      "description": "Instead of at, body, occurrence and edge: several edges of the view, each by its body, occurrence and topological name, given the same choice (result: lines)",
      "items": {
        "properties": {
          "body": {
            "type": "string"
          },
          "edge": {
            "type": "string"
          },
          "occurrence": {
            "type": "string"
          }
        },
        "required": [
          "body",
          "edge"
        ],
        "type": "object"
      },
      "type": "array"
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
      "description": "The view's own lines again: the choice removed (of a body or an occurrence: the lines of its edges left out drawn again too)",
      "type": "boolean"
    },
    "shown": {
      "default": true,
      "description": "Whether the lines are drawn: false leaves them out of the view (its hidden lines too), on the sheet, in print and in the exported files",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Line styles in drawing views

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_line` | `drawing`, `view`; what: `body`, `occurrence`, `edge` (as a pick names them: an edge of a body by its topological name, a body alone, or an `occurrence` alone: every body it and its occurrences place), or `at` (a sheet point on the view: the edge a click there picks, `drawing_pick`'s `"want": "edge"`) with `of` (`edge` (default), `body`, `component`: the occurrence that places the picked body); `width` (`thin`, `thick`, `extra_thick`) and `pattern` (`continuous`, `dashed`, `chain`, `phantom`), `shown` (false: its lines left out of the view) and `color` (`auto`, `red`, `yellow`, `green`, `cyan`, `blue`, `magenta`, `gray`), one or more (a new choice starts as its lines are drawn: as its body's or occurrence's choice, else wide, continuous, the sheet's ink and shown; an existing one keeps what is not given); or `reset: true` (of a body or an occurrence it also draws again the lines of its edges left out); instead of `at` or the names, `edges`: several edges, each `{"body", "occurrence", "edge"}`, given the same choice | `drawing`, `view`, `line` (the choice as kept, null after a reset), with `edges` `lines` (each one's); one undo step `Edit line in view 1 of Drawing1` or `Reset line in view 1 of Drawing1` (`Edit lines …`, `Reset lines …` with `edges`; `Hide edge …`, `Show edge …` when edges are given `shown` alone: [Hide one edge of a view](#hide-one-edge-of-a-view)); a reset of what has no choice changes nothing |

## Line styles in drawing views

```json
{"cmd": "edit_drawing_line", "drawing": "D1", "view": 1, "body": "F2.b0",
 "edge": "E{F2:end(r{…})|F2:side(c1[c4,c2])}", "width": "thick", "pattern": "phantom"}
```

**The long dash double dotted pattern.** Every pattern choice takes
`phantom` (ISO 128 type 05, the phantom line: 12, 1.5, 0.5, 1.5, 0.5,
1.5 mm), the lines and arcs drawn by hand too (`add_drawing_annotation`,
`edit_drawing_annotation`;
[Lines, arcs, texts and centre patterns](#lines-arcs-texts-and-centre-patterns)),
written as `width` and `pattern` in files. Pens of the `drawing` query:
`phantom`, `phantom_thick`, `phantom_extra_thick`.

## Hidden lines and center marks

A view can leave out single lines, the lines of a body or of a
component's bodies, and single automatic centre marks and centrelines
(in a knurled or busy area, a few centrelines among many),
and draw lines in a color of their own; several edges take one choice at
once. These are the view's [line styles](#line-styles-in-drawing-views),
kept by the model's names, so they follow the model; no layers. Lines
are left out, colored and edited several at once with `edit_drawing_line`'s
`shown`, `color` and `edges`
([Line styles in drawing views](#line-styles-in-drawing-views)).

```json
{"cmd": "edit_drawing_line", "drawing": "D1", "view": 1, "shown": false,
 "edges": [{"body": "F2.b0", "edge": "E{…}"}, {"body": "F2.b0", "edge": "E{…}"}]}
{"cmd": "hide_drawing_center_mark", "drawing": "D1", "view": 1, "at": [110, 140]}
{"query": "drawing_center_mark", "drawing": "D1", "view": 1, "at": [110, 140], "within": 1.5}
```

## Hide one edge of a view

An edge given `shown` alone in `edit_drawing_line` is left out of one view,
or drawn there again, and nothing else of its lines is chosen (the
application's Hide Edge and Show Edge…):

```json
{"cmd": "edit_drawing_line", "drawing": "D1", "view": 1, "at": [194.6, 82], "shown": false}
{"cmd": "edit_drawing_line", "drawing": "D1", "view": 1, "shown": true,
 "edges": [{"body": "F2.b0", "edge": "E{…}"}]}
```

- **Undo steps.** `Hide edge in view 1 of Drawing1`, `Show edge in view 1 of
  Drawing1`; for two or more `edges` `Hide edges …` and `Show edges …`.

- **What is kept.** The view's `lines` get a choice with `shown: false` and
  `plain: true` (`LineStyle::plain`, written only when true): only whether
  the lines are drawn is chosen. Shown again its choice goes (`line` null),
  unless its body's or its component's lines are left out: then it stays,
  so that the edge is drawn. While a plain choice is shown (after
  `show_drawing_lines` too) the edge's lines keep the view's own pens, a
  tangent edge's narrow one. A `width`, a `pattern` or a `color` given makes
  it a choice of a look, as before; an edge that has one keeps it while it
  is hidden and shown.

- **Picks.** A click takes no edge where the view leaves its line out, with
  Hidden Edges and Tangent Edges on too; a held press's `choices` list it,
  `undrawn` `left_out`. A dimension already on the edge stays.

- **Following the model.** The edge is kept by its body, occurrence and
  topological name, as every line choice is: it stays hidden when the
  design changes and through Update from Model, in that view alone. Gone
  from the design it is no warning of the view, and it is hidden still when
  it comes back.

- **The list.** The `drawing` query's view gives `hidden_edges` when it
  leaves out edges one by one, each `body`, `occurrence`, `edge`, `kind`
  (`line`, `circle`, `arc`, `curve`), `size` (a line's length, `40`; a
  circle's diameter, `Ø9`; an arc's radius, `R10`, in the sheet's units;
  null for another curve), `name` (the body's) and `occurrence_name` (its
  component's, null without one). Edges the design or the view has no more
  are left out of it, not of `lines_hidden`. `drawing_pick` with `pick` and
  `"want": "edge"` gives the lines of a hidden one (`items`), to mark it.

- **Lines on one another.** Lines are found by where they lie: where two
  edges of a body lie on each other in the view, hiding one hides the line
  they share. In a view projected from a triangulation, straight edges end
  to end may be drawn as one line, which hiding one of them leaves.
