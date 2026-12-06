{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "inspect.socket_reach — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-inspect.socket_reach.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/inspect.socket_reach.md)

[Current command](../commands/inspect.socket_reach.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` panel ` | ` "" ` | ` "INSPECT" ` |
| ` params ` | See value pair 2 | See value pair 2 |
| ` tab ` | ` "" ` | ` "SOLID" ` |

#### Value pair 2: ` params `

**0.54.1**

```json
"edge: [x,y,z] (a point on a circular edge: a hole's rim, a bolt head's or a nut's top edge); diameter: mm (the socket's outside diameter); length: mm (how far along the axis to check, from the edge's plane); flip?: bool (approach from the other side; default: the side the edge has no material on); ignore?: [bodies] (bodies the socket may overlap, such as the fastener) → origin (the edge's centre), direction (unit, the way the socket's space runs), diameter_mm, length_mm, clear: bool, blocked: [{body, volume_mm3, from_mm (along the axis from the edge's plane), bbox}] (largest first), unchecked: [{body, reason}] (mesh bodies). Overlaps are measured on the exact faces; nothing is added to the design"
```

**0.56.0**

```json
"edge: [x,y,z] (a point on a circular edge: a hole's rim, a bolt head's or a nut's top edge); diameter: mm (the socket's outside diameter); length: mm (how far along the axis to check, from the edge's plane); flip?: bool (approach from the other side; default: the side the edge has no material on); ignore?: [bodies] (bodies the socket may overlap, such as the fastener) → origin (the edge's centre), direction (unit, the way the socket's space runs), diameter_mm, length_mm, clear: bool (nothing blocks it and no body that may reach into it went unchecked), blocked: [{body, volume_mm3, from_mm (along the axis from the edge's plane), bbox}] (largest first), unchecked: [{body, reason}] (mesh bodies near the socket, overlaps that failed). Overlaps are measured on the exact faces; nothing is added to the design"
```

Native metadata comparison only; runtime compatibility is not verified.
