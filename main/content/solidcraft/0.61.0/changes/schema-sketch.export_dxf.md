{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.export_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.export_dxf.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.export_dxf.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/DxfCurves ` | **Not present** | ` {"description": "exact or arcs, in any case.", "pattern": "^([Ee][Xx][Aa][Cc][Tt]\|[Aa][Rr][Cc][Ss])$", "type": "string"} ` |
| ` /description ` | `` "Save a sketch's curves as an ASCII DXF: to the file `path`, or, without it, as text in the\nreply. Construction curves are left out; splines and other curves are written as line\nsegments." `` | `` "Save a sketch's curves as an ASCII DXF: to the file `path`, or, without it, as text in the\nreply. Construction curves are left out; without `curves`, splines and other curves are\nwritten as line segments." `` |
| ` /properties/curves ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/curves `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/DxfCurves"
    },
    {
      "type": "null"
    }
  ],
  "description": "As the flat pattern's DXF. exact: an ellipse as ELLIPSE, splines and the other curves as\nSPLINE (an AutoCAD 2000 file). arcs: tangent arcs and lines within 0.001 mm, for machines\nthat read only those. Default: splines and other curves as line segments."
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/created ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /anyOf `

**0.57.0**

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

**0.61.0**

```json
[
  {
    "description": "With a `path`: the file was written.",
    "properties": {
      "created": {
        "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
        "properties": {
          "constraints": {
            "description": "Constraint ids, dimensions not among them.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "curves": {
            "description": "Curve ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "dimensions": {
            "description": "Dimension ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "points": {
            "description": "Point ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "wires": {
            "description": "The ids of 3D curves, when the command made any.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "points",
          "curves",
          "constraints",
          "dimensions"
        ],
        "type": "object"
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
      "created": {
        "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
        "properties": {
          "constraints": {
            "description": "Constraint ids, dimensions not among them.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "curves": {
            "description": "Curve ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "dimensions": {
            "description": "Dimension ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "points": {
            "description": "Point ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "wires": {
            "description": "The ids of 3D curves, when the command made any.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "points",
          "curves",
          "constraints",
          "dimensions"
        ],
        "type": "object"
      },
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

#### Value pair 2: ` /properties/created `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
  "properties": {
    "constraints": {
      "description": "Constraint ids, dimensions not among them.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "curves": {
      "description": "Curve ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dimensions": {
      "description": "Dimension ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "Point ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "wires": {
      "description": "The ids of 3D curves, when the command made any.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "points",
    "curves",
    "constraints",
    "dimensions"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
