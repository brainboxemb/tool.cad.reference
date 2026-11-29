{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.fill.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.fill.inspect.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.fill.inspect.md)

[Current command](../commands/drawing.fill.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Boundary/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Paint/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/Reading/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 2: ` /$defs/Paint/oneOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "kind": {
        "const": "solid",
        "type": "string"
      }
    },
    "required": [
      "kind"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "kind": {
        "const": "hatch",
        "type": "string"
      },
      "pattern": {
        "type": "string"
      },
      "pen_width_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "kind",
      "pattern",
      "pen_width_mm"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "solid",
        "type": "string"
      }
    },
    "required": [
      "kind"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "hatch",
        "type": "string"
      },
      "pattern": {
        "type": "string"
      },
      "pen_width_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "kind",
      "pattern",
      "pen_width_mm"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
