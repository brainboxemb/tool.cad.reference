{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "model.threads — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-model.threads.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/model.threads.md)

[Current command](../commands/model.threads.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/ModelThread/properties/designation/description ` | `` "Its size, such as `M6x1`." `` | `` "Its size and any tolerance class, such as `M6x1`, `M8-6g` or `1/4-20 UNC-2A`." `` |
| ` /$defs/ThreadForm/description ` | See value pair 2 | See value pair 2 |
| ` /$defs/ThreadForm/enum ` | ` ["metric", "unified", "trapezoidal", "acme", "buttress", "buttress_asme", "square", "bspp", "rp", "bspt", "npt"] ` | ` ["metric", "unified", "trapezoidal", "acme", "buttress", "buttress_asme", "square", "bspp", "rp", "bspt", "npt", "custom"] ` |

#### Value pair 2: ` /$defs/ThreadForm/description `

**0.50.0**

```json
"A thread form: ISO metric and Unified inch 60°, metric trapezoidal 30°, Acme 29°, metric buttress 3°/30°,\nbuttress inch 7°/45°, square, and the 55° and 60° pipe threads."
```

**0.52.0**

```json
"A thread form: ISO metric and Unified inch 60°, metric trapezoidal 30°, Acme 29°, metric buttress 3°/30°,\nbuttress inch 7°/45°, square, the 55° and 60° pipe threads, and a custom profile (the ISO 68-1\nbasic profile at the included angle its designation gives)."
```

Native metadata comparison only; runtime compatibility is not verified.
