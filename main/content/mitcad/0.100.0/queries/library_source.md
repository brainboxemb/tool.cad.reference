{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "library_source",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/library_source.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/library_source.json)

Options of inserted components

## Upstream example (not replay-verified)

```json
{
  "query": "library_source",
  "source": "S1"
}
```

## Native reference text

Options of inserted components

| Query | Fields | Result |
|---|---|---|
| `library_source` | `source` (`S1`, a derived part's `source`) | `source`, `name`, `library` (its id), `version` (`v1.0.0 (3f9a2c1)`), `sha256` and `text`: the source's design file as the design keeps it, at the version its parts are pinned to (null while it is a reference into the project's store not read yet); an unknown source is refused. Class `model` |

## Options of inserted components

**A library source's design.** `library_source` gives the design a
derived part is made from; the application's Open Source Design writes
the `text` to a file of its cache and opens that read-only.
