{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "selection.get — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-selection.get.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/selection.get.md)

## Output: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/SelectionItem/properties/kind/enum ` | See value pair 1 | See value pair 1 |
| ` /$defs/SelectionItem/properties/type/enum ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/SelectionItem/properties/kind/enum `

**0.76.0**

```json
[
  "occurrence",
  "joint_origin",
  "body",
  "edge",
  "face",
  "cut_face",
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

**0.77.0**

```json
[
  "occurrence",
  "joint_origin",
  "body",
  "edge",
  "face",
  "cut_face",
  "cut_edge",
  "cut_vertex",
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

#### Value pair 2: ` /$defs/SelectionItem/properties/type/enum `

**0.76.0**

```json
[
  "occurrence",
  "joint_origin",
  "body",
  "edge",
  "face",
  "cut_face",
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

**0.77.0**

```json
[
  "occurrence",
  "joint_origin",
  "body",
  "edge",
  "face",
  "cut_face",
  "cut_edge",
  "cut_vertex",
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
