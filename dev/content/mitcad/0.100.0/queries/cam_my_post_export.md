{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_my_post_export",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_my_post_export.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_my_post_export.json)

CAM: posts, machines and tool libraries

## Upstream example (not replay-verified)

```json
{
  "dialect": "my:shop-grbl",
  "query": "cam_my_post_export"
}
```

## Native reference text

CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_my_post_export` | `dialect` (`my:<id>`) | `{text, file}`: the design's post as a library's file has it, and a name for the file. Refused for a built-in dialect ("Only a post of your own is exported: save the controller's post as My Post first.") |
