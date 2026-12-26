{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.cancel — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.cancel.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.cancel.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Finish Sketch", "in_menu": false, "label": "Cancel", "tab": "Sketch"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"Leaves the sketch without keeping what changed since it was created or opened for editing: the design goes back to how it was then (a new sketch is removed), as one step that Undo brings back. Refused when the undo history no longer leads back to that point (use Undo instead). restore_marker?: bool (default true); false transfers the temporary marker to another editor"
```

**0.73.0**

```json
"Leaves the sketch without keeping what changed since it was created or opened for editing: the design goes back to how it was then (a new sketch is removed), as one step that Undo brings back. Refused when the undo history no longer leads back to that point (use Finish Sketch instead: it leaves the sketch as it is now, and removes one opened in the window that has nothing in it). restore_marker?: bool (default true); false transfers the temporary marker to another editor"
```

Native metadata comparison only; runtime compatibility is not verified.
