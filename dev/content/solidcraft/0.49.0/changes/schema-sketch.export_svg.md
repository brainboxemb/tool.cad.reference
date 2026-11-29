{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "sketch.export_svg — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-sketch.export_svg.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.export_svg.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "SketchTarget": {
        "anyOf": [
          {
            "minimum": 0,
            "type": "integer"
          },
          {
            "type": "string"
          }
        ],
        "description": "The sketch: its feature id or its name (default: the one being edited)."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Save a sketch as an SVG drawing at its real size: to the file `path`, or, without it, as text in\nthe reply. The file's `width` and `height` carry the unit and its `viewBox` is the same size\nwithout one, so it opens 1:1. Each closed profile is one closed path with its holes as further\nsub-paths; circles, arcs and lines stay what they are and other curves are written as line\nsegments. Construction curves are left out.",
    "properties": {
      "path": {
        "default": null,
        "description": "The file to write. Default (also when blank): none, and the SVG text is returned.",
        "type": [
          "string",
          "null"
        ]
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchTarget"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch: its feature id or its name. Default: the one being edited."
      },
      "units": {
        "default": null,
        "description": "The drawing's unit (any case): `mm`, `cm`, or `in` or `inch`. Default: mm.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "ExportSvgParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "anyOf": [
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
    ],
    "description": "What `sketch.export_svg` returns.",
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
      }
    },
    "title": "ExportSvgResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
