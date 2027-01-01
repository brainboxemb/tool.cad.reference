{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_edit_polyline",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_edit_polyline.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_edit_polyline.json)

2D drafting \> Edit Polyline \> \`drafting\_edit\_polyline\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_edit_polyline.json)

## Native command JSON Schema

Edits 2D drafting polylines as the command line's Edit Polyline does (mitcad#5221), one undo step: close, open, join (objects joined end to end, gaps up to fuzz closed by join\_type), width (every segment's), fit (two tangent arcs to each frame segment), spline (a quadratic or cubic B-spline of the frame, segments points to a frame segment; the drawing keeps both as $SPLINETYPE and $SPLINESEGS), decurve (the frame back), reverse, ltype\_gen; and of one polyline its vertices (from 0; a fitted polyline's frame vertices): insert\_vertex (after vertex), move\_vertex, remove\_vertex, straighten (vertex to to\_vertex), break (the segments between vertex and to\_vertex taken away), tangent (angle, radians), vertex\_width (the segment after vertex), add\_vertex (after vertex or in segment, at), convert\_segment (an arc through at, a line without at). Lines and arcs given become polylines first unless convert is false. Refused in words, nothing changed. Result: drawing, polylines, converted, erased, added. Its reference: model\_reference \{"command": "drafting\_edit\_polyline"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_edit_polyline" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handles ` | ` array ` of (` string `) | Yes | The polylines (lines and arcs become polylines), by handle | minItems: ` 1 ` |
| ` operation ` | ` string ` | Yes | What is done | enum: ` ["close", "open", "join", "width", "fit", "spline", "decurve", "reverse", "ltype_gen", "insert_vertex", "move_vertex", "remove_vertex", "straighten", "break", "tangent", "vertex_width", "add_vertex", "convert_segment"] ` |
| ` angle ` | ` number ` | No | tangent: the direction, radians counter-clockwise |  |
| ` at ` | ` array ` of (` number `) | No | A point: the new vertex's, the moved vertex's place, the point an arc runs through | minItems: ` 2 `; maxItems: ` 2 ` |
| ` convert ` | ` boolean ` | No | Whether a line or an arc given becomes a polyline (default true) |  |
| ` end_width ` | ` number ` | No | vertex\_width: its end width (default start\_width) | minimum: ` 0 ` |
| ` fuzz ` | ` number ` | No | join: the widest gap closed (default 0) | minimum: ` 0 ` |
| ` join_type ` | ` string ` | No | join: a gap's end segments extended to meet, a segment added, or extended where they meet and added otherwise (default extend) | enum: ` ["extend", "add", "both"] ` |
| ` objects ` | ` array ` of (` string `) | No | join: lines, arcs and open polylines joined onto the polylines |  |
| ` on ` | ` boolean ` | No | ltype\_gen: the line type's pattern over the vertices as one |  |
| ` segment ` | ` integer ` | No | A segment, from 0: the one after its vertex | minimum: ` 0 ` |
| ` segments ` | ` integer ` | No | spline: points to a frame segment; the drawing's (8) when left out | minimum: ` 1 ` |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the polylines are in its paper space; left out, in the model space | minimum: ` 0 ` |
| ` spline_type ` | ` string ` | No | spline: the B-spline's degree; the drawing's when left out | enum: ` ["quadratic", "cubic"] ` |
| ` start_width ` | ` number ` | No | vertex\_width: the segment's start width | minimum: ` 0 ` |
| ` to_vertex ` | ` integer ` | No | straighten's and break's other vertex (default vertex) | minimum: ` 0 ` |
| ` vertex ` | ` integer ` | No | A vertex, from 0 (a fitted polyline's frame vertex) | minimum: ` 0 ` |
| ` width ` | ` number ` | No | width: every segment's | minimum: ` 0 ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` handles `

- ` Array item ` — ` string `

### Structure: ` objects `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_edit_polyline",
    "drawing": "D1",
    "handles": [
      "2A"
    ],
    "operation": "close"
  },
  {
    "at": [
      50,
      20
    ],
    "cmd": "drafting_edit_polyline",
    "drawing": "D1",
    "handles": [
      "2A"
    ],
    "operation": "insert_vertex",
    "vertex": 1
  },
  {
    "cmd": "drafting_edit_polyline",
    "drawing": "D1",
    "fuzz": 2,
    "handles": [
      "2A",
      "2B"
    ],
    "join_type": "both",
    "operation": "join"
  },
  {
    "cmd": "drafting_edit_polyline",
    "drawing": "D1",
    "handles": [
      "2A"
    ],
    "operation": "spline",
    "spline_type": "quadratic"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edits 2D drafting polylines as the command line's Edit Polyline does (mitcad#5221), one undo step: close, open, join (objects joined end to end, gaps up to fuzz closed by join_type), width (every segment's), fit (two tangent arcs to each frame segment), spline (a quadratic or cubic B-spline of the frame, segments points to a frame segment; the drawing keeps both as $SPLINETYPE and $SPLINESEGS), decurve (the frame back), reverse, ltype_gen; and of one polyline its vertices (from 0; a fitted polyline's frame vertices): insert_vertex (after vertex), move_vertex, remove_vertex, straighten (vertex to to_vertex), break (the segments between vertex and to_vertex taken away), tangent (angle, radians), vertex_width (the segment after vertex), add_vertex (after vertex or in segment, at), convert_segment (an arc through at, a line without at). Lines and arcs given become polylines first unless convert is false. Refused in words, nothing changed. Result: drawing, polylines, converted, erased, added. Its reference: model_reference {\"command\": \"drafting_edit_polyline\"}.",
  "examples": [
    {
      "cmd": "drafting_edit_polyline",
      "drawing": "D1",
      "handles": [
        "2A"
      ],
      "operation": "close"
    },
    {
      "at": [
        50,
        20
      ],
      "cmd": "drafting_edit_polyline",
      "drawing": "D1",
      "handles": [
        "2A"
      ],
      "operation": "insert_vertex",
      "vertex": 1
    },
    {
      "cmd": "drafting_edit_polyline",
      "drawing": "D1",
      "fuzz": 2,
      "handles": [
        "2A",
        "2B"
      ],
      "join_type": "both",
      "operation": "join"
    },
    {
      "cmd": "drafting_edit_polyline",
      "drawing": "D1",
      "handles": [
        "2A"
      ],
      "operation": "spline",
      "spline_type": "quadratic"
    }
  ],
  "properties": {
    "angle": {
      "description": "tangent: the direction, radians counter-clockwise",
      "type": "number"
    },
    "at": {
      "description": "A point: the new vertex's, the moved vertex's place, the point an arc runs through",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "drafting_edit_polyline"
    },
    "convert": {
      "description": "Whether a line or an arc given becomes a polyline (default true)",
      "type": "boolean"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "end_width": {
      "description": "vertex_width: its end width (default start_width)",
      "minimum": 0,
      "type": "number"
    },
    "fuzz": {
      "description": "join: the widest gap closed (default 0)",
      "minimum": 0,
      "type": "number"
    },
    "handles": {
      "description": "The polylines (lines and arcs become polylines), by handle",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "join_type": {
      "description": "join: a gap's end segments extended to meet, a segment added, or extended where they meet and added otherwise (default extend)",
      "enum": [
        "extend",
        "add",
        "both"
      ],
      "type": "string"
    },
    "objects": {
      "description": "join: lines, arcs and open polylines joined onto the polylines",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "on": {
      "description": "ltype_gen: the line type's pattern over the vertices as one",
      "type": "boolean"
    },
    "operation": {
      "description": "What is done",
      "enum": [
        "close",
        "open",
        "join",
        "width",
        "fit",
        "spline",
        "decurve",
        "reverse",
        "ltype_gen",
        "insert_vertex",
        "move_vertex",
        "remove_vertex",
        "straighten",
        "break",
        "tangent",
        "vertex_width",
        "add_vertex",
        "convert_segment"
      ],
      "type": "string"
    },
    "segment": {
      "description": "A segment, from 0: the one after its vertex",
      "minimum": 0,
      "type": "integer"
    },
    "segments": {
      "description": "spline: points to a frame segment; the drawing's (8) when left out",
      "minimum": 1,
      "type": "integer"
    },
    "sheet": {
      "description": "A sheet (from 0): the polylines are in its paper space; left out, in the model space",
      "minimum": 0,
      "type": "integer"
    },
    "spline_type": {
      "description": "spline: the B-spline's degree; the drawing's when left out",
      "enum": [
        "quadratic",
        "cubic"
      ],
      "type": "string"
    },
    "start_width": {
      "description": "vertex_width: the segment's start width",
      "minimum": 0,
      "type": "number"
    },
    "to_vertex": {
      "description": "straighten's and break's other vertex (default vertex)",
      "minimum": 0,
      "type": "integer"
    },
    "vertex": {
      "description": "A vertex, from 0 (a fitted polyline's frame vertex)",
      "minimum": 0,
      "type": "integer"
    },
    "width": {
      "description": "width: every segment's",
      "minimum": 0,
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "handles",
    "operation"
  ],
  "title": "drafting_edit_polyline",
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

#### `drafting_edit_polyline`

```json
{"cmd": "drafting_edit_polyline", "drawing": "D1", "handles": ["2A"],
 "operation": "insert_vertex", "vertex": 1, "at": [50, 20]}
```

Edits the polylines of `handles` in the model space (or `sheet`'s paper
space) as one undo step (`Edit Polyline (Insert) in the model space of
Drawing1`). A line or an arc among them becomes a polyline first (an
arc's bulge from its sweep) unless `convert` is false, which refuses
them. `operation`:

- `close` (a segment from the last vertex back to the first), `open`,
  `reverse` (the vertices the other way round, a fitted polyline's
  frame with them, each tangent turned half a turn), `fit`, `decurve`
  (a fitted polyline's frame back, every segment straight; tangents
  kept), `width` (`width`: every segment's, the vertices' own widths
  cleared), `ltype_gen` (`on`), `spline` (`spline_type` `quadratic` or
  `cubic` and `segments`, points to a frame segment: both kept as the
  drawing's `$SPLINETYPE` 5 or 6 and `$SPLINESEGS`; left out, the
  drawing's, cubic and 8 by default): on every polyline given.
- `join`: one polyline (open) grown by `objects` (lines, arcs and open
  polylines) whose ends meet its ends, each time the nearest, within
  `fuzz` (0: within a millionth of the drawing's size); several
  polylines given are joined among themselves and with `objects` into
  chains, each kept in the first of its chain. A gap is closed by
  `join_type`: `extend` (the two end segments run on, or are cut back,
  to where their lines meet; straight ends only, else a segment is
  added), `add` (a straight segment between the ends) or `both`. The
  result is closed when its ends meet; the others are erased; a fit is
  taken off. Refused when nothing joins.
- Of one polyline, by vertex number from 0 (a fitted polyline's frame
  vertices; the frame is fitted again): `insert_vertex` (`at` after
  `vertex`, its segment split into two straight ones), `move_vertex`
  (`vertex` to `at`), `remove_vertex` (the segment before it runs
  straight to the next; two vertices stay at least), `straighten`
  (`vertex` to `to_vertex` one straight segment, the vertices between
  taken away; one vertex: the segment after it straight; the fit taken
  off), `break` (the segments from `vertex` to `to_vertex` taken away,
  a closed polyline opened there; one vertex splits the polyline there;
  each piece a polyline of its own with the first's properties, the
  first keeping its handle), `tangent` (`angle`, radians, the direction
  a curve fit leaves `vertex` in), `vertex_width` (`start_width` and
  `end_width`, default the start, of the segment after `vertex`; a
  constant width goes to every segment first), `add_vertex` (`at` after
  `vertex`, which splits the segment after it, or after an open
  polyline's last vertex runs the polyline on to it; or in `segment`:
  an arc split into two arcs of its circle) and `convert_segment` (the
  `segment` an arc through `at`, or straight without `at`).

Refused in words, nothing changed: an object that is no polyline, line
or arc, a vertex or segment the polyline has not, a value the operation
needs left out (`The operation needs a vertex.`), a negative width, a
vertex edit of several polylines, an arc's point on the segment's line.
Answer: `drawing`, `polylines` (those edited, a break's pieces with
them), `converted`, `erased`, `added`.

**On the command line** (`drafting_command_line`): **Edit Polyline**
(`pedit`, `PE`) asks `Select a polyline` (option Multiple); a line or an
arc picked asks `The object is not a polyline. Turn it into one?` (Yes,
the default, or No). Then `Enter an option`, each edit at once, until
Enter: Close or Open, Join (one polyline: `Objects to join`; Multiple:
`Fuzz distance` <0> or Jointype, `Join type` Extend, Add or Both), Width
(`New width for all segments`), Edit vertex, Fit, Spline (the drawing's
`$SPLINETYPE` and `$SPLINESEGS`), Decurve, Ltype gen (`Line type
pattern over the vertices` ON or OFF), Reverse and Undo (the last edit
of this run back). Edit vertex marks the current vertex in the drawing
area (the prompt's `mark`, painted in the hover color) and asks `Enter a
vertex editing option` <Next>: Next, Previous, Break and Straighten (the
vertex they go to marked, Next, Previous, Go or eXit), Insert
(`Location of the new vertex`), Move (`New location of the marked
vertex`), Regen, Tangent (`Direction of the vertex tangent`), Width
(`Starting width for the next segment`, `Ending width for the next
segment`) and eXit. The whole command is one undo step.

**Grips**: a polyline's grips are its vertices (a fitted one's frame)
and the middle of each segment (not of a fitted one's). Dragging a
vertex grip moves the vertex; a straight segment's middle moves the
segment, an arc's middle makes the arc run through the point. With a
grip of a polyline hot, Grip Edit's prompt offers besides its modes Add
Vertex (`Point of the new vertex`) and Remove Vertex on a vertex grip,
Add Vertex and Convert to Arc (`Point the arc runs through`) or Convert
to Line on a middle grip.

Code: `core/drafting/src/pedit.rs`,
`core/drafting/src/command/pedit_cmd.rs`,
`core/drafting/src/command/grip.rs`, `core/drafting/src/grips.rs`,
`core/drafting/src/dxf/read.rs`, `core/drafting/src/dxf/write/entities.rs`,
`core/model-api/src/drafting_pedit.rs`. Tests:
`core/drafting/src/command/pedit_cmd_tests.rs`,
`core/drafting/src/pedit/tests.rs`,
`core/model-tests/api/src/drafting_pedit_5221_tests.rs`, the UI test
`tools/ui-scripts/drafting-pedit.mitcad-ui`.
