{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "file.export_view_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-file.export_view_dxf.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/file.export_view_dxf.md)

[Current command](../commands/file.export_view_dxf.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ViewDxfStats/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 2 | See value pair 2 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 2: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "With `path`: the file written.",
    "properties": {
      "path": {
        "description": "The path the drawing was written to, as given.",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "type": "object"
  },
  {
    "description": "Without `path`: the DXF text.",
    "properties": {
      "dxf": {
        "description": "The drawing, as DXF text.",
        "type": "string"
      }
    },
    "required": [
      "dxf"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "With `path`: the file written.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "path": {
        "description": "The path the drawing was written to, as given.",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "type": "object"
  },
  {
    "description": "Without `path`: the DXF text.",
    "properties": {
      "dxf": {
        "description": "The drawing, as DXF text.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "dxf"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
