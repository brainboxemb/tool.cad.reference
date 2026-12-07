{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sketch3d.convert_to_2d",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/sketch3d.convert_to_2d.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/sketch3d.convert_to_2d.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\` \> Turning a 3D sketch back into 2D

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/sketch3d.convert_to_2d.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

3D sketches: `spatial_sketch` and `sketch3d` > Turning a 3D sketch back into 2D

| Command | Fields | Result |
|---|---|---|
| `sketch3d.convert_to_2d` | `sketch` (a 3D sketch) | the same feature as a planar sketch with its ids kept: `kept` {`points`, `curves`, `texts`, `constraints`, `dimensions`}, `dropped`, `projected`, `notes`, `rewritten` [{`uid`, `name`}] and `dof`; refused naming what lies out of the plane or the features in the way |

## Symmetry about a center: imports, drags and 3D sketches

- `sketch3d.convert` keeps a Symmetry about a point as an in-plane
  relation of the sketch plane (listed in `kept` and `in_plane`): the
  pairs stay a half turn apart about the center when the 3D sketch's
  points are dragged, and `sketch3d.convert_to_2d` gives the same
  `symmetric` constraints back. A Symmetry about a line's or an arc's
  midpoint (`c4:mid`) is refused as every relation on a midpoint is:
  "hold a point there with Midpoint before the conversion".

### 3D sketches: `spatial_sketch` and `sketch3d` > Turning a planar sketch into a 3D sketch

`{"cmd": "sketch3d.convert", "sketch": "F3"}` turns the planar sketch F3
into a 3D sketch in place, as one undo step (`Convert Sketch1 to 3D
Sketch`). Undo takes it back, and `sketch3d.convert_to_2d` turns a 3D
sketch that all lies in its sketch plane back into a planar one
([below](#turning-a-3d-sketch-back-into-2d-mitcad1550)); a 3D sketch is
refused here (`is a 3D sketch already`).

### 3D sketches: `spatial_sketch` and `sketch3d` > Turning a 3D sketch back into 2D

```json
{"cmd": "sketch3d.convert_to_2d", "sketch": "F1"}
```

→ `{"uid": "F1", "name": "Sketch1", "type": "sketch", "kept": {"points":
["p5", "p6", "p7", "p8"], "curves": ["c1", "c2", "c3", "c4"], "texts": [],
"constraints": ["k1", "k2", "k3", "k4"], "dimensions": ["k5", "k6"]},
"dropped": ["k7", "k8"], "projected": [], "notes": [], "rewritten": [],
"dof": 0}`

### 3D sketches: `spatial_sketch` and `sketch3d` > Curves of 3D sketches that grow walls and surfaces

**Refused.** Before the evaluation, as a path's selection is: an id the
sketch does not have, one listed twice, a reference curve (draw a curve on
it). At the evaluation, a curve out of the sketch plane fails the feature,
naming the sketch and the curves (`3DSketch1's c7 does not lie in its
sketch plane: walls and surfaces grow from a 3D sketch's curves in its
sketch plane`); no other plane is taken in its stead. A planar sketch
whose curves a rib, a web, thin walls or a surface sweep use turns into a
3D sketch and back with them (`sketch3d.convert`, `sketch3d.convert_to_2d`).
