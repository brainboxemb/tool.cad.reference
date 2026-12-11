{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.template.import — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.template.import.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.template.import.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Make a drawing template from another program's sheet format, saved as SVG.",
    "properties": {
      "dry_run": {
        "default": false,
        "description": "Answer what the template would hold without writing it.",
        "type": "boolean"
      },
      "file": {
        "description": "The SVG file to read, at most 4096 bytes long.",
        "type": "string"
      },
      "path": {
        "default": null,
        "description": "The .scdwg template file to write (none with `dry_run`). A .json name, as templates had,\ngets the .scdwg file beside it with the same name.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "file"
    ],
    "title": "ImportParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ImportedField": {
        "description": "A text the file marks as a field.",
        "properties": {
          "cell": {
            "description": "The built-in title block cell it reads the same as; none when it reads a property or keeps its text.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "property": {
            "description": "The drawing property it reads, which starts as `text`; none when it reads as a cell does\nor keeps its text.",
            "type": [
              "string",
              "null"
            ]
          },
          "text": {
            "description": "The text the file shows for it.",
            "type": "string"
          }
        },
        "required": [
          "name",
          "text"
        ],
        "type": "object"
      },
      "ImportedSheet": {
        "description": "The paper an imported sheet takes.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "orientation": {
            "description": "`landscape` or `portrait`.",
            "type": "string"
          },
          "size_mm": {
            "description": "Its width and height as it lies, in millimetres.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "standard": {
            "description": "The standard size it matches within 2 mm, such as `a3`; none for a size of its own.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "size_mm",
          "orientation"
        ],
        "type": "object"
      },
      "SkippedCount": {
        "description": "A kind of thing and how many there were.",
        "properties": {
          "count": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kind": {
            "type": "string"
          }
        },
        "required": [
          "kind",
          "count"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.template.import` returns.",
    "properties": {
      "curves": {
        "description": "How many curves the sketch of its sheet format has.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "dry_run": {
        "type": "boolean"
      },
      "fields": {
        "description": "The texts the file marks as fields, and what each one reads.",
        "items": {
          "$ref": "#/$defs/ImportedField"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "description": "The file written; none for a dry run.",
        "type": [
          "string",
          "null"
        ]
      },
      "renamed_from": {
        "description": "The .json path asked for, when the .scdwg file went beside it instead.",
        "type": [
          "string",
          "null"
        ]
      },
      "sheet": {
        "$ref": "#/$defs/ImportedSheet",
        "description": "The paper the template's sheet takes."
      },
      "skipped": {
        "description": "What the file holds that the template leaves out, by kind and count.",
        "items": {
          "$ref": "#/$defs/SkippedCount"
        },
        "type": "array"
      },
      "texts": {
        "description": "How many notes its sheet format has, its fields among them.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "sheet",
      "curves",
      "texts",
      "fields",
      "dry_run"
    ],
    "title": "ImportResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
