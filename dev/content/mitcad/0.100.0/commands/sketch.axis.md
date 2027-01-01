{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.axis",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.axis.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.axis.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.axis.json)

## Native command JSON Schema

The sketch's own axis or origin as an entity: the one there is, or a new one. Its reference: model\_reference \{"command": "sketch.axis"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` string ` | Yes | Which | enum: ` ["x", "y", "origin"] ` |
| ` cmd ` | ` "sketch.axis" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "axis": "x",
    "cmd": "sketch.axis",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The sketch's own axis or origin as an entity: the one there is, or a new one. Its reference: model_reference {\"command\": \"sketch.axis\"}.",
  "examples": [
    {
      "axis": "x",
      "cmd": "sketch.axis",
      "sketch": "F1"
    }
  ],
  "properties": {
    "axis": {
      "description": "Which",
      "enum": [
        "x",
        "y",
        "origin"
      ],
      "type": "string"
    },
    "cmd": {
      "const": "sketch.axis"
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
    "axis"
  ],
  "title": "sketch.axis",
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
| `sketch.axis` | `axis`: `"x"`, `"y"` or `"origin"` (anything else is refused: `unknown axis “z” (x, y or origin)`) | the entity that stands for the sketch's own axis or origin, made on demand: `entity` (its id) and `new`; one that is there is returned with `"new": false` and nothing changes (no undo step); a new one is one undo step `Axis in Sketch1` and the result also has the editing commands' fields (`entities`, `status`, …); see [Sketch axes and origin as entities](#sketch-axes-and-origin-as-entities) |

### Sketch-wide behaviour > Sketch axes and origin as entities

Constraints and dimensions refer to the sketch's own x and y axes and its
origin through entities that stand for them, made on demand the first
time something refers to them (`sketch.axis`):

```json
{"cmd": "sketch.axis", "sketch": "F1", "axis": "x"}
→ {"entity": "c4", "new": true, "entities": ["p5", "c4"], ...}
{"cmd": "sketch.axis", "sketch": "F1", "axis": "x"}
→ {"entity": "c4", "new": false, ...}
```

- `axis`: `"x"`, `"y"` or `"origin"` (anything else is refused:
  `unknown axis “z” (x, y or origin)`).

- **The origin** is the sketch's fixed point stored at [0, 0] (the one
  drawing makes when it snaps to the origin): the first such point that
  is not projected. Without one, `sketch.axis` makes it.

- **An axis** is a fixed construction line from the origin point (made
  first when there is none) to a fixed point 100 mm along the axis
  (`AXIS_LENGTH`). The line and that far end carry `"axis": "x"` (or
  `"y"`) in the sketch definition and the `sketch` query; the origin
  point does not. Only the line's direction counts: constraints and
  dimensions take it as the infinite axis (`coincident` puts a point on
  it, `point_line_distance` is a point's distance from it, `angle` a
  line's angle to it, `symmetric` mirrors about it), and as construction
  geometry it bounds no profile. The app draws the axis across the view
  instead of the line and does not show its far end (`app/COMMANDS.md`,
  Sketch Dimension and the constraint tools).

- **One of each.** An entity that is there is returned with `"new":
  false`, and nothing changes: no undo step. A new one is one undo step
  `Axis in Sketch1`, and the result has the editing commands' fields
  (`entities`, `status`, …) besides `entity` and `"new": true`. The app
  runs it inside the action that needs it and merges the steps
  (`merge_undo`), so undo takes the axis back with the constraint or
  dimension.

- A sketch without `axis` flags reads and saves as it is. Copies (move,
  mirror, patterns) do not copy the flag. The DXF export
  (`export_sketch`) leaves the axes' lines out, also with
  `construction`.

- **Mirror about an axis:** `sketch.mirror` takes `"axis": "x"` or `"y"`
  as well as a line; the axis is made (as `sketch.axis` makes it) in the
  mirror's own undo step `Mirror in Sketch1`, and the copies are
  symmetric about it. Its made line's `c` id works as any line.

- **Not redundant:** a fixed line whose both end points are fixed (an
  axis line, a projected line) is held in the solve by its points' fixes
  alone, so the sketch's `redundant` does not list it; the line stays
  `"fixed": true` in the definition and the `sketch` query. So is every
  fixed curve made only of fixed points: an arc with its centre and ends,
  a spline with its control or fit points (as a projection makes them).
  A circle or an ellipse keeps its own fix (its radius), and a set of
  fixes that only repeat each other (a projected arc's three points,
  which its own equation ties; a projected circle's centre) is not listed
  either.

### Sketch commands > Scaling a sketch

- Only a length, distance, radius or diameter (every kind but `angle`),
  and only when the sketch has no other dimension, offset or rectangular
  pattern, no projected, intersected or linked geometry, and no fixed
  entity other than its origin point and axes (`sketch.axis`). Otherwise,
  and for a driven dimension, nothing is scaled, as without the flag.

### Sketch commands > Copy and paste of sketch geometry

- **The origin and the axes** are not copied: the fragment's `references`
  name the ids that stood for them (`origin`, `x`, `y`, and `x_end`,
  `y_end` for an axis's far end), and a paste uses the target sketch's
  own, made when it has none (as `sketch.axis` makes them). A curve that
  starts at the origin point starts at the target's.

### Kinds of sketch constraints > Symmetry about a center point

A `symmetric` constraint whose `axis` is a point instead of a line keeps
its two points, or its two lines, circles or arcs, a half turn apart
about that point: the point is the middle of each pair, so the two stay
opposite each other and the same distance from it as the geometry
changes. The center is any point of the sketch: the origin (`sketch.axis`
with `"origin"` gives its point), a standalone point, a curve's end, or
the midpoint of a line or an arc (`c4:mid`). A free center moves with the
pair; a fixed one holds it. A line as `axis` mirrors about the line
(`"axis": "c4"`).
