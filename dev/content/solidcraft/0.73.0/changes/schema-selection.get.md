{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "selection.get — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-selection.get.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/selection.get.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/SelectionItem/properties/kind/enum ` | See value pair 1 | See value pair 1 |
| ` /$defs/SelectionItem/properties/name/description ` | ` "A face's or edge's persistent name, a feature's or an occurrence's name." ` | ` "A face's or edge's persistent name, a feature's, occurrence's or joint origin's name." ` |
| ` /$defs/SelectionItem/properties/position/description ` | ` "Where a sketch point or midpoint is." ` | ` "Where a sketch point, midpoint or joint origin is in the world." ` |
| ` /$defs/SelectionItem/properties/surface/description ` | ` "A face's surface: its type and the figures that go with it." ` | `` "A face's surface: its type and the figures that go with it. A torus's `major_radius` is more than 0, less than its `minor_radius` on a barrel's lemon-shaped side." `` |
| ` /$defs/SelectionItem/properties/type/enum ` | See value pair 5 | See value pair 5 |
| ` /$defs/SelectionItem/properties/visible/description ` | ` "Whether a body is shown." ` | ` "Whether a body or joint origin is shown." ` |

#### Value pair 1: ` /$defs/SelectionItem/properties/kind/enum `

**0.61.0**

```json
[
  "occurrence",
  "body",
  "edge",
  "face",
  "feature",
  "sketch_curve",
  "sketch_point",
  "sketch_midpoint",
  "external_sketch_curve",
  "external_sketch_point",
  "sketch_constraint",
  "profile",
  "plane",
  "construction_point",
  "axis",
  "vertex"
]
```

**0.73.0**

```json
[
  "occurrence",
  "joint_origin",
  "body",
  "edge",
  "face",
  "feature",
  "sketch_curve",
  "sketch_point",
  "sketch_midpoint",
  "external_sketch_curve",
  "external_sketch_point",
  "sketch_constraint",
  "profile",
  "plane",
  "construction_point",
  "axis",
  "vertex"
]
```

#### Value pair 5: ` /$defs/SelectionItem/properties/type/enum `

**0.61.0**

```json
[
  "occurrence",
  "body",
  "edge",
  "face",
  "feature",
  "sketch_curve",
  "sketch_point",
  "sketch_midpoint",
  "external_sketch_curve",
  "external_sketch_point",
  "sketch_constraint",
  "profile",
  "plane",
  "construction_point",
  "axis",
  "vertex"
]
```

**0.73.0**

```json
[
  "occurrence",
  "joint_origin",
  "body",
  "edge",
  "face",
  "feature",
  "sketch_curve",
  "sketch_point",
  "sketch_midpoint",
  "external_sketch_curve",
  "external_sketch_point",
  "sketch_constraint",
  "profile",
  "plane",
  "construction_point",
  "axis",
  "vertex"
]
```

Native metadata comparison only; runtime compatibility is not verified.
