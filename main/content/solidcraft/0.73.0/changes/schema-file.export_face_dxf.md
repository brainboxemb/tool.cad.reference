{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.export_face_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-file.export_face_dxf.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/file.export_face_dxf.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Point3": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "y": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "z": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              }
            },
            "required": [
              "x",
              "y",
              "z"
            ],
            "type": "object"
          }
        ],
        "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Save one flat face of a solid body as a 2D DXF drawing at its real size, in mm: to the file\n`path`, or, without it, as text in the reply. The drawing has the face's outline and its holes,\nseen from outside the body, with lines, arcs, circles, ellipses and splines written as\nthemselves. Its 0,0 is the model origin seen square to the face. The design is not changed.",
    "properties": {
      "body": {
        "description": "The body, by name. Solid bodies only.",
        "type": "string"
      },
      "path": {
        "default": null,
        "description": "The file to write. Default (also when blank): none, and the DXF text is returned.",
        "type": [
          "string",
          "null"
        ]
      },
      "point": {
        "$ref": "#/$defs/Point3",
        "description": "A point on the flat face to export, in mm."
      }
    },
    "required": [
      "body",
      "point"
    ],
    "title": "ExportFaceDxfParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "anyOf": [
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
    ],
    "description": "What `sketch.export_dxf` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "warnings": {
        "description": "What the sketch holds that the file does not.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "title": "ExportDxfResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
