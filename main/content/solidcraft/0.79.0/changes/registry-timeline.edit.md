{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-timeline.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.edit.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"feature: id|name, set: {fields to change, merged into the feature's definition as timeline.inspect returns it, e.g. {\"extent\": {\"distance\": \"30\"}} (extrude), {\"angle\": \"90 deg\"} (revolve); a dotted key names a nested field ({\"plane.distance\": \"8 mm\"} = {\"plane\": {\"distance\": \"8 mm\"}}); expressions are text, or a number in mm or degrees; a hole's `direction: null` clears its direction: it drills along the normal of the face its position lies on again, as a hole made without `direction`; a hole's `clearance: null` (or a `thread` given) drops its bolt record: a hole that followed a bolt parameter keeps the size it has now, and a recess its screw head sized is cut at its field's size, without the allowance, as taking the head off in Edit Hole does; a size given (`diameter`, `hole.cb_diameter`, `far.cb_diameter`) is the hole's own, even at the text it had; a change to `name`, `suppressed` or `component` is refused: timeline.rename, timeline.suppress and component.move_features make it} → recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused, failing?: [{feature, error}] lists features that worked before the change and now fail"
```

**0.79.0**

```json
"feature: id|name, set: {fields to change, merged into the feature's definition as timeline.inspect returns it, e.g. {\"extent\": {\"distance\": \"30\"}} (extrude), {\"angle\": \"90 deg\"} (revolve); a dotted key names a nested field ({\"plane.distance\": \"8 mm\"} = {\"plane\": {\"distance\": \"8 mm\"}}); expressions are text, or a number in mm or degrees; a hole's `direction: null` clears its direction: it drills along the normal of the face its position lies on again, as a hole made without `direction`; a hole's `clearance: null` (or a `thread` given) drops its bolt record: a hole that followed a bolt parameter keeps the size it has now, and a recess its screw head sized is cut at its field's size, without the allowance, as taking the head off in Edit Hole does; a size given (`diameter`, `hole.cb_diameter`, `far.cb_diameter`) is the hole's own, even at the text it had; a change to `name`, `suppressed` or `component` is refused: timeline.rename, timeline.suppress and component.move_features make it} → recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused, failing?: [{feature, error}] lists features that worked before the change and now fail, failing_joints?: [{joint, name, why}] lists the joints and mates that solved before and cannot now, as joint.solve lists them in errors, notice?: {message, contact, action} (a join kept pieces that only touch as separate bodies: why, and the command that makes them one body)"
```

Native metadata comparison only; runtime compatibility is not verified.
