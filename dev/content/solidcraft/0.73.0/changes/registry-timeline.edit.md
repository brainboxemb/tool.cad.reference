{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-timeline.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.edit.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"feature: id|name, set: {fields to change, merged into the feature's definition as timeline.inspect returns it, e.g. {\"extent\": {\"distance\": \"30\"}} (extrude), {\"angle\": \"90 deg\"} (revolve); a dotted key names a nested field ({\"plane.distance\": \"8 mm\"} = {\"plane\": {\"distance\": \"8 mm\"}}); expressions are text, or a number in mm or degrees; a hole's `direction: null` clears its direction: it drills along the normal of the face its position lies on again, as a hole made without `direction`} → recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused, failing?: [{feature, error}] lists features that worked before the change and now fail"
```

**0.73.0**

```json
"feature: id|name, set: {fields to change, merged into the feature's definition as timeline.inspect returns it, e.g. {\"extent\": {\"distance\": \"30\"}} (extrude), {\"angle\": \"90 deg\"} (revolve); a dotted key names a nested field ({\"plane.distance\": \"8 mm\"} = {\"plane\": {\"distance\": \"8 mm\"}}); expressions are text, or a number in mm or degrees; a hole's `direction: null` clears its direction: it drills along the normal of the face its position lies on again, as a hole made without `direction`; a change to `name`, `suppressed` or `component` is refused: timeline.rename, timeline.suppress and component.move_features make it} → recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused, failing?: [{feature, error}] lists features that worked before the change and now fail"
```

Native metadata comparison only; runtime compatibility is not verified.
