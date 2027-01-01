{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.convert_to_2d",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.convert_to_2d.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.convert_to_2d.json)

3D sketch commands \> Turning a 3D sketch back into 2D

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.convert_to_2d.json)

## Native command JSON Schema

Turns a 3D sketch whose geometry lies in its plane back into a planar sketch. Its reference: model\_reference \{"command": "sketch3d.convert\_to\_2d"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.convert_to_2d" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.convert_to_2d",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turns a 3D sketch whose geometry lies in its plane back into a planar sketch. Its reference: model_reference {\"command\": \"sketch3d.convert_to_2d\"}.",
  "examples": [
    {
      "cmd": "sketch3d.convert_to_2d",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.convert_to_2d"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "sketch3d.convert_to_2d",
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

3D sketch commands > Turning a 3D sketch back into 2D

| Command | Fields | Result |
|---|---|---|
| `sketch3d.convert_to_2d` | `sketch` (a 3D sketch) | the same feature as a planar sketch with its ids kept: `uid`, `name`, `type` (`sketch`), `kept` {`points`, `curves`, `texts`, `constraints`, `dimensions`}, `dropped`, `projected`, `notes`, `rewritten` [{`uid`, `name`}] and `dof`; refused naming what lies out of the plane or the features in the way |

### Kinds of sketch constraints > Symmetry about a center point

- `sketch3d.convert` keeps a Symmetry about a point as an in-plane
  relation of the sketch plane (listed in `kept` and `in_plane`): the
  pairs stay a half turn apart about the center when the 3D sketch's
  points are dragged, and `sketch3d.convert_to_2d` gives the same
  `symmetric` constraints back. A Symmetry about a line's or an arc's
  midpoint (`c4:mid`) is refused as every relation on a midpoint is:
  "hold a point there with Midpoint before the conversion".

#### Feature definitions > spatial_sketch > Curves of a 3D sketch that grow walls and surfaces

- A planar sketch whose curves a rib, a web, thin walls or a surface sweep
  use turns into a 3D sketch and back with them (`sketch3d.convert`,
  `sketch3d.convert_to_2d`).

### 3D sketch commands > Planar sketch to 3D sketch

`{"cmd": "sketch3d.convert", "sketch": "F3"}` turns the planar sketch F3
into a 3D sketch in place, as one undo step (`Convert Sketch1 to 3D
Sketch`). Undo takes it back to the planar sketch as it was, and
`sketch3d.convert_to_2d` turns a 3D sketch that all lies in its sketch
plane back into a planar one ([Turning a 3D sketch back into
2D](#turning-a-3d-sketch-back-into-2d)); a 3D sketch is refused here (`is a
3D sketch already`).

#### 3D sketch commands > Planar sketch to 3D sketch > Dimensions from a midpoint in a conversion

- **Back to 2D.** `sketch3d.convert_to_2d` keeps the points made, each
  with a planar Midpoint on its curve, and the dimensions measure from
  them.

### 3D sketch commands > Turning a 3D sketch back into 2D

```json
{"cmd": "sketch3d.convert_to_2d", "sketch": "F1"}
```

→ `{"uid": "F1", "name": "Sketch1", "type": "sketch", "kept": {"points":
["p5", "p6", "p7", "p8"], "curves": ["c1", "c2", "c3", "c4"], "texts": [],
"constraints": ["k1", "k2", "k3", "k4"], "dimensions": ["k5", "k6"]},
"dropped": ["k7", "k8"], "projected": [], "notes": [], "rewritten": [],
"dof": 0}`

### Queries > sketch3d

| Query | Fields | Result |
|---|---|---|
| `sketch3d` | `uid`; `path` (optional: {`curves`, `chain`, `reversed`}, a route, below) | `uid`, `name`, `type` (`spatial_sketch`), `support`, `frame` {`origin`, `x_axis`, `y_axis`, `normal`} (null when the support was not found), `points` [{`id`, `at` (local, solved), `position` (component), `determined`, `on_sketch_plane`}], `curves` (as in the definition, with `plane_bound`, `determined` and `geometry`: a line's `start`, `end`, `length`; an arc's or circle's `normal`, `radius` and an arc's `sweep` and `length`; an ellipse's `major`, `minor` and `normal`; a spline's `degree`, `knots`, `weights`, `control_points`, and an open fit-point spline's `end_tangents` [start, end] (C'(t), where its tangent handles are); a reference curve's, as found from its source before the solve, also when it failed: `kind` `line` (`start`, `end`), `conic` (`center`, `normal`, `x_axis`, `major`, `minor`, `start`, `end`, `closed`), `bspline` (`degree`, `poles`, `weights`, `knots`) or `helix` (`center`, `axis`, `x_axis`, `radius`, `pitch`, `start`, `end`), local coordinates), `constraints` (as in the definition, with `in_plane`, a tangency's solved `sense`, an attachment's `target` as found before the solve, `redundant`), `dimensions` (as in the definition with `value` the parameter's name, `driven`, `expression`, `measured`, `in_plane`, `redundant`), `references` (the [linked reference records](#linked-references-of-3d-sketches)), `chains` (below), `evaluated`, `status` {`dof`, `fully_constrained`, `determined` {`points`, `lines`, `curves`}, `redundant`, `measured` {`k3`: value}} (null when it did not solve), `warnings`; when there are any: `patterns` ([Mirrors and patterns](#mirrors-and-patterns-in-a-3d-sketch)), `texts` [{…, `id`, `plane` (`XY`, `YZ`, `ZX` or `rotated`), `outline` or `outline_error`}] (a text that follows parameters with the text and numbers they give now), `failure` (below), `planar` (the records a converted sketch keeps in the plane); when it has a planar view: `regions` (the profile regions' keys) and `plane_curves` (its curves in its sketch plane); when it solved: `flat` (whether `sketch3d.convert_to_2d` can turn it into 2D), `off_plane` and `off_plane_messages` (what lies out of the plane, when anything does); with `path`: `route` |
