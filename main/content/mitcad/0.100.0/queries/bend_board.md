{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "bend_board",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/bend_board.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/bend_board.json)

Bend Board: \`bend\_board\`

## Native reference text

Bend Board: `bend_board`

| Query | Fields | Result |
|---|---|---|
| `bend_board` | `uid` (a Bend Board feature), or `preview: true` for the previewed `add_feature` or `edit_feature` | `uid`, `name`, `status`, `fixed` and `error` (not with `preview`), and from the last evaluation `bends`, `hinges` and `axis`, below. Refused: `preview` with no Bend Board being previewed (`no Bend Board feature is being previewed`) |
