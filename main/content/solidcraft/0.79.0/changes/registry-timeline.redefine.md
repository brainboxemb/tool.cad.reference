{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.redefine — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-timeline.redefine.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.redefine.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"feature: id|name, command: the feature's command id, params: its parameters (the feature is rebuilt in place; an axis, direction, origin or translation equal to the saved one, in the component's coordinates as timeline.inspect prints it, is kept as saved, any other is read as the command reads it), world?: bool (default false: true reads every one in the world, also where it matches the saved numbers) → feature, recomputed, restored, rolled_back: bool (the feature is after the history marker, so the edit is not built yet; `note` then says so), warning? (also says which values were kept as saved, or read in the world within 1e-9 of the saved ones, where the two readings differ)"
```

**0.79.0**

```json
"feature: id|name, command: the feature's command id, params: its parameters (the feature is rebuilt in place; an axis, direction, origin or translation equal to the saved one, in the component's coordinates as timeline.inspect prints it, is kept as saved, any other is read as the command reads it), world?: bool (default false: true reads every one in the world, also where it matches the saved numbers) → feature, recomputed, restored, rolled_back: bool (the feature is after the history marker, so the edit is not built yet; `note` then says so), failing?: [{feature, error}] lists later features that worked before the edit and now fail, failing_joints?: [{joint, name, why}] lists the joints and mates that solved before and cannot now, as joint.solve lists them in errors, warning? (also says which values were kept as saved, or read in the world within 1e-9 of the saved ones, where the two readings differ), notice?: {message, contact, action} (a join kept pieces that only touch as separate bodies: why, and the command that makes them one body)"
```

Native metadata comparison only; runtime compatibility is not verified.
