{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.move_to_group — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-timeline.move_to_group.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.move_to_group.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"features?: [id|name], joints?: [id|name], groups?: [ids], group?: id (omit or null to move to the timeline root)"
```

**0.73.0**

```json
"features?: [id|name], joints?: [id|name], groups?: [ids], group?: id (omit or null to move to the timeline root; features from the middle of a folder then go right after that folder, refused when a feature that worked would fail, or when an active feature would end up behind the history marker)"
```

Native metadata comparison only; runtime compatibility is not verified.
