{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.paste",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.paste.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.paste.json)

3D sketch commands \> Copy and paste of 3D sketch geometry

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.paste.json)

## Native command JSON Schema

Pastes copied sketch geometry (a sketch\_fragment answer's fragment, of a 3D or a planar sketch). Its reference: model\_reference \{"command": "sketch3d.paste"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.paste" ` | Yes |  |  |
| ` fragment ` | ` object ` | Yes | The fragment |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` at ` | ` array ` of (` number `) | No | Where the copy's base point goes: \[x, y, z\] in the sketch's frame (numbers only) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` plane ` | ` string ` | No | The frame plane a planar copy lies on, through at | enum: ` ["xy", "yz", "zx"] ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      0,
      0,
      10
    ],
    "cmd": "sketch3d.paste",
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
  "description": "Pastes copied sketch geometry (a sketch_fragment answer's fragment, of a 3D or a planar sketch). Its reference: model_reference {\"command\": \"sketch3d.paste\"}.",
  "examples": [
    {
      "at": [
        0,
        0,
        10
      ],
      "cmd": "sketch3d.paste",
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
      "description": "Where the copy's base point goes: [x, y, z] in the sketch's frame (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "sketch3d.paste"
    },
    "fragment": {
      "description": "The fragment",
      "type": "object"
    },
    "plane": {
      "description": "The frame plane a planar copy lies on, through at",
      "enum": [
        "xy",
        "yz",
        "zx"
      ],
      "type": "string"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "fragment"
  ],
  "title": "sketch3d.paste",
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

3D sketch commands > Copy and paste of 3D sketch geometry

| Command | Fields | Result |
|---|---|---|
| `sketch3d.paste` | `sketch`; `fragment` (a `sketch_fragment` answer's, of a 3D or a planar sketch); `at` [x, y, z] (where the base point goes: where it was for a 3D sketch's copy, the origin for a planar one); `plane` (`xy`, `yz` or `zx`: a planar copy's plane through `at`, `xy` by default) | one undo step `Paste in 3DSketch2`; `made` (new points, curves and texts in the fragment's order), `kept`, `left_out`, `dropped` (linked references left out), `values`, `warnings` (in words), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |

### Sketch commands > Copy and paste of sketch geometry

- **3D sketches:** the query copies a 3D sketch's geometry too (`kind`
  `3d`), which `sketch3d.paste` takes, as does a planar copy;
  `sketch.paste` refuses a 3D sketch's copy. See [Copy and paste of 3D
  sketch geometry](sketch-3d.md#copy-and-paste-of-3d-sketch-geometry).

## Sketch queries

| Query | Fields | Result |
|---|---|---|
| `sketch` | `uid` | the sketch's definition with its last solve: `uid`, `name`, `plane`, `frame`, `solved`, `error`, `warnings`, `entities` with solved geometry, `constraints`, `dimensions`, `texts`, `patterns`, `offsets`, `regions`, `dof`, `fully_constrained`, `redundant`, `conflicts`, `order`, `steps` and more; see [The sketch query](#the-sketch-query) |
| `sketch_surface` | `sketch`; any of `points` (sketch points `[[u, v], …]`), `rays` (`[{"origin": […], "direction": […]}, …]`), `near` (model points `[[x, y, z], …]`), `around` (a sketch point `[u, v]`, default the origin: rays and model points are taken on the turn of the face nearest to it, so that a pointer going on past the far side keeps going on in the sketch), `curves` (true), `segment` (mm, default 0.5), `only` (`["c3", …]`) | a sketch's points on its face and back, for the view and the pointer; always `surface` (as the `sketch` query's; on a plane `{"kind": "plane", "frame": …}`, a sketch on a plane answering the same way on its plane); `points`: each `{"at": [x, y, z], "normal": […]}` (the face's outward normal there); `rays`: each `{"hit": true, "point": [u, v], "at": […], "normal": […], "distance": d}` for the nearest place ahead where the ray meets the unbounded cylinder or cone (a cone's other nappe left out), else `{"hit": false}`; `near`: each the sketch point of the face's point nearest to it, null on the axis (snaps to body vertices and edges); `curves`: each of the sketch's curves (those of `only` when given) `{"id": "c3", "polyline": [[x, y, z], …], "length": L}` on the face, in pieces at most `segment` long, with its length on the face; see [Sketches on round faces](#sketches-on-round-faces) and, for general cones and cylinders, [Surface Loft to a point from curves or edges; sketches on general cones and cylinders](sweeps-surfaces.md#sketches-on-general-cones-and-cylinders) |
| `sketch_fragment` | `sketch`, `items` (points, curves and texts: `p3`, `c4`, `t5`; constraints and dimensions listed are ignored, they come with their geometry) | a copy of the items for `sketch.paste`: `sketch`, `sketch_name`, `base`, `outline` and `points` (for a preview), `entities`, `texts`, `kept`, `left_out`, `held` ([x, y]: the directions the copy's ties to the origin and axes hold), `fragment` (`version`, `base`, `entities`, `texts`, `constraints`, `dimensions`, `references`, `left_out`); of a 3D sketch: `kind` `3d`, `references` (a count) and its fragment for `sketch3d.paste`; see [Copy and paste of sketch geometry](#copy-and-paste-of-sketch-geometry) |
| `sketch_blocks` | | `blocks`: `id`, `name`, `instances` (in sketches and blocks), `holds` (the blocks it holds), `entities`, `outline` (its curves as polylines in its frame, for a preview), `bounds` [x0, y0, x1, y1]; `open`: `sketch`, `instance`, `block` while a block is being edited; see [Sketch blocks](#sketch-blocks) |
| `sketch_curve_ends` | `curve`: a planar or a 3D sketch's curve `{"sketch", "curve"}`, a model edge `{"body", "edge"}`, an open edge of a surface body `{"body", "free_edges"}` or a curve feature's whole curve `{"feature"}`; for a curve feature also `at` ([x, y, z] on its curve) or `run` | `start`, `end`: where the curve starts and ends at the timeline marker, `[x, y, z]` in the coordinates of its sketch's (or body's, or feature's) component, as a Blend Curve takes its ends (for the panels' End 1 and End 2 markers); refused as the blend is for a closed curve, another reference or a curve gone from its sketch; with `at` on a curve in several runs apart the ends of the run there and its `run`, or `no_ends`; with `run` where that run's ends are now ([One run of a curve in several, as an end](sketch-3d.md#one-run-of-a-curve-in-several-as-an-end)); see [blend_curve](#blend_curve) |

### 3D sketch commands > Copy and paste of 3D sketch geometry

The `sketch_fragment` query ([sketch-geometry.md](sketch-geometry.md),
"Copy and paste of sketch geometry") copies a 3D sketch's points and curves
too, and `sketch3d.paste` adds a copy to a 3D sketch: another 3D sketch's
(its z, relations, dimensions and linked references kept) or a planar
sketch's (onto a frame plane at a place). Cut is the copy and then
`sketch3d.remove` of the same items.

```json
{"query": "sketch_fragment", "sketch": "F1", "items": ["c3", "c5"]}
→ {"sketch": "F1", "sketch_name": "3DSketch1", "kind": "3d", "base": [0, 0, 0],
   "entities": 5, "texts": 0, "kept": 5, "left_out": 0, "references": 1,
   "fragment": {"version": 1, "sketch": "F1", "base": [0, 0, 0],
                "points": [...], "curves": [...], "constraints": [...],
                "dimensions": [...], "left_out": 0}}
{"cmd": "sketch3d.paste", "sketch": "F2", "fragment": {...}}
{"cmd": "sketch3d.paste", "sketch": "F2", "fragment": {...}, "at": [100, 10, 5]}
{"cmd": "sketch3d.paste", "sketch": "F2", "fragment": {<a planar sketch's>},
 "plane": "yz", "at": [0, 5, 7]}
→ {"made": ["p1", "p2", "p3", "c4", "c5"], "kept": 5, "left_out": 0, "dropped": 0,
   "entities": [...], "constraints": [...], "dimensions": [...], "status": {...},
   "warnings": [...]}
```

- **`sketch3d.paste`** adds the copy with new ids. A 3D sketch's copy is
  moved by `at - base` (without `at` it goes where it was: the same local
  coordinates and z); it takes no `plane`. A Fix is fixed where the point
  goes; the copy's On Sketch Plane points join the sketch's own relation.
  A planar sketch's copy (its `held` does not apply) goes onto the frame
  plane `plane` (`xy`, the default, `yz` or `zx`) through `at` (the origin
  by default), its base point at `at`: its points on that plane, its arcs
  and circles bound to it (their normal its axis), its ellipses,
  elliptical arcs and texts on it, a coincidence of two points a 3D
  coincidence, its other constraints and dimensions in-plane ones of that
  plane (`in_plane` with `normal`), a fixed point a Fix where it goes, all
  its points kept in the plane by one Plane-Bound relation; a centre line
  becomes a construction line. Constraints and dimensions on the planar
  sketch's origin and axes, inactive ones, common spacings and those on
  control polygon segments are left out and counted.

Classes: `sketch3d.paste` is the model's. Code:
`core/sketch/src/spatial_clipboard.rs`,
`core/model-api/src/sketch_clipboard.rs` (the query),
`core/model-api/src/sketch3d.rs` (the command). Tests:
`core/model-tests/api/src/sketch3d_clipboard_tests.rs` (a route between 3D
sketches keeping z, relations, dimensions and the origin attachment as one
undo step; a copy moved to a place with what it left out; a cut's copy
pasted; a reference left out in words or kept; planar geometry onto the YZ
plane; a 3D copy refused by a 2D sketch),
`tools/ui-sketch3d-keys-clipboard-test.sh`.
