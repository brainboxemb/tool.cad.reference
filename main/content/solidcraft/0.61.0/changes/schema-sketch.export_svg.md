{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.export_svg — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.export_svg.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.export_svg.md)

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
      "elements": {
        "description": "How many drawn elements it holds (a closed profile with its holes is one).",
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
      "elements"
    ],
    "type": "object"
  },
  {
    "description": "Without one: the SVG as text.",
    "properties": {
      "elements": {
        "description": "How many drawn elements it holds (a closed profile with its holes is one).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "svg": {
        "description": "The SVG file's text.",
        "type": "string"
      }
    },
    "required": [
      "svg",
      "elements"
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
      "elements": {
        "description": "How many drawn elements it holds (a closed profile with its holes is one).",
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
      "elements"
    ],
    "type": "object"
  },
  {
    "description": "Without one: the SVG as text.",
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
      "elements": {
        "description": "How many drawn elements it holds (a closed profile with its holes is one).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "svg": {
        "description": "The SVG file's text.",
        "type": "string"
      }
    },
    "required": [
      "svg",
      "elements"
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
