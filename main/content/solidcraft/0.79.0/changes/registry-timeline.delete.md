{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-timeline.delete.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.delete.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"feature: id|name | features: [id|name] | groups: [timeline folder ids] (a folder goes with all its features, joints and nested folders; one undo step; a sketch takes its dependent features with it) → deleted: [feature ids]; joints?: [joint ids]; groups?: [folder ids deleted]; failing?: [{feature, error}] (later features that worked and now fail); warnings?: [{feature, warning}] (the features whose warning the delete gave, changed or ended: the warning now, null when it ended); failing_joints?: [{joint, name, why}] (joints and mates that solved and now cannot, a lost face or origin)"
```

**0.79.0**

```json
"feature: id|name | features: [id|name] | groups: [timeline folder ids] (a folder goes with all its features, joints and nested folders; one undo step; a sketch takes its dependent features with it) ; to_marker?: bool (default false; with the history rolled back, check only the features before the marker) → deleted: [feature ids]; joints?: [joint ids]; groups?: [folder ids deleted]; unchecked?: [names of the features after the marker, not checked]; failing?: [{feature, error}] (later features that worked and now fail); warnings?: [{feature, warning}] (the features whose warning the delete gave, changed or ended: the warning now, null when it ended); failing_joints?: [{joint, name, why}] (joints and mates that solved and now cannot, a lost face or origin)"
```

Native metadata comparison only; runtime compatibility is not verified.
