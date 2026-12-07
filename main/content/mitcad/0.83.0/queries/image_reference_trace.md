{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "image_reference_trace",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/image_reference_trace.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/image_reference_trace.json)

Trace Image

## Native reference text

Trace Image

| Command / query | Fields | Result |
|---|---|---|
| `image_reference_trace` query | the same | `curves`: per traced path `{closed, curves}`, each curve `{type: line, start, end}`, `{type: arc, center, start, end, ccw}`, `{type: circle, center, radius}` or `{type: spline, control, knots, closed}` in the sketch's coordinates; `paths`: the traced paths before fitting, `{points, closed}`; and the counts and settings as the command's. Changes nothing (a tool's live preview) |
