{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "midsurface_patches",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/midsurface_patches.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/midsurface_patches.json)

Feature definitions \> midsurface \> Midsurface patches query

## Native reference text

Feature definitions > midsurface > Midsurface patches query

| Query | Fields | Result |
|---|---|---|
| `midsurface_patches` | `uid` (a Midsurface) | `uid`, `name` and `patches`, in a geometric order, each with `face` (its faces' name), `first` and `second` (the wall's faces on either side), `thickness`, `min_thickness`, `max_thickness` (mm) and `area` (mm²; the patch's own, its extensions included) |

#### Feature definitions > midsurface > Midsurface patches query

```json
{"query": "midsurface_patches", "uid": "F3"}
```

From the stored result, no geometry computed
(`core/model-api/src/midsurface.rs`). Empty when the feature's last build
failed; a feature that is no Midsurface is refused.
