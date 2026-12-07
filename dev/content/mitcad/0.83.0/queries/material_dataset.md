{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "material_dataset",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/material_dataset.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/material_dataset.json)

Material properties

## Native reference text

Material properties

| Query | Fields | Result |
|---|---|---|
| `material_dataset` | `search` (words each found material's name, material, grade or id holds, any case; all when left out) | `name`, `license` (the third-party dataset's), `caution` (that the values are typical), `sources` (`{name, license}` of each part: `material-properties dataset`, `Apache-2.0`; `MitCad wood and panel materials`, `MIT`; mitcad#1552), `count` (all its materials), `materials`: `{id, name, class, density, properties, filament, reference}` in the model's units |
