{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.zebra",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.zebra.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.zebra.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.zebra.json)

Zebra Analysis

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clear ` | ` boolean \| null ` | No |  |  |
| ` light ` | [` ZebraLight `](#input-json-schema-type-zebralight) \| ` null ` | No | The light, for \`pattern: isophote\` only. Default +Z. | default: ` null ` |
| ` pattern ` | [` ZebraPattern `](#input-json-schema-type-zebrapattern) \| ` null ` | No | What the stripes follow. Default \`reflection\`. |  |
| ` stripes ` | ` number \| null ` | No | Stripe frequency across the view, including fractional values. Default 12; 1…200. Isophotes: from facing the light to facing away from it. | minimum: ` 1.0 `; maximum: ` 200.0 `; format: ` "double" ` |


### Structure: ` light `

- ` anyOf 1 ` — [` ZebraLight `](#input-json-schema-type-zebralight)
- ` anyOf 2 ` — ` null `

### Structure: ` pattern `

- ` anyOf 1 ` — [` ZebraPattern `](#input-json-schema-type-zebrapattern)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AxisDir

` string ` \| [` Direction3 `](#input-json-schema-type-direction3)

An axis: X, Y or Z (any case), or a direction \[x, y, z\] that isn't zero.

- ` anyOf 1 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 2 ` — [` Direction3 `](#input-json-schema-type-direction3)

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type ZebraLight

` object `

The light of Zebra's isophotes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | [` AxisDir `](#input-json-schema-type-axisdir) | Yes | The way to the light: X, Y, Z or a nonzero direction. A reply gives it normalised. |  |


#### Input JSON Schema type ZebraPattern

` "reflection" ` \| ` "isophote" `

What Zebra's stripes follow.

- ` oneOf 1 ` — ` "reflection" `: Light bars reflected to the viewer: the stripes move over the model as the view turns.
- ` oneOf 2 ` — ` "isophote" `: Equal angles between the surface and the \`light\`: the stripes stay where they are on the model as the view turns.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AxisDir": {
      "anyOf": [
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "$ref": "#/$defs/Direction3"
        }
      ],
      "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero."
    },
    "Direction3": {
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    },
    "ZebraLight": {
      "additionalProperties": false,
      "description": "The light of Zebra's isophotes.",
      "properties": {
        "direction": {
          "$ref": "#/$defs/AxisDir",
          "description": "The way to the light: X, Y, Z or a nonzero direction. A reply gives it normalised."
        }
      },
      "required": [
        "direction"
      ],
      "type": "object"
    },
    "ZebraPattern": {
      "description": "What Zebra's stripes follow.",
      "oneOf": [
        {
          "const": "reflection",
          "description": "Light bars reflected to the viewer: the stripes move over the model as the view turns.",
          "type": "string"
        },
        {
          "const": "isophote",
          "description": "Equal angles between the surface and the `light`: the stripes stay where they are on the\nmodel as the view turns.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "clear": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "light": {
      "anyOf": [
        {
          "$ref": "#/$defs/ZebraLight"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "The light, for `pattern: isophote` only. Default +Z."
    },
    "pattern": {
      "anyOf": [
        {
          "$ref": "#/$defs/ZebraPattern"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the stripes follow. Default `reflection`."
    },
    "stripes": {
      "description": "Stripe frequency across the view, including fractional values. Default 12; 1…200.\nIsophotes: from facing the light to facing away from it.",
      "format": "double",
      "maximum": 200.0,
      "minimum": 1.0,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "ZebraParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` analysis ` | [` Analysis `](#output-json-schema-type-analysis) \| ` null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` analysis `

- ` anyOf 1 ` — [` Analysis `](#output-json-schema-type-analysis)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Analysis

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` light ` — [` ZebraLight `](#output-json-schema-type-zebralight) \| ` null `
        - ` anyOf 1 ` — [` ZebraLight `](#output-json-schema-type-zebralight)
        - ` anyOf 2 ` — ` null `
    - ` pattern ` — [` ZebraPattern `](#output-json-schema-type-zebrapattern): Left out for the reflection.
    - ` stripes ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "zebra" ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` angle ` — ` number ` (required in this object): format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` pull ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` type ` — ` "draft" ` (required in this object)
- ` oneOf 3 ` — ` object `
    - ` angle ` — ` number ` (required in this object): format: ` "double" `
    - ` angle_tolerance_deg ` — ` number ` (required in this object): format: ` "double" `
    - ` direction ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "overhang" ` (required in this object)
- ` oneOf 4 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` radius ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "curvature" ` (required in this object)
- ` oneOf 5 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "environment" ` (required in this object)
- ` oneOf 6 ` — ` object `
    - ` dir ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "access" ` (required in this object)
- ` oneOf 7 ` — ` object `: The thinnest and thickest wall wanted (mm), measurement method, focus mode and sharp-edge margin (mm).
    - ` edge_margin ` — ` number ` (required in this object): format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` focus ` — ` boolean ` (required in this object)
    - ` max ` — ` number \| null ` (required in this object): format: ` "double" `
    - ` method ` — [` ThicknessMethod `](#output-json-schema-type-thicknessmethod) (required in this object)
    - ` min ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "thickness" ` (required in this object)

#### Output JSON Schema type AxisDir

` string ` \| [` Direction3 `](#output-json-schema-type-direction3)

An axis: X, Y or Z (any case), or a direction \[x, y, z\] that isn't zero.

- ` anyOf 1 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 2 ` — [` Direction3 `](#output-json-schema-type-direction3)

#### Output JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Output JSON Schema type ThicknessMethod

` "ray" ` \| ` "ball" `

How Thickness Analysis measures wall thickness behind each face point.

- ` oneOf 1 ` — ` "ray" `: Ray along the face's inward normal to the opposite face (default).
- ` oneOf 2 ` — ` "ball" `: Diameter of the largest inscribed sphere touching the face at the point (shrinking ball).

#### Output JSON Schema type ZebraLight

` object `

The light of Zebra's isophotes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | [` AxisDir `](#output-json-schema-type-axisdir) | Yes | The way to the light: X, Y, Z or a nonzero direction. A reply gives it normalised. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ZebraPattern

` "reflection" ` \| ` "isophote" `

What Zebra's stripes follow.

- ` oneOf 1 ` — ` "reflection" `: Light bars reflected to the viewer: the stripes move over the model as the view turns.
- ` oneOf 2 ` — ` "isophote" `: Equal angles between the surface and the \`light\`: the stripes stay where they are on the model as the view turns.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "Analysis": {
      "oneOf": [
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "light": {
              "anyOf": [
                {
                  "$ref": "#/$defs/ZebraLight"
                },
                {
                  "type": "null"
                }
              ]
            },
            "pattern": {
              "$ref": "#/$defs/ZebraPattern",
              "description": "Left out for the reflection."
            },
            "stripes": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "zebra",
              "type": "string"
            }
          },
          "required": [
            "type",
            "stripes"
          ],
          "type": "object"
        },
        {
          "properties": {
            "angle": {
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "pull": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": {
              "const": "draft",
              "type": "string"
            }
          },
          "required": [
            "type",
            "pull",
            "angle"
          ],
          "type": "object"
        },
        {
          "properties": {
            "angle": {
              "format": "double",
              "type": "number"
            },
            "angle_tolerance_deg": {
              "format": "double",
              "type": "number"
            },
            "direction": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "overhang",
              "type": "string"
            }
          },
          "required": [
            "type",
            "direction",
            "angle",
            "angle_tolerance_deg"
          ],
          "type": "object"
        },
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "radius": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "curvature",
              "type": "string"
            }
          },
          "required": [
            "type",
            "radius"
          ],
          "type": "object"
        },
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "environment",
              "type": "string"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "properties": {
            "dir": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "access",
              "type": "string"
            }
          },
          "required": [
            "type",
            "dir"
          ],
          "type": "object"
        },
        {
          "description": "The thinnest and thickest wall wanted (mm), measurement method, focus mode and sharp-edge\nmargin (mm).",
          "properties": {
            "edge_margin": {
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "focus": {
              "type": "boolean"
            },
            "max": {
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "method": {
              "$ref": "#/$defs/ThicknessMethod"
            },
            "min": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "thickness",
              "type": "string"
            }
          },
          "required": [
            "type",
            "min",
            "max",
            "method",
            "focus",
            "edge_margin"
          ],
          "type": "object"
        }
      ]
    },
    "AxisDir": {
      "anyOf": [
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "$ref": "#/$defs/Direction3"
        }
      ],
      "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero."
    },
    "Direction3": {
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
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    },
    "ThicknessMethod": {
      "description": "How Thickness Analysis measures wall thickness behind each face point.",
      "oneOf": [
        {
          "const": "ray",
          "description": "Ray along the face's inward normal to the opposite face (default).",
          "type": "string"
        },
        {
          "const": "ball",
          "description": "Diameter of the largest inscribed sphere touching the face at the point (shrinking ball).",
          "type": "string"
        }
      ]
    },
    "ZebraLight": {
      "additionalProperties": false,
      "description": "The light of Zebra's isophotes.",
      "properties": {
        "direction": {
          "$ref": "#/$defs/AxisDir",
          "description": "The way to the light: X, Y, Z or a nonzero direction. A reply gives it normalised."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "direction"
      ],
      "type": "object"
    },
    "ZebraPattern": {
      "description": "What Zebra's stripes follow.",
      "oneOf": [
        {
          "const": "reflection",
          "description": "Light bars reflected to the viewer: the stripes move over the model as the view turns.",
          "type": "string"
        },
        {
          "const": "isophote",
          "description": "Equal angles between the surface and the `light`: the stripes stay where they are on the\nmodel as the view turns.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "analysis": {
      "anyOf": [
        {
          "$ref": "#/$defs/Analysis"
        },
        {
          "type": "null"
        }
      ]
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
    }
  },
  "required": [
    "analysis"
  ],
  "title": "AnalysisResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
stripes?: number across the view (default 12); pattern?: reflection (default: light bars mirrored to the viewer, so the stripes move over the model as the view turns) or isophote (bands of equal angle to the light, which stay where they are on the model); light?: {direction: X, Y, Z or [x,y,z]} for isophote only (default +Z); clear?: true turns the analysis off
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "zebra",
  "id": "inspect.zebra",
  "label": "Zebra Analysis",
  "panel": "INSPECT",
  "params": "stripes?: number across the view (default 12); pattern?: reflection (default: light bars mirrored to the viewer, so the stripes move over the model as the view turns) or isophote (bands of equal angle to the light, which stay where they are on the model); light?: {direction: X, Y, Z or [x,y,z]} for isophote only (default +Z); clear?: true turns the analysis off",
  "ribbon": [
    {
      "group": "Surface Quality",
      "in_menu": false,
      "label": "Zebra",
      "tab": "Inspect"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": false,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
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
