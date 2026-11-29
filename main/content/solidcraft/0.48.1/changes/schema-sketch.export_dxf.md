{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.export_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.export_dxf.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.export_dxf.md)

[Current command](../commands/sketch.export_dxf.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "With a `path`: the file was written.",
    "properties": {
      "entities": {
        "description": "How many entities it holds.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "path": {
        "description": "The file written, as given.",
        "type": "string"
      }
    },
    "required": [
      "path",
      "entities"
    ],
    "type": "object"
  },
  {
    "description": "Without one: the DXF as text.",
    "properties": {
      "dxf": {
        "description": "The DXF file's text.",
        "type": "string"
      },
      "entities": {
        "description": "How many entities it holds.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "dxf",
      "entities"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "With a `path`: the file was written.",
    "properties": {
      "entities": {
        "description": "How many entities it holds.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "path": {
        "description": "The file written, as given.",
        "type": "string"
      }
    },
    "required": [
      "path",
      "entities"
    ],
    "type": "object"
  },
  {
    "description": "Without one: the DXF as text.",
    "properties": {
      "dxf": {
        "description": "The DXF file's text.",
        "type": "string"
      },
      "entities": {
        "description": "How many entities it holds.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "dxf",
      "entities"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
