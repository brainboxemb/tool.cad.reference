{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.scene.line — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.scene.line.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.scene.line.md)

[Current command](../commands/drawing.scene.line.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/LineHitResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/LineSourceResult/oneOf ` | See value pair 2 | See value pair 2 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 2: ` /$defs/LineSourceResult/oneOf `

**0.45.0**

```json
[
  {
    "properties": {
      "edge": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "kind": {
        "const": "edge",
        "type": "string"
      },
      "tangent": {
        "type": "boolean"
      }
    },
    "required": [
      "kind",
      "edge",
      "tangent"
    ],
    "type": "object"
  },
  {
    "properties": {
      "face": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "kind": {
        "const": "silhouette",
        "type": "string"
      }
    },
    "required": [
      "kind",
      "face"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "properties": {
      "edge": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "edge",
        "type": "string"
      },
      "tangent": {
        "type": "boolean"
      }
    },
    "required": [
      "kind",
      "edge",
      "tangent"
    ],
    "type": "object"
  },
  {
    "properties": {
      "face": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "silhouette",
        "type": "string"
      }
    },
    "required": [
      "kind",
      "face"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
