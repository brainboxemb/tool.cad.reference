{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "timeline.suppress — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-timeline.suppress.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.suppress.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"feature: id|name | features: [id|name] | groups: [timeline folder ids] (every feature and joint in those folders and their nested folders; one undo step), suppressed?: bool (default toggles: features and joints are all suppressed unless all of them already are, then all are unsuppressed) → feature: id (or features: [ids]; groups: [ids] and joints: [ids] when groups are given), suppressed, failing?: [{feature, error}] lists features that worked before the change and now fail"
```

**0.76.0**

```json
"feature: id|name | features: [id|name] | groups: [timeline folder ids] (every feature and joint in those folders and their nested folders; one undo step), suppressed?: bool (default toggles: features and joints are all suppressed unless all of them already are, then all are unsuppressed) → feature: id (or features: [ids]; groups: [ids] and joints: [ids] when groups are given), suppressed, failing?: [{feature, error}] lists features that worked before the change and now fail, warnings?: [{feature, warning}] (the features whose warning the change gave, changed or ended: the warning now, null when it ended)"
```

Native metadata comparison only; runtime compatibility is not verified.
