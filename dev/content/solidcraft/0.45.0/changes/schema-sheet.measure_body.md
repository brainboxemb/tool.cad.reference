{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sheet.measure_body — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sheet.measure_body.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/sheet.measure_body.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FaceRef": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "properties": {
              "point": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          },
          {
            "maxLength": 512,
            "minLength": 1,
            "type": "string"
          }
        ],
        "description": "A face: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or its name as model.faces lists it (at most 512 bytes of UTF-8)."
      },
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
    "description": "Measure a body as sheet metal (#6748), as Recognize reads it. Reads only.",
    "properties": {
      "body": {
        "description": "The body to measure.",
        "type": "string"
      },
      "face": {
        "anyOf": [
          {
            "$ref": "#/$defs/FaceRef"
          },
          {
            "type": "null"
          }
        ],
        "description": "A face whose side is the sheet's surface. Default: the body's largest face's side."
      }
    },
    "required": [
      "body"
    ],
    "title": "MeasureBodyParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A body measured as sheet metal (#6748): its own thickness, the inside radius of each bend\nmodelled with its radius, and a point on a face of its surface side.",
    "properties": {
      "bend_radii_mm": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "surface": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "thickness_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "thickness_mm",
      "bend_radii_mm",
      "surface"
    ],
    "title": "SheetBodyMeasure",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
