{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.reorder_many — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-timeline.reorder_many.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.reorder_many.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"features: [id|name], position: insertion slot in the current history | after: id|name | before: id|name (exactly one; a feature not in `features`, found in the timeline as it is when the command runs); selected features keep their relative order; active?: bool (as timeline.reorder's); refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended)"
```

**0.79.0**

```json
"features: [id|name], position: insertion slot in the current history | after: id|name | before: id|name (exactly one; a feature not in `features`, found in the timeline as it is when the command runs); selected features keep their relative order; active?: bool (as timeline.reorder's); refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended), failing_joints?: [{joint, name, why}] lists the joints and mates that solved before and cannot now, as joint.solve lists them in errors"
```

Native metadata comparison only; runtime compatibility is not verified.
