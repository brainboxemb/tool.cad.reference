{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.view.snapshot — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.view.snapshot.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.view.snapshot.md)

[Current command](../commands/drawing.view.snapshot.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/DrawingScale/description ` | ` "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1. When not given, the largest ISO 5455 scale at which the view fits the sheet's drawing area." ` | ` "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest ISO 5455 scale at which the view fits the sheet's drawing area." ` |
| ` /$defs/DrawingScale/pattern ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/DrawingScale/pattern `

**0.45.0**

```json
"^[0-9]+(\\.[0-9]+)?:[0-9]+(\\.[0-9]+)?$"
```

**0.48.1**

```json
"^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$"
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/BoxResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/CurveAccuracy/anyOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/ExtentsResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/LineResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/LineSourceResult/oneOf ` | See value pair 5 | See value pair 5 |
| ` /$defs/LinesStatsResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/LinesStatusResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/MeasurementResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PaperSegment/anyOf ` | See value pair 9 | See value pair 9 |
| ` /$defs/PictureResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PieceResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ScaleResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SnapshotSheet/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SourceResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ThreadPieceResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ThreadResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ViewPaperScene/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ViewResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 2: ` /$defs/CurveAccuracy/anyOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "kind": {
        "const": "analytic"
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
        "const": "bounded"
      },
      "max_deviation_mm": {
        "minimum": 0,
        "type": "number"
      }
    },
    "required": [
      "kind",
      "max_deviation_mm"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "kind": {
        "const": "sampled"
      },
      "max_sample_deviation_mm": {
        "minimum": 0,
        "type": "number"
      }
    },
    "required": [
      "kind",
      "max_sample_deviation_mm"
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
        "const": "analytic"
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
        "const": "bounded"
      },
      "max_deviation_mm": {
        "minimum": 0,
        "type": "number"
      }
    },
    "required": [
      "kind",
      "max_deviation_mm"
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
        "const": "sampled"
      },
      "max_sample_deviation_mm": {
        "minimum": 0,
        "type": "number"
      }
    },
    "required": [
      "kind",
      "max_sample_deviation_mm"
    ],
    "type": "object"
  }
]
```

#### Value pair 5: ` /$defs/LineSourceResult/oneOf `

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

#### Value pair 9: ` /$defs/PaperSegment/anyOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "a": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "b": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": {
        "const": "line"
      }
    },
    "required": [
      "type",
      "a",
      "b"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "center": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "radius": {
        "type": "number"
      },
      "start": {
        "type": "number"
      },
      "sweep": {
        "type": "number"
      },
      "type": {
        "const": "arc"
      }
    },
    "required": [
      "type",
      "center",
      "radius",
      "start",
      "sweep"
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
      "a": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "b": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "line"
      }
    },
    "required": [
      "type",
      "a",
      "b"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "center": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "radius": {
        "type": "number"
      },
      "start": {
        "type": "number"
      },
      "sweep": {
        "type": "number"
      },
      "type": {
        "const": "arc"
      }
    },
    "required": [
      "type",
      "center",
      "radius",
      "start",
      "sweep"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
