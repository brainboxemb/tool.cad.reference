{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.redefine — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-timeline.redefine.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.redefine.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"feature: id|name, command: the feature's command id, params: its parameters (the feature is rebuilt in place) → feature, recomputed, restored, rolled_back: bool (the feature is after the history marker, so the edit is not built yet; `note` then says so), warning?"
```

**0.73.0**

```json
"feature: id|name, command: the feature's command id, params: its parameters (the feature is rebuilt in place; an axis, direction, origin or translation equal to the saved one, in the component's coordinates as timeline.inspect prints it, is kept as saved, any other is read as the command reads it), world?: bool (default false: true reads every one in the world, also where it matches the saved numbers) → feature, recomputed, restored, rolled_back: bool (the feature is after the history marker, so the edit is not built yet; `note` then says so), warning? (also says which values were kept as saved, or read in the world within 1e-9 of the saved ones, where the two readings differ)"
```

Native metadata comparison only; runtime compatibility is not verified.
