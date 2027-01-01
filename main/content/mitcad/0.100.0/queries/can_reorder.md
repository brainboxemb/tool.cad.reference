{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "can_reorder",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/can_reorder.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/can_reorder.json)

Queries

## Upstream example (not replay-verified)

```json
{
  "index": 1,
  "query": "can_reorder",
  "uid": "F4"
}
```

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `can_reorder` | `uid`, `index` | `ok`, and `error` (the reason `reorder_feature` would give) when not |

## Values

- A reference's value is known only after its sketch: only features after
  the sketch in the timeline may use it, directly or through other
  parameters' expressions, and the sketch's own driving dimensions and
  pattern spacings and angles (next items). A use by a feature before the
  sketch, by a parameter such a feature uses, or by another value of the
  sketch itself (an offset's distance, a text, its placement; a 3D
  sketch's patterns too) rejects the command with an error naming the
  reference, its dimension, the sketch and, for a value of the sketch, that
  value in words (`d3 is what the driven dimension k7 of Sketch1 measures:
  Sketch1's offset distance cannot use it (through parameter d8); only its
  dimensions, pattern spacings and angles, and the features after Sketch1
  can`); so does a `reorder_feature` that would make one
  (`can_reorder` tells). A parameter no feature uses may use it.

### Commands > Timeline and parameters

- `reorder_feature` refuses a position where a feature would come before
  something it refers to (the `can_reorder` query asks first).
