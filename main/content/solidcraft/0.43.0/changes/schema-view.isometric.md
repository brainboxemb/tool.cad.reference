{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "view.isometric — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-view.isometric.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/view.isometric.md)

[Current command](../commands/view.isometric.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.42.0**

```json
"Turn the view to the command's standard orientation (front, back, left, right, top, bottom\nor isometric), as the view cube does, keeping the camera's target, distance, projection and\nup axis. Display only: the design isn't changed and nothing is added to undo."
```

**0.43.0**

```json
"Turn the view to the command's standard orientation (front, back, left, right, top, bottom\nor isometric), as the axes navigator does, keeping the camera's target, distance, projection and\nup axis. Display only: the design isn't changed and nothing is added to undo."
```

Native metadata comparison only; runtime compatibility is not verified.
