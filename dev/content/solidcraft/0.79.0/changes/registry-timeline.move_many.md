{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.move_many — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-timeline.move_many.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.move_many.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"features?: [id|name], groups?: [folder ids], group?: folder id, position: insertion slot | after: id|name | before: id|name (exactly one; a feature that does not move, found in the timeline as it is when the command runs), active?: bool (true = the moved contents end up before the history marker, false = behind it; other features keep their state); atomically changes folder membership and moves all selected contents as one block; refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended)"
```

**0.79.0**

```json
"features?: [id|name], groups?: [folder ids], group?: folder id, position: insertion slot | after: id|name | before: id|name (exactly one; a feature that does not move, found in the timeline as it is when the command runs), active?: bool (true = the moved contents end up before the history marker, false = behind it; other features keep their state); atomically changes folder membership and moves all selected contents as one block; refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended), failing_joints?: [{joint, name, why}] lists the joints and mates that solved before and cannot now, as joint.solve lists them in errors"
```

Native metadata comparison only; runtime compatibility is not verified.
