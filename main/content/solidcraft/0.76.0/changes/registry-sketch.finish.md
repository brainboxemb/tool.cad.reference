{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.finish — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-sketch.finish.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.finish.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"restore_marker?: bool (default true); false transfers the temporary marker directly to another editor without rebuilding the intervening timeline. A model sketch reports features that worked before the edit and now fail in `failing`"
```

**0.76.0**

```json
"restore_marker?: bool (default true); false transfers the temporary marker directly to another editor without rebuilding the intervening timeline. A model sketch reports features that worked before the edit and now fail in `failing`, and in `warnings` the features whose warning the edit gave, changed or ended, as {feature, warning}: the warning now, null when it ended"
```

Native metadata comparison only; runtime compatibility is not verified.
