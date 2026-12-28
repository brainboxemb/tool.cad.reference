{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "timeline.move_to_group — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-timeline.move_to_group.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.move_to_group.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` label ` | ` "Move Features to Folder" ` | ` "Move to Folder" ` |
| ` params ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` params `

**0.74.0**

```json
"features?: [id|name], joints?: [id|name], groups?: [ids], group?: id (omit or null to move to the timeline root; features from the middle of a folder then go right after that folder, refused when a feature that worked would fail, or when an active feature would end up behind the history marker)"
```

**0.75.0**

```json
"features?: [id|name], joints?: [id|name], groups?: [ids], group?: id (features that are not next to that folder move to its end, or to its start when they stand before it, when nothing breaks there, and are active or rolled back as the features there; omit or null to move to the timeline root; features from the middle of a folder then go right after that folder, refused when a feature that worked would fail, or when an active feature would end up behind the history marker)"
```

Native metadata comparison only; runtime compatibility is not verified.
