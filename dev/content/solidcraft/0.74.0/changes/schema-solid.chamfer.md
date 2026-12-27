{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "solid.chamfer — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-solid.chamfer.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.chamfer.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/ChamferOverflowParam/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/ChamferOverflowParam/description `

**0.73.0**

```json
"What a chamfer bigger than a face beside its edge does at that face's far edge: roll_past (the default) cuts on past the edge at the same angle, also into the floor beside a low step; keep_edges runs the chamfer from its distance on the wider face to that far edge, so the edge and the face beyond it stay where they are and the chamfer is flatter or steeper than an equal one. Applies to one straight edge chamfered by equal distances; other chamfers cut past. The edge is kept only at the foot of a step: where the narrow face ends at an outside edge, such as the bottom of a plate, or where both faces beside the edge are narrower than the chamfer, it cuts past without a message. Matching ignores case."
```

**0.74.0**

```json
"What a chamfer bigger than a face beside its edge does at that face's far edge: roll_past (the default) cuts on past the edge at the same angle, also into the floor beside a low step; keep_edges runs the chamfer from its distance on the wider face to that far edge, so the edge and the face beyond it stay where they are and the chamfer is flatter or steeper than an equal one. Applies to one straight edge chamfered by equal distances; other chamfers cut past. The edge is kept only at the foot of a step: where the narrow face ends at an outside edge, such as the bottom of a plate, where both faces beside the edge are narrower than the chamfer, or where something stands on the step or is cut into it across the line the chamfer starts on, it cuts past with a warning. Matching ignores case."
```

Native metadata comparison only; runtime compatibility is not verified.
