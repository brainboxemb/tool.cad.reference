{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "pointcloud.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-pointcloud.insert.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/pointcloud.insert.md)

[Current command](../commands/pointcloud.insert.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/CloudUp ` | See value pair 1 | See value pair 1 |
| ` /properties/up ` | See value pair 2 | See value pair 2 |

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

#### Value pair 2: ` /properties/up `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/CloudUp"
    },
    {
      "type": "null"
    }
  ],
  "description": "The file's up axis: `y` turns the points a quarter turn about X so the file's Y is the\ndesign's Z, for a scan written with Y up. Default: z (the points as the file has them)."
}
```

Native metadata comparison only; runtime compatibility is not verified.
