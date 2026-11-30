{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "pointcloud.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-pointcloud.list.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/pointcloud.list.md)

[Current command](../commands/pointcloud.list.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/PointCloudInfo/properties/up ` | **Not present** | `` {"description": "The file's up axis the points were turned from: `z` or `y`.", "type": "string"} `` |
| ` /$defs/PointCloudInfo/required ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/PointCloudInfo/required `

**0.50.0**

```json
[
  "cloud",
  "name",
  "file",
  "source",
  "points",
  "segments",
  "triangles",
  "source_points",
  "units",
  "visible",
  "point_size",
  "color_by",
  "color",
  "colored",
  "properties",
  "filters",
  "color_range",
  "height_range",
  "height_auto",
  "bounds",
  "matrix"
]
```

**0.52.0**

```json
[
  "cloud",
  "name",
  "file",
  "source",
  "points",
  "segments",
  "triangles",
  "source_points",
  "units",
  "up",
  "visible",
  "point_size",
  "color_by",
  "color",
  "colored",
  "properties",
  "filters",
  "color_range",
  "height_range",
  "height_auto",
  "bounds",
  "matrix"
]
```

Native metadata comparison only; runtime compatibility is not verified.
