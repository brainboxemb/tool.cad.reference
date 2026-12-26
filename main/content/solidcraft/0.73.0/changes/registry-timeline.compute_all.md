{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.compute_all — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-timeline.compute_all.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.compute_all.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Design", "in_menu": false, "label": "Compute All", "tab": "Manage"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
""
```

**0.73.0**

```json
"no parameters → features: how many features the timeline holds, errors: how many of them failed. Throws away every cached result and computes again the features before the history marker; features past it and suppressed ones are skipped, and count in features but never in errors"
```

Native metadata comparison only; runtime compatibility is not verified.
