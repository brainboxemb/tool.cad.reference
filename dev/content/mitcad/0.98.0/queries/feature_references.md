{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "feature_references",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/feature_references.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/feature_references.json)

Moving features and occurrences between components \> Moving features into components

## Upstream example (not replay-verified)

```json
{
  "def": {
    "extent": {
      "distance": 10,
      "type": "distance"
    },
    "operation": "join",
    "profiles": [
      {
        "region": "r{c1}",
        "sketch": "F1"
      }
    ],
    "type": "extrude"
  },
  "query": "feature_references"
}
```

## Native reference text

Moving features and occurrences between components > Moving features into components

| Query | Fields | Result |
|---|---|---|
| `feature_references` | `def` (a definition as `add_feature` takes it) | `features` it refers to, `components` they are in |

### Moving features and occurrences between components > Moving features into components

- **`feature_references`** tells what a definition (a command panel's,
  before it is added) refers to: the features and the components they
  are in.
