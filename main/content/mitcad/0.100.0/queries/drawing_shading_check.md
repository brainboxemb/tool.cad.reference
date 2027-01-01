{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drawing_shading_check",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drawing_shading_check.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drawing_shading_check.json)

Shaded drawing views \> The nearest face in front

## Native reference text

Shaded drawing views > The nearest face in front

| Query | Fields | Result |
|---|---|---|
| `drawing_shading_check` | `drawing`, `sheet` (0), `view` (every shaded view of the sheet when left out), `samples` (1 to 4000, 400: sample points along the longer side of each view's faces) | `views` (each `view`, `triangles`, `polygons`, `samples`, `hidden_shown`, `unpainted`, `worst`), `errors` (by view: why a view chosen could not be drawn) |

### Shaded drawing views > The nearest face in front

`drawing_shading_check` tells whether a sheet's shaded views show the
nearest face, for tests and for a report on a view that looks wrong. Each
shaded view is drawn as the sheet draws it and its triangles are sampled
on that grid: at each point inside a triangle, whether the polygon painted
last there is of the nearest triangle. Points on a triangle's edge are
left out.

```json
{"query": "drawing_shading_check", "drawing": "Drawing1", "view": 5, "samples": 400}
```
