{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "model.threads — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-model.threads.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/model.threads.md)

[Current command](../commands/model.threads.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/ThreadForm/description ` | ` "A thread form: ISO metric 60°, metric trapezoidal 30°, Acme 29°, metric buttress 3°/30°,\nbuttress inch 7°/45°, square, and the 55° and 60° pipe threads." ` | ` "A thread form: ISO metric and Unified inch 60°, metric trapezoidal 30°, Acme 29°, metric buttress 3°/30°,\nbuttress inch 7°/45°, square, and the 55° and 60° pipe threads." ` |
| ` /$defs/ThreadForm/enum ` | ` ["metric", "trapezoidal", "acme", "buttress", "buttress_asme", "square", "bspp", "rp", "bspt", "npt"] ` | ` ["metric", "unified", "trapezoidal", "acme", "buttress", "buttress_asme", "square", "bspp", "rp", "bspt", "npt"] ` |

Native metadata comparison only; runtime compatibility is not verified.
