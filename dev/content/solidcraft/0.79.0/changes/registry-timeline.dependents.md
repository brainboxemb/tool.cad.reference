{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.dependents — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-timeline.dependents.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.dependents.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"feature: id|name → features deleted with it, and features that would fail without it"
```

**0.79.0**

```json
"feature: id|name | features: [id|name] (checked as one delete); to_marker?: bool (default false; with the history rolled back, check only the features before the marker) → deleted_with_it, would_fail (features), unchecked (if any: the features after the marker, not checked), lost_canvases (if any: canvases that take their size and place from a sketch that would go)"
```

Native metadata comparison only; runtime compatibility is not verified.
