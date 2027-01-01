{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "named_views",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/named_views.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/named_views.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `named_views` | | in the order added: `name`, `eye`, `target`, `up`, `perspective` (when true), `orthographic_faces` (when true), `height`, `display_state` (the [Display State](app-and-agents.md#display-states) the view brings, when set) |

## Display States

| Query | Fields | Result |
|---|---|---|
| `display_states` | | in the order saved: `name`, `origin`, `isolated`, `show` (every kind and group by its key, as the `document` query's), `scoped` (by occurrence path, while any), `folders` (by component, the folders hidden, while any), `features`, `bodies`, `occurrences` (each light bulb by uid: true shown), `named_views` (the named views that bring it, while any), `shots` (the render shots that show by it, by name, while any), `drawing_views` (`{"drawing", "view"}` of the drawing views that show by it, while any) |
