{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "motion_link_offset",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/motion_link_offset.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/motion_link_offset.json)

Motion links \> Motion link commands and queries

## Upstream example (not replay-verified)

```json
{
  "a": {
    "joint": "F7",
    "motion": "rz"
  },
  "b": {
    "joint": "F8",
    "motion": "tx"
  },
  "coupling": {
    "radius": {
      "geometry": {
        "body": "F4.b0",
        "face": "F4:side(c1)"
      },
      "occurrence": "O2"
    },
    "type": "rack_pinion"
  },
  "query": "motion_link_offset"
}
```

## Native reference text

Motion links > Motion link commands and queries

| Query | Fields | Result |
|---|---|---|
| `motion_link_offset` | `a`, `b`, `coupling`, `reverse`, `component` (as `add_motion_link`; the active component when left out) | `offset`: what `as_built` would give (Motion Link's panel) |
