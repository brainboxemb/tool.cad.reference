{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "pointcloud.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-pointcloud.insert.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/pointcloud.insert.md)

[Current command](../commands/pointcloud.insert.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/path/description ` | `` "The file to read: a `.ply`, `.pcd`, `.xyz`, `.pts` or `.asc` file. Any other file is\nrefused." `` | `` "The file to read: a `.ply`, `.pcd`, `.e57`, `.xyz`, `.pts` or `.asc` file. Any other file\nis refused." `` |
| ` /properties/units/description ` | ` "The file's length unit: the points are scaled from the unit they came in as to mm.\nDefault: mm." ` | ` "The file's length unit: the points are scaled from the unit they came in as to mm.\nDefault: mm, and m for an E57 file (the format is always in metres)." ` |

#### Value pair 1: ` /description `

**0.45.0**

```json
"Insert a point cloud: the points of a `.ply`, `.pcd`, `.xyz`, `.pts` or `.asc` file join the\ndesign as a reference to model from. They are drawn as points and never become a body; a PLY's\nred, green and blue or a PCD's packed `rgb` become the cloud's colours, the other properties of\na PLY or PCD can colour and filter the points, and a PLY's edge and face elements become\nsegments and triangles."
```

**0.48.1**

```json
"Insert a point cloud: the points of a `.ply`, `.pcd`, `.e57`, `.xyz`, `.pts` or `.asc` file\njoin the design as a reference to model from. They are drawn as points and never become a body;\na PLY's red, green and blue, a PCD's packed `rgb` or an E57 file's colours become the cloud's\ncolours, the other properties of a PLY or PCD and an E57 file's intensity can colour and filter\nthe points, every scan of an E57 file is read and moved by its pose, and a PLY's edge and face\nelements become segments and triangles."
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
