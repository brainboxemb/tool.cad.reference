{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "model.threads — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-model.threads.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/model.threads.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
""
```

**0.73.0**

```json
"no parameters → threads: [{feature, body, designation, major_diameter, radius, pitch, internal, series, class?, hand, starts, axis_point, axis, start, end}] (mm), the threads of the design as built, cosmetic and modelled, in timeline order: none from a suppressed feature or one past the history marker. Read-only"
```

Native metadata comparison only; runtime compatibility is not verified.
