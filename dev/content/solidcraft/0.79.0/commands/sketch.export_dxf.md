{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.export_dxf",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.export_dxf.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.export_dxf.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.export_dxf.json)

## Input JSON Schema

Save a sketch's curves as an ASCII DXF: to the file \`path\`, or, without it, as text in the reply. Construction curves are left out; without \`curves\`, splines and other curves are written as line segments.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | [` DxfCurves `](#input-json-schema-type-dxfcurves) \| ` null ` | No | As the flat pattern's DXF. exact: an ellipse as ELLIPSE, splines and the other curves as SPLINE (an AutoCAD 2000 file). arcs: tangent arcs and lines within 0.001 mm, for machines that read only those. Default: splines and other curves as line segments. |  |
| ` join ` | ` boolean \| null ` | No | \`true\` writes closed loops as LWPOLYLINE with arc bulges. Default: false (LINE and ARC). | default: ` null ` |
| ` layer ` | ` string \| null ` | No | The layer of the profiles (blank: the default). Default: \`0\`. | default: ` null ` |
| ` layers ` | ` string \| null ` | No | \`single\` (any case, the default): everything on \`layer\`; \`roles\`: outer loops on \`OUTLINE\` and holes on \`CUT\`. | default: ` null ` |
| ` path ` | ` string \| null ` | No | The file to write. Default (also when blank): none, and the DXF text is returned. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch: its feature id or its name. Default: the one being edited. |  |
| ` units ` | ` string \| null ` | No | The drawing's units (any case): \`design\` (the design's length unit), \`mm\`, \`in\` or \`inch\`, \`cm\`, \`m\` or \`ft\`. Default: mm. | default: ` null ` |


### Structure: ` curves `

- ` anyOf 1 ` — [` DxfCurves `](#input-json-schema-type-dxfcurves)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DxfCurves

` string `

exact or arcs, in any case. pattern: ` "^([Ee][Xx][Aa][Cc][Tt]\|[Aa][Rr][Cc][Ss])$" `


#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DxfCurves": {
      "description": "exact or arcs, in any case.",
      "pattern": "^([Ee][Xx][Aa][Cc][Tt]|[Aa][Rr][Cc][Ss])$",
      "type": "string"
    },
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
  "description": "Save a sketch's curves as an ASCII DXF: to the file `path`, or, without it, as text in the\nreply. Construction curves are left out; without `curves`, splines and other curves are\nwritten as line segments.",
  "properties": {
    "curves": {
      "anyOf": [
        {
          "$ref": "#/$defs/DxfCurves"
        },
        {
          "type": "null"
        }
      ],
      "description": "As the flat pattern's DXF. exact: an ellipse as ELLIPSE, splines and the other curves as\nSPLINE (an AutoCAD 2000 file). arcs: tangent arcs and lines within 0.001 mm, for machines\nthat read only those. Default: splines and other curves as line segments."
    },
    "join": {
      "default": null,
      "description": "`true` writes closed loops as LWPOLYLINE with arc bulges. Default: false (LINE and ARC).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "layer": {
      "default": null,
      "description": "The layer of the profiles (blank: the default). Default: `0`.",
      "type": [
        "string",
        "null"
      ]
    },
    "layers": {
      "default": null,
      "description": "`single` (any case, the default): everything on `layer`; `roles`: outer loops on\n`OUTLINE` and holes on `CUT`.",
      "type": [
        "string",
        "null"
      ]
    },
    "path": {
      "default": null,
      "description": "The file to write. Default (also when blank): none, and the DXF text is returned.",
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
      "description": "The drawing's units (any case): `design` (the design's length unit), `mm`, `in` or\n`inch`, `cm`, `m` or `ft`. Default: mm.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "ExportDxfParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.export\_dxf\` returns.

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
  ],
  "description": "What `sketch.export_dxf` returns.",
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
  "title": "ExportDxfResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch?: id|name (default active); path?: file to write (else the DXF text is returned); units?: "design" | "in" | "inch" | "mm" | "cm" | "m" | "ft" (default mm); layer?: profile layer name (default "0"); layers?: "single" | "roles" (default "single": all on `layer`; "roles": outer on "OUTLINE", holes on "CUT"); join?: bool (default false: R12 LINE/ARC; true: closed loops as LWPOLYLINE with arc bulges). Construction curves are left out; with a path, a sketch with nothing else to write is refused
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sketch_dxf",
  "id": "sketch.export_dxf",
  "label": "Save As DXF",
  "panel": "",
  "params": "sketch?: id|name (default active); path?: file to write (else the DXF text is returned); units?: \"design\" | \"in\" | \"inch\" | \"mm\" | \"cm\" | \"m\" | \"ft\" (default mm); layer?: profile layer name (default \"0\"); layers?: \"single\" | \"roles\" (default \"single\": all on `layer`; \"roles\": outer on \"OUTLINE\", holes on \"CUT\"); join?: bool (default false: R12 LINE/ARC; true: closed loops as LWPOLYLINE with arc bulges). Construction curves are left out; with a path, a sketch with nothing else to write is refused",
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
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
