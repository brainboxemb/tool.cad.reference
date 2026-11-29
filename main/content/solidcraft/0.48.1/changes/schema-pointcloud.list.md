{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "pointcloud.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-pointcloud.list.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/pointcloud.list.md)

[Current command](../commands/pointcloud.list.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/PointCloudFilter/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/PointCloudFilter/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PointCloudInfo/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PointCloudProperty/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /$defs/PointCloudFilter/anyOf `

**0.45.0**

```json
[
  {
    "description": "Whose value lies in the range, both ends included.",
    "properties": {
      "range": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      }
    },
    "required": [
      "range"
    ],
    "type": "object"
  },
  {
    "description": "Which are one of these whole numbers, for a property with named values.",
    "properties": {
      "values": {
        "items": {
          "format": "int32",
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "values"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "Whose value lies in the range, both ends included.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "range": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      }
    },
    "required": [
      "range"
    ],
    "type": "object"
  },
  {
    "description": "Which are one of these whole numbers, for a property with named values.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "values": {
        "items": {
          "format": "int32",
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "values"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
