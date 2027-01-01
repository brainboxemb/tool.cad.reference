{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.paste",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.paste.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.paste.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.paste.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.paste` | `fragment` (a `sketch_fragment` answer's `fragment`), `at` [x, y] (where its base point goes; where it was when left out) | adds the copied geometry with new ids, `made` in the fragment's order; result also `kept`, `left_out`, `values` and `warnings` (dimensions that took their values, constraints dropped); one undo step `Paste into Sketch2`; refuses a 3D sketch's copy, a newer `version`, curves using points the fragment lacks, an empty fragment, a place that is not finite; see [Copy and paste of sketch geometry](#copy-and-paste-of-sketch-geometry) |

### Sketch commands > Copy and paste of sketch geometry

Copy, Cut and Paste of sketch geometry: the `sketch_fragment` query
copies selected points, curves and texts of a sketch as a fragment, and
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

- **The base point** (`base`) is the first selected item's first point
  (a line's or an arc's start, a circle's centre, a spline's first point,
  a text's anchor). `sketch.paste` moves the fragment by `at - base`;
  without `at` it goes where it was. The coordinates are the sketch's own,
  so a paste into a sketch on another plane keeps the 2D coordinates.

- `outline` (the curves and the texts' glyph contours as polylines) and
  `points` (lone points) are for a preview, in the source sketch's
  coordinates; `sketch.paste` takes only the `fragment`.

- **3D sketches:** the query copies a 3D sketch's geometry too (`kind`
  `3d`), which `sketch3d.paste` takes, as does a planar copy;
  `sketch.paste` refuses a 3D sketch's copy. See [Copy and paste of 3D
  sketch geometry](sketch-3d.md#copy-and-paste-of-3d-sketch-geometry).

### Sketch commands > Paste a sketch as a new sketch

The app: Copy on a sketch's row in the Browser or its item in the
Timeline (or Ctrl+C with it selected), then Paste on a sketch's row or
item, on the row of the source's component, over empty space in the view
or by Ctrl+V (`app/COMMANDS-2.md`, "Copy and Paste of a sketch"). Copy and Paste of geometry inside an open
sketch is `sketch_fragment` and `sketch.paste` ([Copy and paste of
sketch geometry](#copy-and-paste-of-sketch-geometry)).

## Sketch queries

| Query | Fields | Result |
|---|---|---|
| `sketch` | `uid` | the sketch's definition with its last solve: `uid`, `name`, `plane`, `frame`, `solved`, `error`, `warnings`, `entities` with solved geometry, `constraints`, `dimensions`, `texts`, `patterns`, `offsets`, `regions`, `dof`, `fully_constrained`, `redundant`, `conflicts`, `order`, `steps` and more; see [The sketch query](#the-sketch-query) |
| `sketch_surface` | `sketch`; any of `points` (sketch points `[[u, v], …]`), `rays` (`[{"origin": […], "direction": […]}, …]`), `near` (model points `[[x, y, z], …]`), `around` (a sketch point `[u, v]`, default the origin: rays and model points are taken on the turn of the face nearest to it, so that a pointer going on past the far side keeps going on in the sketch), `curves` (true), `segment` (mm, default 0.5), `only` (`["c3", …]`) | a sketch's points on its face and back, for the view and the pointer; always `surface` (as the `sketch` query's; on a plane `{"kind": "plane", "frame": …}`, a sketch on a plane answering the same way on its plane); `points`: each `{"at": [x, y, z], "normal": […]}` (the face's outward normal there); `rays`: each `{"hit": true, "point": [u, v], "at": […], "normal": […], "distance": d}` for the nearest place ahead where the ray meets the unbounded cylinder or cone (a cone's other nappe left out), else `{"hit": false}`; `near`: each the sketch point of the face's point nearest to it, null on the axis (snaps to body vertices and edges); `curves`: each of the sketch's curves (those of `only` when given) `{"id": "c3", "polyline": [[x, y, z], …], "length": L}` on the face, in pieces at most `segment` long, with its length on the face; see [Sketches on round faces](#sketches-on-round-faces) and, for general cones and cylinders, [Surface Loft to a point from curves or edges; sketches on general cones and cylinders](sweeps-surfaces.md#sketches-on-general-cones-and-cylinders) |
| `sketch_fragment` | `sketch`, `items` (points, curves and texts: `p3`, `c4`, `t5`; constraints and dimensions listed are ignored, they come with their geometry) | a copy of the items for `sketch.paste`: `sketch`, `sketch_name`, `base`, `outline` and `points` (for a preview), `entities`, `texts`, `kept`, `left_out`, `held` ([x, y]: the directions the copy's ties to the origin and axes hold), `fragment` (`version`, `base`, `entities`, `texts`, `constraints`, `dimensions`, `references`, `left_out`); of a 3D sketch: `kind` `3d`, `references` (a count) and its fragment for `sketch3d.paste`; see [Copy and paste of sketch geometry](#copy-and-paste-of-sketch-geometry) |
| `sketch_blocks` | | `blocks`: `id`, `name`, `instances` (in sketches and blocks), `holds` (the blocks it holds), `entities`, `outline` (its curves as polylines in its frame, for a preview), `bounds` [x0, y0, x1, y1]; `open`: `sketch`, `instance`, `block` while a block is being edited; see [Sketch blocks](#sketch-blocks) |
| `sketch_curve_ends` | `curve`: a planar or a 3D sketch's curve `{"sketch", "curve"}`, a model edge `{"body", "edge"}`, an open edge of a surface body `{"body", "free_edges"}` or a curve feature's whole curve `{"feature"}`; for a curve feature also `at` ([x, y, z] on its curve) or `run` | `start`, `end`: where the curve starts and ends at the timeline marker, `[x, y, z]` in the coordinates of its sketch's (or body's, or feature's) component, as a Blend Curve takes its ends (for the panels' End 1 and End 2 markers); refused as the blend is for a closed curve, another reference or a curve gone from its sketch; with `at` on a curve in several runs apart the ends of the run there and its `run`, or `no_ends`; with `run` where that run's ends are now ([One run of a curve in several, as an end](sketch-3d.md#one-run-of-a-curve-in-several-as-an-end)); see [blend_curve](#blend_curve) |

### 3D sketch commands > Copy and paste of 3D sketch geometry

- **Refused**: a fragment of a newer version, one whose curves use points
  it lacks or that names an id twice, an empty one, a place that is not
  finite, `plane` with a 3D sketch's copy, and a paste that does not solve
  (nothing changes). `sketch.paste` refuses a 3D sketch's copy: `3D sketch
  geometry cannot be pasted into a 2D sketch: paste it into a 3D sketch`.
