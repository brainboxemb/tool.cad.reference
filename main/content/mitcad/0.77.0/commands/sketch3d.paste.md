{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "sketch3d.paste",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/sketch3d.paste.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/sketch3d.paste.json)

Copy and paste of 3D sketch geometry

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/sketch3d.paste.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Copy and paste of 3D sketch geometry

| Command | Fields | Result |
|---|---|---|
| `sketch3d.paste` | `sketch`; `fragment` (a `sketch_fragment` answer's, of a 3D or a planar sketch); `at` [x, y, z] (where the base point goes: where it was for a 3D sketch's copy, the origin for a planar one); `plane` (`xy`, `yz` or `zx`: a planar copy's plane through `at`, `xy` by default) | one undo step `Paste in 3DSketch2`; `made` (new points, curves and texts in the fragment's order), `kept`, `left_out`, `dropped` (linked references left out), `values`, `warnings` (in words), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |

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

The `sketch_fragment` query ("Copy and paste of sketch geometry") copies a
3D sketch's points and curves too, and `sketch3d.paste` adds a copy to a
3D sketch: another 3D sketch's (its z, relations, dimensions and linked
references kept) or a planar sketch's (onto a frame plane at a place). Cut
is the copy and then `sketch3d.remove` of the same items.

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

- **`sketch3d.paste`** adds the copy with new ids (`made`: points, curves
  and texts in the fragment's order), as one undo step `Paste in
  3DSketch2`. A 3D sketch's copy is moved by `at - base` (without `at` it
  goes where it was: the same local coordinates and z); it takes no
  `plane`. A Fix is fixed where the point goes; the copy's On Sketch Plane
  points join the sketch's own relation. A planar sketch's copy (its
  `held` does not apply) goes onto the frame plane `plane` (`xy`, the
  default, `yz` or `zx`) through `at` (the origin by default), its base
  point at `at`: its points on that plane, its arcs and circles bound to it
  (their normal its axis), its ellipses, elliptical arcs and texts on it, a
  coincidence of two points a 3D coincidence, its other constraints and
  dimensions in-plane ones of that plane (`in_plane` with `normal`), a
  fixed point a Fix where it goes, all its points kept in the plane by one
  Plane-Bound relation; a centre line becomes a construction line.
  Constraints and dimensions on the planar sketch's origin and axes,
  inactive ones and common spacings are left out and counted.

Classes: `sketch3d.paste` is the model's. Code:
`core/sketch/src/spatial_clipboard.rs`,
`core/model-api/src/sketch_clipboard.rs` (the query),
`core/model-api/src/sketch3d.rs` (the command). Tests:
`core/model-tests/api/src/sketch3d_clipboard_tests.rs` (a route between 3D
sketches keeping z, relations, dimensions and the origin attachment as one
undo step; a copy moved to a place with what it left out; a cut's copy
pasted; a reference left out in words or kept; planar geometry onto the YZ
plane; a 3D copy refused by a 2D sketch),
`tools/ui-sketch3d-keys-clipboard-test.sh` and
`tools/ui-windows-sketch3d-keys-clipboard-test.ps1`.

## Copy and paste of sketch geometry

- **3D sketches** (mitcad#1661): the query copies a 3D sketch's geometry
  too (`kind` `3d`), which `sketch3d.paste` takes, as does a planar copy;
  `sketch.paste` refuses a 3D sketch's copy. See "Copy and paste of 3D
  sketch geometry".
