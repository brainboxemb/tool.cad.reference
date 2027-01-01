{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.curvature_comb",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.curvature_comb.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.curvature_comb.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.curvature_comb.json)

## Input JSON Schema

Curvature combs: teeth along each curve, edge or face isocurve, each as long as the curvature there times \`scale\`, standing out on the convex side. Give \`curves\`, \`edges\` or \`faces\`, or more than one.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` boolean \| null ` | No | Keep the combs shown and add these, every comb again at one scale. With nothing picked it draws those shown again with this call's options. Saved picks that cannot be drawn are reported in \`missing\`. | default: ` null ` |
| ` clear ` | ` boolean \| null ` | No | Turn the analysis off. | default: ` null ` |
| ` count ` | ` number \| null ` | No | With \`faces\`: how many isoparametric curves each way (default 4; 1 to 50). | default: ` null `; exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` curves ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Sketch curve ids, flat or 3D (the first 1000 are used). |  |
| ` density ` | ` number \| null ` | No | Teeth per curve (default 40; 2 to 2000). | default: ` null `; exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` edges ` | ` array \| null ` | No |  | minItems: ` 0 ` |
| ` faces ` | ` array ` of ([` Point3 `](#input-json-schema-type-point3)) | No |  | minItems: ` 1 ` |
| ` length ` | ` number \| null ` | No | A multiplier on the automatic scale (default 1; 0.01 to 100). Ignored with \`scale\`. | default: ` null `; minimum: ` 0.01 `; maximum: ` 100 ` |
| ` scale ` | ` number \| null ` | No | Tooth length per unit of curvature (mm²). Default, or when not above 0: the longest tooth is a fifth of the size of everything combed. | default: ` null `; exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) \| ` null ` | No | The sketch the curves are in (default: the one being edited). Read only with \`curves\`. |  |


### Structure: ` curves `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` edges `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

### Structure: ` faces `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchRef `](#input-json-schema-type-sketchref)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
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
    },
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Curvature combs: teeth along each curve, edge or face isocurve, each as long as the curvature\nthere times `scale`, standing out on the convex side. Give `curves`, `edges` or `faces`, or\nmore than one.",
  "properties": {
    "add": {
      "default": null,
      "description": "Keep the combs shown and add these, every comb again at one scale. With nothing picked it\ndraws those shown again with this call's options. Saved picks that cannot be drawn are\nreported in `missing`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "clear": {
      "default": null,
      "description": "Turn the analysis off.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "count": {
      "default": null,
      "description": "With `faces`: how many isoparametric curves each way (default 4; 1 to 50).",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": [
        "number",
        "null"
      ]
    },
    "curves": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Sketch curve ids, flat or 3D (the first 1000 are used)."
    },
    "density": {
      "default": null,
      "description": "Teeth per curve (default 40; 2 to 2000).",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": [
        "number",
        "null"
      ]
    },
    "edges": {
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "minItems": 0,
      "type": [
        "array",
        "null"
      ]
    },
    "faces": {
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "minItems": 1,
      "type": "array"
    },
    "length": {
      "default": null,
      "description": "A multiplier on the automatic scale (default 1; 0.01 to 100). Ignored with `scale`.",
      "maximum": 100,
      "minimum": 0.01,
      "type": [
        "number",
        "null"
      ]
    },
    "scale": {
      "default": null,
      "description": "Tooth length per unit of curvature (mm²). Default, or when not above 0: the longest tooth\nis a fifth of the size of everything combed.",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": [
        "number",
        "null"
      ]
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch the curves are in (default: the one being edited). Read only with `curves`."
    }
  },
  "title": "CurvatureCombParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.curvature\_comb\` returns: the combs, or the analysis turned off.

