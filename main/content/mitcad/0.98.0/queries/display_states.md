{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "display_states",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/display_states.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/display_states.json)

Display States

## Native reference text

Display States

| Query | Fields | Result |
|---|---|---|
| `display_states` | | in the order saved: `name`, `origin`, `isolated`, `show` (every kind and group by its key, as the `document` query's), `scoped` (by occurrence path, while any), `folders` (by component, the folders hidden, while any), `features`, `bodies`, `occurrences` (each light bulb by uid: true shown), `named_views` (the named views that bring it, while any), `shots` (the render shots that show by it, by name, while any), `drawing_views` (`{"drawing", "view"}` of the drawing views that show by it, while any) |

### Display States > Display States in renders, drawing views and exports

A Display State can be chosen where a picture or a drawing is made,
without applying it: the model works out the bodies the
state shows on copies of the display and the light bulbs
(`Document::display_state_instances`, `document/display_states.rs`), the
state put in as `apply_display_state` would put it: View › Show's kinds of
the design and of each occurrence, the folders' eyes, Isolate and the
light bulbs of the bodies and occurrences. The design's own display stays
as it is and no undo step is made. One function serves all of these:

- The `display_states` query lists with each state the shots
  (`shots`) and drawing views (`drawing_views`) that show by it.
