{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sketch_curve_ends",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/sketch_curve_ends.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/sketch_curve_ends.json)

Blend Curve between sketch curve ends

## Native reference text

Blend Curve between sketch curve ends

| Query | Fields | Answer |
|---|---|---|
| `sketch_curve_ends` | `curve` (`{"sketch", "curve"}`, a planar or a 3D sketch's) | `start`, `end`: where the curve starts and ends at the timeline marker, `[x, y, z]` in its sketch's component's coordinates, as a Blend Curve takes its ends; refused as the blend is for a closed curve, another reference or a curve the sketch no longer has |

## Blend Curve between sketch curve ends

```json
{"query": "sketch_curve_ends", "curve": {"sketch": "F1", "curve": "c3"}}
```

The Solid tab's Blend Curve picks the end nearer the click with it and
marks it.

## Blend Curve from the ends of model edges

- `curve` `{"body", "edge"}`: one edge; `end` its start or end in the
  direction of its curve (the `sketch_curve_ends` query tells which is
  which); one end may be an edge and the other a sketch curve. The edge's
  feature must come before the blend.

- The `sketch_curve_ends` query takes an edge as `curve` (`{"body",
  "edge"}`) and answers where its curve starts and ends in its body's
  component's coordinates.
