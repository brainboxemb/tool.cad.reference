{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "render_settings",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/render_settings.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/render_settings.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `render_settings` | | the document's render settings, every section and field ([Render settings](app-and-agents.md#render-settings)) |

## Render settings

- The `render_settings` query gives every section with every field
  (`image` and `height` only when set), `lights` and `shots`
  ([Queries](core.md#queries)).

### Render settings > Render lights

Lights of the user's own, besides the environment's: the render settings'
`lights`, a list in the `render_settings` query (`[]` without any), saved
with the other sections (a file without it has no lights) and changed by
commands of their own. Lengths in mm, angles in radians, Z up. Every
light keeps every field; those of other kinds are ignored.

### Render settings > Render shots

The cameras of the Render workspace's Frame stage
(`core/model-base/src/render_settings.rs`): each shot a named camera that
an image is rendered through, as a named view keeps one. The render
settings' `shots`, a list in the `render_settings` query (`[]` without
any), changed by commands of their own. Lengths in mm, Z up.
