{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.symbol.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.symbol.delete.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.symbol.delete.md)

[Current command](../commands/drawing.symbol.delete.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | ` "symbol: its id → {symbol}. One undo step; no model is evaluated." ` | ` "symbol: its id; placements?: delete, to delete its placements with it (a placed symbol is refused without it, naming them) → {symbol, placements: [the ids that went]}. One undo step; no model is evaluated." ` |

Native metadata comparison only; runtime compatibility is not verified.
