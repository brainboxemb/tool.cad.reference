{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "route.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-route.edit.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.edit.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"route: id|name; anchors?: [{occurrence, point, radius?, round?}…] (replace them all, `route.create`'s form); name?; od? (null clears the diameter; omit to keep it) → route (unchanged), name. One undo step"
```

**0.61.0**

```json
"route: id|name; anchors?: [{occurrence, point, radius?, round?}…] (replace them all, `route.create`'s form); name?; od? (null clears the diameter; omit to keep it); lengths? (null clears them; omit to keep them) or cut_length? (shared out over the spans as laid at the pose shown) → route (unchanged), name. One undo step"
```

Native metadata comparison only; runtime compatibility is not verified.
