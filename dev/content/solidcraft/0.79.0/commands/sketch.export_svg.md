{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.export_svg",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.export_svg.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.export_svg.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.export_svg.json)

## Input JSON Schema

Save a sketch as an SVG drawing at its real size: to the file \`path\`, or, without it, as text in the reply. The file's \`width\` and \`height\` carry the unit and its \`viewBox\` is the same size without one, so it opens 1:1. Each closed profile is one closed path with its holes as further sub-paths; circles, arcs and lines stay what they are and other curves are written as line segments. Construction curves are left out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string \| null ` | No | The file to write. Default (also when blank): none, and the SVG text is returned. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch: its feature id or its name. Default: the one being edited. |  |
| ` units ` | ` string \| null ` | No | The drawing's unit (any case): \`mm\`, \`cm\`, or \`in\` or \`inch\`. Default: mm. | default: ` null ` |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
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
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.export\_svg\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | What the sketch holds that the file does not. |  |


### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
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
  ],
  "description": "What `sketch.export_svg` returns.",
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
  "title": "ExportSvgResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch?: id|name (default active); path?: file to write (else the SVG text is returned); units?: "mm" | "cm" | "in" | "inch" (default mm). The file's width and height carry the unit and its viewBox is the same size without one, so it opens 1:1; the Y axis points down as SVG has it, so the picture is the sketch as seen. Each closed profile is one closed path with its holes as sub-paths; circles, arcs and lines stay themselves and other curves are line segments; construction curves are left out
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "svg",
  "id": "sketch.export_svg",
  "label": "Save As SVG",
  "panel": "",
  "params": "sketch?: id|name (default active); path?: file to write (else the SVG text is returned); units?: \"mm\" | \"cm\" | \"in\" | \"inch\" (default mm). The file's width and height carry the unit and its viewBox is the same size without one, so it opens 1:1; the Y axis points down as SVG has it, so the picture is the sketch as seen. Each closed profile is one closed path with its holes as sub-paths; circles, arcs and lines stay themselves and other curves are line segments; construction curves are left out",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
