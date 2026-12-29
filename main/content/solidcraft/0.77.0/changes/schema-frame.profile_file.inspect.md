{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "frame.profile_file.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-frame.profile_file.inspect.html"
}

**Added** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.profile_file.inspect.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Parameters for `frame.profile_file.inspect`.",
    "properties": {
      "file_name": {
        "default": null,
        "description": "Optional display file name when supplying `text`.",
        "type": [
          "string",
          "null"
        ]
      },
      "format": {
        "default": null,
        "description": "Optional explicit file format (`\"dxf\"` or `\"solidcraft\"`).",
        "type": [
          "string",
          "null"
        ]
      },
      "layers": {
        "default": null,
        "description": "For DXF files: optional list of layer names to include when detecting enclosed areas.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "path": {
        "default": null,
        "description": "Path to a DXF or SolidCraft design/part file on disk. Give `path` or `text`.",
        "type": [
          "string",
          "null"
        ]
      },
      "text": {
        "default": null,
        "description": "Inline DXF or JSON design text. Give `text` or `path`.",
        "type": [
          "string",
          "null"
        ]
      },
      "units": {
        "default": null,
        "description": "For DXF files: unit mode (`\"file\"`, `\"mm\"`, `\"in\"`, or `\"cm\"`). Default: `\"file\"`.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "ProfileFileInspectParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "InspectedLayerInfo": {
        "description": "One DXF layer summary returned by `frame.profile_file.inspect`.",
        "properties": {
          "entities": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "type": "string"
          }
        },
        "required": [
          "name",
          "entities"
        ],
        "type": "object"
      },
      "InspectedRegionInfo": {
        "description": "One enclosed area returned by `frame.profile_file.inspect`.",
        "properties": {
          "area": {
            "format": "double",
            "type": "number"
          },
          "depth": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "height": {
            "format": "double",
            "type": "number"
          },
          "holes": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "max": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "min": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "width": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "index",
          "area",
          "width",
          "height",
          "min",
          "max",
          "holes",
          "depth"
        ],
        "type": "object"
      },
      "InspectedSketchInfo": {
        "description": "One sketch (or DXF Model Space) returned by `frame.profile_file.inspect`.",
        "properties": {
          "component": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "name": {
            "type": "string"
          },
          "regions": {
            "items": {
              "$ref": "#/$defs/InspectedRegionInfo"
            },
            "type": "array"
          }
        },
        "required": [
          "id",
          "name",
          "component",
          "regions"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Result of `frame.profile_file.inspect`.",
    "properties": {
      "detected_unit_mm": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "file_name": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "format": {
        "type": "string"
      },
      "layers": {
        "items": {
          "$ref": "#/$defs/InspectedLayerInfo"
        },
        "type": "array"
      },
      "sketches": {
        "items": {
          "$ref": "#/$defs/InspectedSketchInfo"
        },
        "type": "array"
      }
    },
    "required": [
      "file_name",
      "format",
      "layers",
      "sketches"
    ],
    "title": "ProfileFileInspectResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
