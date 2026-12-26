{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.group.open — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.group.open.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.group.open.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"group: id. Opens the group to edit its curves in place, without ungrouping it: the group stays where it is (its axis, and everything outside the group, is held where it is while it is open), the constraints it held drive again (those that no longer hold where the geometry is, as after a turn or a resize, are removed: `dropped`), and its curves can be trimmed, filleted, dimensioned, dragged one by one, deleted, and drawn to. One group is open at a time: another open group is closed first (`closed`). Finishing the sketch closes it. Returns group, restored, dropped, closed?"
```

**0.73.0**

```json
"group: id. Opens the group to edit its curves in place, without ungrouping it: the group stays where it is (its axis, and everything outside the group, is held where it is while it is open), the constraints it held drive again (those that no longer hold where the geometry is, as after a turn or a resize, are removed: `dropped`), and its curves can be trimmed, filleted, dimensioned, dragged one by one, deleted, and drawn to. One group is open at a time: another open group is closed first (`closed`). Finishing the sketch closes it. Returns group, restored, dropped, closed?; sketch?: id or name (default: the sketch being edited). A group stays open only while its sketch is edited, so `sketch` must be the sketch being edited: edit that sketch first"
```

Native metadata comparison only; runtime compatibility is not verified.
