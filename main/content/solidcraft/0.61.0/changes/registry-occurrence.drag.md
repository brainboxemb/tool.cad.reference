{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "occurrence.drag — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-occurrence.drag.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/occurrence.drag.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"occurrence or path: exact placement; at: [x,y,z] world point on it; point: [x,y,z] where it goes. Moves the placement by point - at (with any chain of joints it is in that is joined to nothing grounded) and captures its position; other pending moves stay pending. Shared definitions move in all placements. Grounded parts and parts joints hold to something fixed are refused (joint.reach moves those)"
```

**0.61.0**

```json
"occurrence or path: exact placement; at: [x,y,z] world point on it; point: [x,y,z] where it goes; or instead of at/point rotate: {origin: [x,y,z], axis: [x,y,z], angle: radians}, a turn about that world line. Moves the placement by point - at, or turns it, (with any chain of joints it is in that is joined to nothing grounded) and captures its position; other pending moves stay pending. Shared definitions move in all placements. Grounded parts and parts joints hold to something fixed are refused (joint.reach moves those)"
```

Native metadata comparison only; runtime compatibility is not verified.
