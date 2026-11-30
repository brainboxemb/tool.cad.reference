{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "pointcloud.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-pointcloud.edit.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/pointcloud.edit.md)

[Current command](../commands/pointcloud.edit.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/CloudUp ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/up ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/CloudUp"}, {"type": "null"}], "description": "The file's up axis: the points are turned from the axis they were read with to this one,\nin the cloud's own frame, so its placement is kept."} ` |

#### Value pair 1: ` /$defs/CloudUp `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "The up axis of a point cloud file.",
  "oneOf": [
    {
      "const": "z",
      "description": "Z up, as the design is.",
      "type": "string"
    },
    {
      "const": "y",
      "description": "Y up, as many scanners and phone scanning apps write.",
      "type": "string"
    }
  ]
}
```

#### Value pair 2: ` /description `

**0.50.0**

```json
"Edit a point cloud: its name, whether it is drawn, the size of its points, how they are\ncoloured and which of them are shown. A key left out keeps what the cloud has; the points\nthemselves change only with `units`, which scales them, and `matrix`, which moves them."
```

**0.52.0**

```json
"Edit a point cloud: its name, whether it is drawn, the size of its points, how they are\ncoloured and which of them are shown. A key left out keeps what the cloud has; the points\nthemselves change only with `units`, which scales them, `up`, which turns them, and `matrix`,\nwhich moves them."
```

Native metadata comparison only; runtime compatibility is not verified.
