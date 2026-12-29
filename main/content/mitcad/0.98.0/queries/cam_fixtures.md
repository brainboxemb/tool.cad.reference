{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_fixtures",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/cam_fixtures.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/cam_fixtures.json)

CAM: tool shapes, holders, machine tables and fixtures

## Upstream example (not replay-verified)

```json
{
  "query": "cam_fixtures",
  "setup": 1
}
```

## Native reference text

CAM: tool shapes, holders, machine tables and fixtures

| Query | Fields | Result |
|---|---|---|
| `cam_fixtures` | `setup` | A milling setup's fixtures as Simulate draws them (the setup's `fixtures`, a list of bodies as its `bodies`): `{setup, fixtures: [{body, name, mesh: {vertices, triangles}}]}`, `name` as the findings name it (its component's placement, "Vise:1", else the body's name), the mesh as flat lists in the design's coordinates (mm). The tools are checked against them by `cam_generate` (`findings` of `kind` "fixture") and `cam_playback` (`problems` of `kind` "fixture"), each with `message`, `operation`, `move` and `at`; no toolpath and no program depends on them |
