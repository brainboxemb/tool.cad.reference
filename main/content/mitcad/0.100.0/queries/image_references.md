{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "image_references",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/image_references.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/image_references.json)

Image references

## Native reference text

Image references

| Query | Fields | Result |
|---|---|---|
| `image_references` | | per image, in the order they were inserted: `name`, `visible`, `plane`, `occurrence` (when it has one), `center`, `angle`, `flip`, `scale`, `opacity`, `through`, `file_name`, `format`, `pixels` (`[width, height]`), `size` (mm), `sha256` (of the file's bytes: the same image, the same digest), and `corners` (top left, top right, bottom right, bottom left, design coordinates) at the marker or `error` |