- ` anyOf 1 ` — [` CurvatureCombs `](#output-json-schema-type-curvaturecombs)
- ` anyOf 2 ` — [` AnalysisCleared `](#output-json-schema-type-analysiscleared)

### Referenced types

#### Output JSON Schema type AnalysisCleared

` object `

What a view analysis's \`clear\` returns.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` analysis ` | ` string ` | Yes | The analysis turned off. |  |
| ` cleared ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type Comb

` object `

One curvature comb.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | What it combs: a sketch curve's id, \`edge@x,y,z\` or \`face@x,y,z#k\` (the point given, and the face's isocurve). |  |
| ` envelope ` | ` array ` of (` array ` of (` number `)) | Yes | The teeth's tips, in order. |  |
| ` max_curvature ` | ` number ` | Yes | The largest curvature along it (1/mm). | format: ` "double" ` |
| ` min_radius ` | ` number \| null ` | Yes | Its smallest radius of curvature (mm); \`null\` when it is straight. | format: ` "double" ` |
| ` teeth ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Each tooth, from the curve out to its tip. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CurvatureCombs

` object `

The combs \`inspect.curvature\_comb\` shows.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` combs ` | ` array ` of ([` Comb `](#output-json-schema-type-comb)) | Yes | One comb per curve, edge and face isocurve (those shown, with \`add\`). |  |
| ` scale ` | ` number ` | Yes | The tooth length per unit of curvature used for every comb (mm²). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joins ` | ` array ` of ([` CurveJoin `](#output-json-schema-type-curvejoin)) | No | Where two of the curves and edges meet end to end. Omitted when none do. |  |
| ` missing ` | ` array ` of (` string `) | No | With \`add\`, English messages naming each missing saved pick and why it could not be drawn. Omitted when empty. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type CurveJoin

` object `

Where an end of one curve or edge meets an end of another, within 0.001 mm. A reply lists the first 1000.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_deg ` | ` number ` | Yes | How far the second turns from the first running on (degrees, 0 to 180); 0 is tangent. | format: ` "double" ` |
| ` at ` | ` array ` of (` number `) | Yes | The first one's end. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` curvature_jump_per_mm ` | ` number ` | Yes | The length of the difference between their curvature vectors there (1/mm); 0 at a tangent join is curvature-continuous (G2). | format: ` "double" ` |
| ` curves ` | ` array ` of (` string `) | Yes | The two, named as in the reply's list. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "AnalysisCleared": {
      "description": "What a view analysis's `clear` returns.",
      "properties": {
        "analysis": {
          "description": "The analysis turned off.",
          "type": "string"
        },
        "cleared": {
          "type": "boolean"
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
        }
      },
      "required": [
        "analysis",
        "cleared"
      ],
      "type": "object"
    },
    "Comb": {
      "description": "One curvature comb.",
      "properties": {
        "curve": {
          "description": "What it combs: a sketch curve's id, `edge@x,y,z` or `face@x,y,z#k` (the point given, and\nthe face's isocurve).",
          "type": "string"
        },
        "envelope": {
          "description": "The teeth's tips, in order.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_curvature": {
          "description": "The largest curvature along it (1/mm).",
          "format": "double",
          "type": "number"
        },
        "min_radius": {
          "description": "Its smallest radius of curvature (mm); `null` when it is straight.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "teeth": {
          "description": "Each tooth, from the curve out to its tip.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "type": "array"
        }
      },
      "required": [
        "curve",
        "teeth",
        "envelope",
        "max_curvature",
        "min_radius"
      ],
      "type": "object"
    },
    "CurvatureCombs": {
      "description": "The combs `inspect.curvature_comb` shows.",
      "properties": {
        "combs": {
          "description": "One comb per curve, edge and face isocurve (those shown, with `add`).",
          "items": {
            "$ref": "#/$defs/Comb"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joins": {
          "description": "Where two of the curves and edges meet end to end. Omitted when none do.",
          "items": {
            "$ref": "#/$defs/CurveJoin"
          },
          "type": "array"
        },
        "missing": {
          "description": "With `add`, English messages naming each missing saved pick and why it could not be drawn.\nOmitted when empty.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "scale": {
          "description": "The tooth length per unit of curvature used for every comb (mm²).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "combs",
        "scale"
      ],
      "type": "object"
    },
    "CurveJoin": {
      "description": "Where an end of one curve or edge meets an end of another, within 0.001 mm. A reply lists the\nfirst 1000.",
      "properties": {
        "angle_deg": {
          "description": "How far the second turns from the first running on (degrees, 0 to 180); 0 is tangent.",
          "format": "double",
          "type": "number"
        },
        "at": {
          "description": "The first one's end.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "curvature_jump_per_mm": {
          "description": "The length of the difference between their curvature vectors there (1/mm); 0 at a tangent\njoin is curvature-continuous (G2).",
          "format": "double",
          "type": "number"
        },
        "curves": {
          "description": "The two, named as in the reply's list.",
          "items": {
            "type": "string"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "curves",
        "at",
        "angle_deg",
        "curvature_jump_per_mm"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/CurvatureCombs"
    },
    {
      "$ref": "#/$defs/AnalysisCleared"
    }
  ],
  "description": "What `inspect.curvature_comb` returns: the combs, or the analysis turned off.",
  "title": "CurvatureCombReply"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curves?: [sketch curve ids, flat or 3D] (sketch?: id|name, default active) | edges?: [[x,y,z] points on body edges: the edge whose exact curve passes nearest] | faces?: [[x,y,z] points on faces] with count?: isoparametric curves each way (default 4; combs along the face's iso grid); density?: teeth per curve, 2…2000 (default 40; on an edge or an iso curve exactly that many, evenly spaced along its parameter); scale?: comb length per unit curvature (default auto: the longest tooth a fifth of the combs' size); length?: a multiplier on the automatic scale, 0.01…100 (default 1; ignored with `scale`); add?: true keeps the combs shown and adds these, every comb again at one scale (with nothing picked it draws those shown again with this call's options, or turns the analysis on with none); clear?: true turns the analysis off. Every comb of a call shares one scale, so tooth lengths compare across curves; the viewport draws them. The curvature is exact: from each sketch curve (3D ones drawn or linked), edge curve (line, circle, ellipse, B-spline, NURBS, intersection curve) or face surface's own derivatives, never from the display mesh; a face's teeth are the surface's normal curvature along each iso curve, along the surface normal. → combs: [{curve, teeth: [[foot, tip]], envelope: [tip], max_curvature, min_radius}] (those shown, with `add`), scale, joins?: [{curves: [a, b], at, angle_deg, curvature_jump_per_mm}] (where two of the curves and edges meet end to end: 0 degrees is tangent, no jump as well is curvature-continuous; omitted when none meet), missing?: [English messages naming each missing saved pick and why it could not be drawn] (with `add`, omitted when empty)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "curvature_comb",
  "id": "inspect.curvature_comb",
  "label": "Curvature Comb Analysis",
  "panel": "INSPECT",
  "params": "curves?: [sketch curve ids, flat or 3D] (sketch?: id|name, default active) | edges?: [[x,y,z] points on body edges: the edge whose exact curve passes nearest] | faces?: [[x,y,z] points on faces] with count?: isoparametric curves each way (default 4; combs along the face's iso grid); density?: teeth per curve, 2…2000 (default 40; on an edge or an iso curve exactly that many, evenly spaced along its parameter); scale?: comb length per unit curvature (default auto: the longest tooth a fifth of the combs' size); length?: a multiplier on the automatic scale, 0.01…100 (default 1; ignored with `scale`); add?: true keeps the combs shown and adds these, every comb again at one scale (with nothing picked it draws those shown again with this call's options, or turns the analysis on with none); clear?: true turns the analysis off. Every comb of a call shares one scale, so tooth lengths compare across curves; the viewport draws them. The curvature is exact: from each sketch curve (3D ones drawn or linked), edge curve (line, circle, ellipse, B-spline, NURBS, intersection curve) or face surface's own derivatives, never from the display mesh; a face's teeth are the surface's normal curvature along each iso curve, along the surface normal. → combs: [{curve, teeth: [[foot, tip]], envelope: [tip], max_curvature, min_radius}] (those shown, with `add`), scale, joins?: [{curves: [a, b], at, angle_deg, curvature_jump_per_mm}] (where two of the curves and edges meet end to end: 0 degrees is tangent, no jump as well is curvature-continuous; omitted when none meet), missing?: [English messages naming each missing saved pick and why it could not be drawn] (with `add`, omitted when empty)",
  "ribbon": [
    {
      "group": "Surface Quality",
      "in_menu": false,
      "label": "Curv. Comb",
      "tab": "Inspect"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified, output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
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
