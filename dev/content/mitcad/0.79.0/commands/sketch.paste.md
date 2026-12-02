{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.paste",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/sketch.paste.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/sketch.paste.json)

Copy and paste of sketch geometry

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/sketch.paste.json)

## Native command JSON Schema

Pastes copied sketch geometry (a sketch\_fragment answer's fragment). Its reference: model\_reference \{"command": "sketch.paste"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.paste" ` | Yes |  |  |
| ` fragment ` | ` object ` | Yes | The fragment |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` at ` | ` array ` of (` number `) | No | Where its base point goes; where it was when left out: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      20,
      0
    ],
    "cmd": "sketch.paste",
    "fragment": {
      "base": [
        0,
        0
      ],
      "entities": [],
      "version": 1
    },
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pastes copied sketch geometry (a sketch_fragment answer's fragment). Its reference: model_reference {\"command\": \"sketch.paste\"}.",
  "examples": [
    {
      "at": [
        20,
        0
      ],
      "cmd": "sketch.paste",
      "fragment": {
        "base": [
          0,
          0
        ],
        "entities": [],
        "version": 1
      },
      "sketch": "F1"
    }
  ],
  "properties": {
    "at": {
      "description": "Where its base point goes; where it was when left out: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "sketch.paste"
    },
    "fragment": {
      "description": "The fragment",
      "type": "object"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "fragment"
  ],
  "title": "sketch.paste",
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

## Copy and paste of sketch geometry

Copy, Cut and Paste of sketch geometry (mitcad#788): a query copies
selected points, curves and texts of a sketch as a fragment, and
`sketch.paste` adds a fragment to a sketch, of this design or of another
(the fragment is plain JSON). Cut is a copy and then `sketch.remove` of
the same items.

```json
{"query": "sketch_fragment", "sketch": "F1", "items": ["c2", "t5"]}
→ {"sketch": "F1", "sketch_name": "Sketch1", "base": [10, 10],
   "outline": [[[10, 10], [40, 10]], ...], "points": [],
   "entities": 3, "texts": 1, "kept": 3, "left_out": 1, "held": [false, true],
   "fragment": {"version": 1, "base": [10, 10], "entities": [...], "texts": [...],
                "constraints": [...], "dimensions": [...],
                "references": [{"id": "p1", "is": "origin"}], "left_out": 1}}
{"cmd": "sketch.paste", "sketch": "F2", "fragment": {...}, "at": [30, 10]}
→ {"made": ["p2", "p3", "c4"], "kept": 3, "left_out": 1,
   "entities": [...], "constraints": [...], "dimensions": [...], "status": {...}}
```

- **What is copied.** The selected points, curves and texts (`p3`, `c4`,
  `t5`; constraints and dimensions listed are ignored: they come with
  their geometry), the points the curves use, and for a text the points of
  its frame and the curve it runs along. Projected and intersected
  geometry becomes ordinary geometry: free, not reference geometry and
  following nothing. Patterns and offsets come as the geometry they made.
  Construction and centre lines, splines of both kinds, arcs, conics,
  points and texts (with their fonts and stored outlines) keep what they
  are.
- **Constraints and dimensions** are kept when every entity they
  reference is copied or is the sketch's origin or one of its axes
  (mitcad#500); an equal spacing's common spacing goes with its equal
  spacing. Those that reference copied geometry and something else are
  left out and counted (`left_out`); the others are not about the copy.
  Inactive ones stay inactive (mitcad#721).
- **The origin and the axes** are not copied: the fragment's `references`
  name the ids that stood for them (`origin`, `x`, `y`, and `x_end`,
  `y_end` for an axis's far end), and a paste uses the target sketch's
  own, made when it has none (as `sketch.axis` makes them). A curve that
  starts at the origin point starts at the target's.
- **Values.** A driving dimension keeps its value (`value`, mm or
  radians) and, when its parameter uses other parameters (or it uses a
  parameter of the design as it is), its `expression` and the
  `parameters` it uses. A paste takes the expression where every one of
  those parameters exists in the target design, else the value, and lists
  the dimension in the answer's `values` with a warning. A text that
  follows a text parameter (mitcad#664) keeps it the same way, else its
  text.
- **The base point** (`base`) is the first selected item's first point
  (a line's or an arc's start, a circle's centre, a spline's first point,
  a text's anchor). `sketch.paste` moves the fragment by `at - base`;
  without `at` it goes where it was. The coordinates are the sketch's own,
  so a paste into a sketch on another plane keeps the 2D coordinates.
- **Held directions.** Constraints and dimensions kept to the origin and
  the axes hold the fragment where it was in the directions they fix, and
  the solve puts it back there whatever `at` says. The query's `held`
  (`[x, y]`) gives those directions: a point at the origin (or an axis's
  end) holds both; a point or line on the x axis, a vertical distance
  from the origin or a level alignment with it (`horizontal_points`)
  hold y (the y axis, a horizontal distance or `vertical_points`: x); a
  distance from the origin holds both; parallels,
  perpendiculars, angles and sizes hold none, nor inactive ones. The
  application places a paste only in the free directions.
- **Warnings** of a paste: the constraints and dimensions it dropped
  itself (of a fragment that names entities it lacks; what the copy left
  out is said at the copy, and `left_out` counts both), and dimensions
  that took their values.
- **One undo step** `Paste into Sketch2`; the new entities and texts get
  new ids, in `made` in the fragment's order. Refused: a fragment of a
  newer version (`version`), one whose curves use points it lacks, an
  empty one, a place that is not finite.
- `outline` (the curves and the texts' glyph contours as polylines) and
  `points` (lone points) are for a preview, in the source sketch's
  coordinates; `sketch.paste` takes only the `fragment`.
- **3D sketches** (mitcad#1661): the query copies a 3D sketch's geometry
  too (`kind` `3d`), which `sketch3d.paste` takes, as does a planar copy;
  `sketch.paste` refuses a 3D sketch's copy. See "Copy and paste of 3D
  sketch geometry".

The application keeps the query's answer on the clipboard under the type
`application/x-mitcad-sketch-fragment+json` (`app/COMMANDS.md`, Sketch
mode, "Copy, Cut and Paste").

Classes: the model's. Code: `core/sketch/src/clipboard.rs`,
`core/model-api/src/sketch_clipboard.rs`. Tests:
`core/model-tests/sketch-edit/src/sketch_clipboard_tests.rs`,
`tools/ui-sketch-clipboard-test.sh` and
`tools/ui-windows-sketch-clipboard-test.ps1`.


## 3D sketches: `spatial_sketch` and `sketch3d`

3D sketch geometry is copied with `sketch_fragment` and pasted into a 3D
sketch with `sketch3d.paste`, which also takes a planar sketch's copy
([below](#copy-and-paste-of-3d-sketch-geometry-mitcad1661));
`sketch.paste` refuses a 3D sketch's copy. Pipe and
Sweep take 3D sketch curves as paths
([below](#pipe-and-sweep-along-3d-sketch-curves-mitcad1523)); a planar
sketch turns into a 3D one in place with `sketch3d.convert`
([below](#turning-a-planar-sketch-into-a-3d-sketch-mitcad1544)).

## Copy and paste of 3D sketch geometry

- **Refused**: a fragment of a newer version, one whose curves use points
  it lacks or that names an id twice, an empty one, a place that is not
  finite, `plane` with a 3D sketch's copy, and a paste that does not solve
  (nothing changes). `sketch.paste` refuses a 3D sketch's copy: `3D sketch
  geometry cannot be pasted into a 2D sketch: paste it into a 3D sketch`.

## Paste a sketch as a new sketch

The app: Copy on a sketch's row in the Browser or its item in the
Timeline, then Paste on a sketch's row or item (`app/COMMANDS.md`,
"Copy and Paste of a sketch"). Copy and Paste of geometry inside an
open sketch (`sketch.copy`, `sketch.paste`, the system clipboard) are
not changed.
