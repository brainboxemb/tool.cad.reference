{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "image_reference_trace",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/image_reference_trace.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/image_reference_trace.json)

Image references \> Trace Image

## Upstream example (not replay-verified)

```json
{
  "name": "Image1",
  "query": "image_reference_trace",
  "sketch": "F2"
}
```

## Native reference text

Image references > Trace Image

| Query | Fields | Result |
|---|---|---|
| `image_reference_trace` | the command's | `curves`: per traced path `{closed, curves}`, each curve `{type: line, start, end}`, `{type: arc, center, start, end, ccw}`, `{type: circle, center, radius}` or `{type: spline, control, knots, closed}` in the sketch's coordinates; `paths`: the traced paths before fitting, `{points, closed}`; and the counts and settings as the command's. Changes nothing (a tool's live preview) |

### Image references > Trace Image

The sketch's **Trace Image** command (`sketch.trace_image`, app/COMMANDS.md
"Trace Image") previews the command with its panel's settings and keeps
it on OK; the live piece of its magnetic path, from the last point to the
pointer, is `image_reference_trace` with two `points`, `least_size` 0 and
`constraints` false, read at each move of the pointer. The image decoded
last is kept by its format and its file's SHA-256, so that tracing the
same image again does not decode it again.
