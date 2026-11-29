{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.scene — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.scene.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.scene.md)

[Current command](../commands/drawing.scene.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/BoxResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/LinesStatsResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PaperSegment/anyOf ` | See value pair 3 | See value pair 3 |
| ` /$defs/SheetObjectResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetPaperScene/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetPaperSegment/anyOf ` | See value pair 6 | See value pair 6 |
| ` /$defs/SheetSceneBalloon/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneDimension/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneFill/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneHatch/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneLabel/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneNote/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneSketch/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneTable/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneTag/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneView/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 3: ` /$defs/PaperSegment/anyOf `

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

#### Value pair 6: ` /$defs/SheetPaperSegment/anyOf `

**0.45.0**

```json
[
  {
    "$ref": "#/$defs/PaperSegment"
  },
  {
    "additionalProperties": false,
    "properties": {
      "p0": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "p1": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "p2": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "p3": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": {
        "const": "cubic"
      }
    },
    "required": [
      "type",
      "p0",
      "p1",
      "p2",
      "p3"
    ],
    "type": "object"
  },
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
      "apex": {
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
        "const": "conic"
      },
      "w": {
        "exclusiveMinimum": 0,
        "type": "number"
      }
    },
    "required": [
      "type",
      "a",
      "apex",
      "b",
      "w"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "n": {
        "maximum": 9,
        "minimum": 4,
        "type": "integer"
      },
      "p": {
        "items": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "maxItems": 10,
        "minItems": 10,
        "type": "array"
      },
      "type": {
        "const": "bezier"
      }
    },
    "required": [
      "type",
      "n",
      "p"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "$ref": "#/$defs/PaperSegment"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "p0": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "p1": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "p2": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "p3": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": {
        "const": "cubic"
      }
    },
    "required": [
      "type",
      "p0",
      "p1",
      "p2",
      "p3"
    ],
    "type": "object"
  },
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
      "apex": {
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
        "const": "conic"
      },
      "w": {
        "exclusiveMinimum": 0,
        "type": "number"
      }
    },
    "required": [
      "type",
      "a",
      "apex",
      "b",
      "w"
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
      "n": {
        "maximum": 9,
        "minimum": 4,
        "type": "integer"
      },
      "p": {
        "items": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "maxItems": 10,
        "minItems": 10,
        "type": "array"
      },
      "type": {
        "const": "bezier"
      }
    },
    "required": [
      "type",
      "n",
      "p"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
