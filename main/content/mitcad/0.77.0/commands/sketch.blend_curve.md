{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "sketch.blend_curve",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/sketch.blend_curve.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/sketch.blend_curve.json)

Blend Curve in a sketch

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/sketch.blend_curve.json)

## Native command JSON Schema

Blend Curve: a spline from the end of curve1 nearest at1 to the end of curve2 nearest at2 (both on one open curve allowed), its ends the curves' end points, with a tangent (degree 3) or smooth, curvature-continuous (degree 5) constraint at each end that keeps it attached. Lines, arcs, elliptical arcs and open splines; refused for closed curves, one end picked twice and ends that already meet. Result: made (the spline), constraints. Its reference: model\_reference \{"command": "sketch.blend\_curve"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at1 ` | ` array ` of (` number `) | Yes | Near the end of curve1 to join: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` at2 ` | ` array ` of (` number `) | Yes | Near the end of curve2 to join: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cmd ` | ` "sketch.blend_curve" ` | Yes |  |  |
| ` curve1 ` | ` string ` | Yes | The first curve (c\<n\>) |  |
| ` curve2 ` | ` string ` | Yes | The second curve (c\<n\>), or curve1 again |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` continuity ` | ` string ` | No | tangent (G1, the default) or curvature (G2) | enum: ` ["tangent", "curvature"] ` |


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
  "description": "Blend Curve: a spline from the end of curve1 nearest at1 to the end of curve2 nearest at2 (both on one open curve allowed), its ends the curves' end points, with a tangent (degree 3) or smooth, curvature-continuous (degree 5) constraint at each end that keeps it attached. Lines, arcs, elliptical arcs and open splines; refused for closed curves, one end picked twice and ends that already meet. Result: made (the spline), constraints. Its reference: model_reference {\"command\": \"sketch.blend_curve\"}.",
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
      "description": "Near the end of curve1 to join: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "at2": {
      "description": "Near the end of curve2 to join: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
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
      "description": "The first curve (c<n>)",
      "type": "string"
    },
    "curve2": {
      "description": "The second curve (c<n>), or curve1 again",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Blend Curve in a sketch

| command | fields | result |
|---|---|---|
| `sketch.blend_curve` | `sketch`; `curve1`, `at1` [x, y]; `curve2`, `at2` [x, y] (the end of each curve nearest its pick is joined; `curve2` may be `curve1`, its two ends then joined across the gap); `continuity` (`tangent`, the default, or `curvature`) | the editing commands' fields, `made` (the spline) and `constraints` (a `tangent` or `smooth` at each end, after a `coincident` for an end held at a projected point) |

## Blend Curve in a sketch

`sketch.blend_curve` (`sketch/blend.rs`) joins the ends of two curves with
a smooth spline that stays attached to them. One undo step,
`Blend Curve in <sketch>`; the work step's kind is `blend_curve`.

```json
{"cmd": "sketch.blend_curve", "sketch": "F1", "curve1": "c3", "at1": [9, 0],
 "curve2": "c4", "at2": [20, 11], "continuity": "curvature"}
```
