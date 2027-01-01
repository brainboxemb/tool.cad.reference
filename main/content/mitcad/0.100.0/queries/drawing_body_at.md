{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drawing_body_at",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drawing_body_at.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drawing_body_at.json)

Bodies and components hidden in a view

## Native reference text

Bodies and components hidden in a view

| Query | Fields | Result |
|---|---|---|
| `drawing_body_at` | `drawing`, `view`, `at` (sheet mm); `picked` (optional): bodies picked on the view, a list as `hide_placements`' | `drawing`, `view`, `body`, `occurrence`, `name`, `occurrence_name`, `bodies`, `components`, `other_views` (`bodies` and `components`: counts); `body: null` and nothing more where no body lies |

## Bodies and components hidden in a view

What lies under a point of a view, named as `hide_placements` takes it:

```json
{"query": "drawing_body_at", "drawing": "D1", "view": 1, "at": [150, 180]}
→ {"drawing": "D1", "view": 1, "body": "F4.b0", "occurrence": "O2",
   "name": "Body1", "occurrence_name": "Pin:1",
   "bodies": [{"body": "F4.b0", "occurrence": "O2"}],
   "components": [{"occurrence": "O2"}],
   "other_views": {"bodies": 2, "components": 2}}
```

The body is the one of the edge a click there picks
([What a click takes](#what-a-click-takes)), else of the cut face there, else
of the face nearest the eye. When it is one of the `picked` bodies, `bodies`
lists them all, each once. `components` are the
occurrences the `bodies` lie in; `other_views` counts the drawing's other
views that draw any of them. `body` is null where no body lies, on a cut
sheet and for a view that hides no bodies of its own.
