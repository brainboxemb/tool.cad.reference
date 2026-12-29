{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_setup_sheet_labels",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/cam_setup_sheet_labels.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/cam_setup_sheet_labels.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "query": "cam_setup_sheet_labels"
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_setup_sheet_labels` | none | `{labels}`: the setup sheet's words in English, each a message the application translates as it does the model's, to send back as `cam_setup_sheet`'s `labels` ([setup sheet](#cam-the-setup-sheet)) |
