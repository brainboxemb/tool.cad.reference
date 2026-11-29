{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "pointcloud.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-pointcloud.insert.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/pointcloud.insert.md)

[Current command](../commands/pointcloud.insert.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/path/description ` | `` "The file to read: a `.ply`, `.xyz` or `.pts` file. Any other file is refused." `` | `` "The file to read: a `.ply`, `.pcd`, `.xyz`, `.pts` or `.asc` file. Any other file is\nrefused." `` |

#### Value pair 1: ` /description `

**0.43.0**

```json
"Insert a point cloud: the points of a `.ply`, `.xyz` or `.pts` file join the design as a\nreference to model from. They are drawn as points and never become a body; a PLY's red, green\nand blue become the cloud's colours, its other properties can colour and filter the points, and\nits edge and face elements become segments and triangles."
```

**0.45.0**

```json
"Insert a point cloud: the points of a `.ply`, `.pcd`, `.xyz`, `.pts` or `.asc` file join the\ndesign as a reference to model from. They are drawn as points and never become a body; a PLY's\nred, green and blue or a PCD's packed `rgb` become the cloud's colours, the other properties of\na PLY or PCD can colour and filter the points, and a PLY's edge and face elements become\nsegments and triangles."
```

Native metadata comparison only; runtime compatibility is not verified.
