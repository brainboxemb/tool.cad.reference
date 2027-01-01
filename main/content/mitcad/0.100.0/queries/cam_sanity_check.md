{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_sanity_check",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_sanity_check.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_sanity_check.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "design": "Bracket",
  "query": "cam_sanity_check",
  "setup": 1
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_sanity_check` | `setup`, `design`, `version`, `labels`, `resolution`, `max_nodes`, `leftover`, `tolerance`, `reviewed`, `posted` | `{setup, title, html, passed, flags, compare, reviewed}`: the setup's report before posting, and the saved file against the reviewed program ([Sanity Check](#cam-the-sanity-check)) |

## CAM: the Sanity Check

`cam_sanity_check` gives a setup's report before its program is posted, as
one HTML page with its pictures in it (docs/cam.md "Sanity Check"), and
after posting compares the saved file with the program an earlier check
reviewed. The design is unchanged, and no toolpath is generated.
