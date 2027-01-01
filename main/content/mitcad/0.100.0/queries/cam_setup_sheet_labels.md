{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_setup_sheet_labels",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_setup_sheet_labels.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_setup_sheet_labels.json)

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
| `cam_setup_sheet_labels` | none | `{labels}`: the setup sheet's words in English, each a message the application translates as it does the model's, to send back as `cam_setup_sheet`'s `labels` ([setup sheet](#cam-the-setup-sheet)); the Sanity Check's words too |

## CAM: the Sanity Check

| Field | Meaning |
|---|---|
| `setup` | the setup |
| `design`, `version`, `labels` | as `cam_setup_sheet`'s; `cam_setup_sheet_labels` lists the report's words too |
| `resolution`, `max_nodes` | the stock's grid, as `cam_playback`'s |
| `leftover`, `tolerance` | Simulate's Leftover Stock and Tolerance (mm); left out, the operations' stock to leave when they all leave the same (else 0), and 0.05 |
| `reviewed` | the `reviewed` of an earlier answer: the program to compare with |
| `posted` | the file saved since: `{file, text or error, dialect, label, units, operations, copies}`, `operations` and `copies` only when some were posted; `files` (how many) for a program split by tool |
