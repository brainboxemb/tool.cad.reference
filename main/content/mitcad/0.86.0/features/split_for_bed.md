{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "split_for_bed",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/split_for_bed.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/split_for_bed.json)

Split for the print bed at a plane

## Native reference text

## Split for the print bed at a plane

`split_for_bed` with `plane` (a plane reference) cuts the body once at that
plane, also when it fits the bed, and puts a connector of `connector` at
each of `points` (point references, projected onto the plane); `flip`
turns the connectors' direction, the plane's normal, round. A point
without material around its connector is left out with a warning that
marks it (a `point` place), never moved. Fields, defaults and messages:
[split-for-bed.md, By Plane](../../../docs/split-for-bed.md#by-plane-mitcad3779).

```json
{"type": "split_for_bed", "body": "F2.b0", "plane": "F4", "points": [{"sketch": "F5", "point": "p1"}], "connector": "pins"}
```
