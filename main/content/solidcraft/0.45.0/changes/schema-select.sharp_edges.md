{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "select.sharp_edges — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-select.sharp_edges.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/select.sharp_edges.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Select the sharp edges of solid bodies: every edge between two faces whose outward normals\nturn by more than `angle_deg` across it somewhere along it (0 for faces that continue each\nother, 90 at a box's corner). The angle is measured on the faces' exact surfaces, never on the\ndisplay mesh, and tangent edges (within a degree) are never selected. `body` names one body;\nwithout it every shown solid body is searched. Mesh bodies are left out. What it selects is\n`select.set`'s own reply. Not an undo step.",
    "properties": {
      "add": {
        "default": null,
        "description": "Add to the current selection instead of replacing it. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "angle_deg": {
        "default": null,
        "description": "The threshold in degrees, 1 to 179: an edge is selected where its faces' normals turn by\nmore than this. Default: 30.",
        "format": "double",
        "maximum": 179.0,
        "minimum": 1.0,
        "type": [
          "number",
          "null"
        ]
      },
      "body": {
        "default": null,
        "description": "The name of a solid body in the design. Default: every shown solid body.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "SharpEdgesParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `select.set` returns.",
    "properties": {
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "selected": {
        "description": "How many items are selected now.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "selected"
    ],
    "title": "SelectSetResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
