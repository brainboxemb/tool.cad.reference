{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.blend_curve",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.blend_curve.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.blend_curve.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.blend_curve.json)

## Native command JSON Schema

Blend Curve: a spline from the end of curve1 nearest at1 to the end of curve2 nearest at2 (both on one open curve allowed), its ends the curves' end points, with a tangent (degree 3) or smooth, curvature-continuous (degree 5) constraint at each end that keeps it attached. Lines, arcs, elliptical arcs and open splines; refused for closed curves, one end picked twice and ends that already meet. An end may be a model edge instead, named \{"body", "edge"\} or an open edge of a surface \{"body", "free\_edges": \{"opening", "at"\}\}: projected into the sketch first as sketch.project makes it, its at \[x, y, z\] where it was picked; projection and blend are one undo step. Result: made (the spline), constraints. Its reference: model\_reference \{"command": "sketch.blend\_curve"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at1 ` | ` array ` of (` number `) | Yes | Near the end of curve1 to join: \[x, y\] in sketch coordinates, or of a model edge \[x, y, z\] where it was picked, in its component's coordinates | minItems: ` 2 `; maxItems: ` 3 ` |
| ` at2 ` | ` array ` of (` number `) | Yes | Near the end of curve2 to join, as at1 | minItems: ` 2 `; maxItems: ` 3 ` |
| ` cmd ` | ` "sketch.blend_curve" ` | Yes |  |  |
| ` curve1 ` | ` string \| object ` | Yes | The first curve (c\<n\>), or a model edge \{"body", "edge"\} or \{"body", "free\_edges"\} |  |
| ` curve2 ` | ` string \| object ` | Yes | The second curve (c\<n\>), or curve1 again, or a model edge |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` continuity ` | ` string ` | No | tangent (G1, the default) or curvature (G2) | enum: ` ["tangent", "curvature"] ` |
| ` linked ` | ` boolean ` | No | A model edge's projection follows the edge; false: a fixed copy whose source is remembered | default: ` true ` |
| ` occurrence1 ` | ` string ` | No | Another component's edge for curve1: the occurrence path that shows it |  |
| ` occurrence2 ` | ` string ` | No | Another component's edge for curve2: the occurrence path that shows it |  |


### Structure: ` at1 `

- ` Array item ` — ` number `

### Structure: ` at2 `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "at1": [
      9,
      0
    ],
    "at2": [
      20,
      11
    ],
    "cmd": "sketch.blend_curve",
    "continuity": "curvature",
    "curve1": "c3",
    "curve2": "c4",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Blend Curve: a spline from the end of curve1 nearest at1 to the end of curve2 nearest at2 (both on one open curve allowed), its ends the curves' end points, with a tangent (degree 3) or smooth, curvature-continuous (degree 5) constraint at each end that keeps it attached. Lines, arcs, elliptical arcs and open splines; refused for closed curves, one end picked twice and ends that already meet. An end may be a model edge instead, named {\"body\", \"edge\"} or an open edge of a surface {\"body\", \"free_edges\": {\"opening\", \"at\"}}: projected into the sketch first as sketch.project makes it, its at [x, y, z] where it was picked; projection and blend are one undo step. Result: made (the spline), constraints. Its reference: model_reference {\"command\": \"sketch.blend_curve\"}.",
  "examples": [
    {
      "at1": [
        9,
        0
      ],
      "at2": [
        20,
        11
      ],
      "cmd": "sketch.blend_curve",
      "continuity": "curvature",
      "curve1": "c3",
      "curve2": "c4",
      "sketch": "F1"
    }
  ],
  "properties": {
    "at1": {
      "description": "Near the end of curve1 to join: [x, y] in sketch coordinates, or of a model edge [x, y, z] where it was picked, in its component's coordinates",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 2,
      "type": "array"
    },
    "at2": {
      "description": "Near the end of curve2 to join, as at1",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "sketch.blend_curve"
    },
    "continuity": {
      "description": "tangent (G1, the default) or curvature (G2)",
      "enum": [
        "tangent",
        "curvature"
      ],
      "type": "string"
    },
    "curve1": {
      "description": "The first curve (c<n>), or a model edge {\"body\", \"edge\"} or {\"body\", \"free_edges\"}",
      "type": [
        "string",
        "object"
      ]
    },
    "curve2": {
      "description": "The second curve (c<n>), or curve1 again, or a model edge",
      "type": [
        "string",
        "object"
      ]
    },
    "linked": {
      "default": true,
      "description": "A model edge's projection follows the edge; false: a fixed copy whose source is remembered",
      "type": "boolean"
    },
    "occurrence1": {
      "description": "Another component's edge for curve1: the occurrence path that shows it",
      "type": "string"
    },
    "occurrence2": {
      "description": "Another component's edge for curve2: the occurrence path that shows it",
      "type": "string"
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
    "curve1",
    "at1",
    "curve2",
    "at2"
  ],
  "title": "sketch.blend_curve",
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
| `sketch.blend_curve` | `curve1`, `at1`; `curve2`, `at2` (each a curve of the sketch, `"c3"`, with `at` [x, y] in sketch coordinates; or a model edge, named `{"body", "edge"}` or an open edge of a surface body `{"body", "free_edges": {"opening", "at"}}`, with `at` [x, y, z] where it was picked, in its component's coordinates; the end of each curve nearest its pick is joined; `curve2` may be `curve1`, its two ends then joined across the gap), `continuity` (`tangent`, the default, or `curvature`), `occurrence1` / `occurrence2` (another component's edge: the occurrence path that shows it), `linked` (default true: a model edge's projection follows the edge; false: a fixed copy whose source is remembered) | Blend Curve: a spline from one curve end to the other, its ends the curves' end points, held by a `tangent` (degree 3) or `smooth` (degree 5) constraint at each end; a model edge is projected into the sketch first, as `sketch.project` makes it; refused for closed curves, a curve a derived offset computes, one end picked twice and ends that already meet; the editing commands' fields, `made` (the spline) and `constraints`; undo step `Blend Curve in <sketch>`; see [Blend Curve in a sketch](#blend-curve-in-a-sketch) |

### Sketch commands > Blend Curve in a sketch

`sketch.blend_curve` (`sketch/blend.rs`) joins the ends of two curves with
a smooth spline that stays attached to them. One undo step,
`Blend Curve in <sketch>`; the work step's kind is `blend_curve`. Its
fields and result: its row above.

```json
{"cmd": "sketch.blend_curve", "sketch": "F1", "curve1": "c3", "at1": [9, 0],
 "curve2": "c4", "at2": [20, 11], "continuity": "curvature"}
```

  ```json
  {"cmd": "sketch.blend_curve", "sketch": "F3",
   "curve1": {"body": "F2.b0", "free_edges": {"opening": {"faces": ["F2:side(c1)"]}, "at": [[15, 0, 10]]}},
   "at1": [15, 0, 10],
   "curve2": "c1", "at2": [30, 10], "continuity": "tangent"}
  ```

  The edge is projected into the sketch first, as `sketch.project` makes
  it (`Document::project_blend_end`): linked unless `linked` is false
  (then a fixed copy whose source is remembered); another component's
  edge through `occurrence1` / `occurrence2`, the occurrence path that
  shows it. An edge projected before gives the curve the sketch has
  already. `at1` / `at2` of a model edge is where it was picked, `[x, y,
  z]` in its component's coordinates; it is moved into the sketch as the
  edge is, and the blend joins the projected curve's end nearer it. Of a
  sketch curve it is `[x, y]` in sketch coordinates. The projections and
  the blend are one undo step, `Blend Curve in <sketch>`; a refusal of
  either (an edge that projects to a point, closed curves, ends that
  meet) leaves the design as it was. The answer is the blend's (`made`:
  the spline). How an open edge is projected: [Projecting an open edge of
  a surface body](sketch-projections.md#projecting-an-open-edge-of-a-surface-body).

### Projections > Projecting an open edge of a surface body

An open edge of a surface body (an edge of one face only, a free edge) has
no topological name, so a projection keeps it as a Blend Curve end does: by
its opening and a point on it. `source` of `sketch.project` may be the free
edge in the form a Blend Curve end and a Composite Curve pick keep:

- `sketch_curve_ends` and the Blend Curve feature take this form; the
  `at` of `OpeningEdgesRef` reads one bare point too, as the application
  names a picked free edge. `sketch.blend_curve` takes such an edge (and a
  named one) as an end and projects it first ([Blend Curve in a
  sketch](sketch-geometry.md#blend-curve-in-a-sketch)).

## Geometry a later feature moves

While a sketch edit holds the placements (`set_marker` with
`hold_placements`, [Where a sketch edit shows the
components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)),
a feature after the sketch, a joint or a Move, may move another component
relative to the sketch's. A linked projection of its geometry would have it
where it is before that feature, away from where it is shown. So, for the
two components' geometry only when such a feature moves one against the
other (by more than the model's tolerance):

- `sketch.project` with `linked` is refused (`a later feature, such as a
  joint, moves the picked geometry relative to the sketch's component, …:
  project it without Projection Link`), as a linked end of
  `sketch.blend_curve` on a model edge is. With `unlink_if_moved` true it
  is made as without `linked`, and `notes` (`note_messages`) say so.
  `position` (a saved Position) places both components itself: no change.
