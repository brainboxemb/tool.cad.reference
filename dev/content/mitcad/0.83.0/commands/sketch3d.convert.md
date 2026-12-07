{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sketch3d.convert",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/sketch3d.convert.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/sketch3d.convert.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\` \> Turning a planar sketch into a 3D sketch

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/sketch3d.convert.json)

## Native command JSON Schema

Turns a planar sketch into a 3D sketch in place. Its reference: model\_reference \{"command": "sketch3d.convert"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.convert" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The planar sketch | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.convert",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turns a planar sketch into a 3D sketch in place. Its reference: model_reference {\"command\": \"sketch3d.convert\"}.",
  "examples": [
    {
      "cmd": "sketch3d.convert",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.convert"
    },
    "sketch": {
      "description": "The planar sketch",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "sketch3d.convert",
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

3D sketches: `spatial_sketch` and `sketch3d` > Turning a planar sketch into a 3D sketch

| Command | Fields | Result |
|---|---|---|
| `sketch3d.convert` | `sketch` (a planar sketch) | the same feature as a 3D sketch with its ids kept: `kept`, `in_plane`, `coincident`, `fixes`, `on_sketch_plane`, `attachments`, `references`, `dropped`, `rewritten` and `status` (below); refused as a whole, naming the features in the way |

## Symmetry about a center: imports, drags and 3D sketches

- `sketch3d.convert` keeps a Symmetry about a point as an in-plane
  relation of the sketch plane (listed in `kept` and `in_plane`): the
  pairs stay a half turn apart about the center when the 3D sketch's
  points are dragged, and `sketch3d.convert_to_2d` gives the same
  `symmetric` constraints back. A Symmetry about a line's or an arc's
  midpoint (`c4:mid`) is refused as every relation on a midpoint is:
  "hold a point there with Midpoint before the conversion".

## A 3D Equation Curve through a Move or a projection, and a Pipe wider than its near pass

- **Where the curve comes from.** A piece of a Sweep's or a Pipe's
  `path`, a Loft's rail or `centerline` is checked as a 3D Equation Curve
  when it is made from one (`path::equation_sources`): the curve itself
  (`{"feature": "F5"}`); a Move's moved curve (`{"feature": "F7"}`, a
  Move whose `curves` list it, copy or not, a Move of a Move too: each
  moved piece from the piece of the curve it moves, in the order of
  `curves`); or a curve of a planar sketch made by a linked projection of
  either of them (`sketch.project` with `{"feature": …}`, the path
  `{"sketch": …, "curves": [...]}`), also one a 3D sketch keeps in its
  planar records after `sketch3d.convert` (the path `{"spatial_sketch":
  …}`). A 3D sketch's own reference curve of the curve (`sketch3d.include`)
  is no path piece and is refused as such (`spatial_path::not_a_piece`).
  Each piece is checked as the feature reads it (moved, projected) with
  the source curve's tolerance; any other piece is not checked.

## 3D sketches: `spatial_sketch` and `sketch3d`

3D sketch geometry is copied with `sketch_fragment` and pasted into a 3D
sketch with `sketch3d.paste`, which also takes a planar sketch's copy
([below](#copy-and-paste-of-3d-sketch-geometry-mitcad1661));
`sketch.paste` refuses a 3D sketch's copy. Pipe and
Sweep take 3D sketch curves as paths
([below](#pipe-and-sweep-along-3d-sketch-curves-mitcad1523)); a planar
sketch turns into a 3D one in place with `sketch3d.convert`
([below](#turning-a-planar-sketch-into-a-3d-sketch-mitcad1544)).

### 3D sketches: `spatial_sketch` and `sketch3d` > Turning a planar sketch into a 3D sketch

```json
{"cmd": "sketch3d.convert", "sketch": "F1"}
```

→ `{"uid": "F1", "name": "Sketch1", "type": "spatial_sketch", "kept":
{"points": ["p5", "p6", "p7", "p8"], "curves": ["c1", "c2", "c3", "c4"],
"texts": [], "constraints": ["k1", "k2", "k3", "k4"], "dimensions": ["k5",
"k6"]}, "in_plane": ["k1", "k2", "k3", "k4", "k5", "k6"], "coincident": [],
"fixes": ["k7"], "on_sketch_plane": {"relation": "k8", "points": ["p5",
"p6", "p7", "p8"]}, "attachments": [], "references": [], "dropped": [],
"rewritten": [], "status": {"dof": 0, "fully_constrained": true, ...}}`

The app's Sketch Palette has a `3D Sketch` box for the open sketch, and the
Browser's and timeline's menus of a planar sketch `Convert to 3D Sketch`
(`app/COMMANDS.md`); an agent's `sketch3d.convert` of the sketch it has
open switches the editor the same way.

### 3D sketches: `spatial_sketch` and `sketch3d` > Curves of 3D sketches that grow walls and surfaces

**Refused.** Before the evaluation, as a path's selection is: an id the
sketch does not have, one listed twice, a reference curve (draw a curve on
it). At the evaluation, a curve out of the sketch plane fails the feature,
naming the sketch and the curves (`3DSketch1's c7 does not lie in its
sketch plane: walls and surfaces grow from a 3D sketch's curves in its
sketch plane`); no other plane is taken in its stead. A planar sketch
whose curves a rib, a web, thin walls or a surface sweep use turns into a
3D sketch and back with them (`sketch3d.convert`, `sketch3d.convert_to_2d`).
