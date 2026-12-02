{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "comment_attachment",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/comment_attachment.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/comment_attachment.json)

Comments

## Native reference text

Comments

| Query | Fields | Result |
|---|---|---|
| `comment_attachment` | `comment`, `id` | an image's fields (below) with `comment` and `data`, the file's bytes in base64, as they were attached. Through MCP's `model_query` the bytes come as an image block with its `mimeType` instead of `data` |
