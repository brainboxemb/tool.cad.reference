{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "timeline.reorder — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-timeline.reorder.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.reorder.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"feature: id|name, position: its new index | after: id|name | before: id|name (exactly one; another feature, found in the timeline as it is when the command runs), active?: bool (true = it ends up before the history marker, false = behind it; other features keep their state); refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → feature, position: its index now, from: its index before, moved: bool, note?: why nothing moved, or that a position past the end meant the last slot"
```

**0.76.0**

```json
"feature: id|name, position: its new index | after: id|name | before: id|name (exactly one; another feature, found in the timeline as it is when the command runs), active?: bool (true = it ends up before the history marker, false = behind it; other features keep their state); refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → feature, position: its index now, from: its index before, moved: bool, note?: why nothing moved, or that a position past the end meant the last slot, warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended)"
```

Native metadata comparison only; runtime compatibility is not verified.
