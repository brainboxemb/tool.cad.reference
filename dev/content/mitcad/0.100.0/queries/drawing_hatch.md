{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drawing_hatch",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drawing_hatch.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drawing_hatch.json)

Section hatching per body

## Native reference text

Section hatching per body

| Query | Fields | Result |
| --- | --- | --- |
| `drawing_hatch` | `drawing`, `view`, `at` (a sheet point on the view) | `body` and `occurrence` found at the point as `edit_drawing_hatch` finds them, `body_choice` and `component_choice` (the sheet's choices for the body and for its occurrence, or null), `library_not_sectioned`, `sectioned` (whether the sheet's sections cut it) |

## Section hatching per body

```json
{"cmd": "edit_drawing_hatch", "drawing": "D1", "view": 2, "body": "F6.b0", "sectioned": false}
{"cmd": "edit_drawing_hatch", "drawing": "D1", "view": 2, "at": [251.5, 118.0], "angle": 135, "spacing": 4}
{"cmd": "edit_drawing_hatch", "drawing": "D1", "view": 2, "body": "F4.b0", "angle": null}
{"query": "drawing_hatch", "drawing": "D1", "view": 2, "at": [251.5, 118.0]}
```

Refused in words: a spacing out of range (`the hatch spacing is 0.5 to 20
mm on the sheet`), another angle (`a hatch's angle is 45 or 135 degrees,
not 60`), `of: component` on a body in no component, what the view does
not show, a point on no body, a cut sheet.

### Local sections > Adding and editing local sections

The view's details show its local sections (cut by their circles as the
rest); the views projected from it, its section views and the views of an
export's own sections do not. A depth deeper than the bodies cuts through
them: nothing is left inside the boundary and no face is hatched. A body
of mesh faces alone is not cut. A shaded view's color ends along the
boundary, and where a face passes the plane of the cut, also in the middle
of a flat face; a body left whole or not cut keeps all of its color. Picks, the `drawing_hatch` query, print and every export (PDF, SVG,
DXF, DWG) use the same projection, so they agree with the view.
