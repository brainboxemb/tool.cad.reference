{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "inspect.thickness",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/inspect.thickness.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/inspect.thickness.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/inspect.thickness.json)

Thickness Analysis

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clear ` | ` boolean \| null ` | No |  |  |
| ` max ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thickest wall wanted: a number in the design's length unit, or an expression. More than \`min\` and less than 1e6 mm. Default none. |  |
| ` min ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thinnest wall wanted: a number in the design's length unit, or an expression. More than 0 and less than 1e6 mm. Default 1 mm. |  |


### Structure: ` max `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` min `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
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
    "max": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The thickest wall wanted: a number in the design's length unit, or an expression. More than\n`min` and less than 1e6 mm. Default none."
    },
    "min": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The thinnest wall wanted: a number in the design's length unit, or an expression. More\nthan 0 and less than 1e6 mm. Default 1 mm."
    }
  },
  "title": "ThicknessParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.thickness\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` analysis ` | [` Analysis `](#output-json-schema-type-analysis) \| ` null ` | Yes |  |  |
| ` bodies ` | ` array ` of ([` BodyThickness `](#output-json-schema-type-bodythickness)) | No | Each shown body, as measured. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` left_out ` | ` array ` of (` string `) | No | The shown bodies past the 64 one call measures, by name: not in \`bodies\` or \`thinnest\` (the viewport still shades them). |  |
| ` measuring ` | ` array ` of (` string `) | No | In the desktop app, the shown bodies still being measured beside the window, by name: not in \`bodies\` or \`thinnest\` yet. The view colours each as it is done; run the command again for their numbers. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` thinnest ` | [` BodyPlace `](#output-json-schema-type-bodyplace) \| ` null ` | No | The thinnest place of all the bodies measured. |  |


### Structure: ` analysis `

- ` anyOf 1 ` — [` Analysis `](#output-json-schema-type-analysis)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` Array item ` — [` BodyThickness `](#output-json-schema-type-bodythickness)

### Structure: ` left_out `

- ` Array item ` — ` string `

### Structure: ` measuring `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` thinnest `

- ` anyOf 1 ` — [` BodyPlace `](#output-json-schema-type-bodyplace)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type Analysis

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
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
- ` oneOf 7 ` — ` object `: The thinnest and thickest wall wanted (mm), as given.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` max ` — ` number \| null ` (required in this object): format: ` "double" `
    - ` min ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "thickness" ` (required in this object)

#### Output JSON Schema type BodyPlace

` object `

The thinnest place of every body measured.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` face ` | ` integer ` | Yes | The body face the point is on. | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | ` array ` of (` number `) | Yes | The point on the body's surface, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` thickness ` | ` number ` | Yes | The thickness there (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BodyThickness

` object `

What a Thickness analysis measured on one body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` below_min ` | ` integer ` | Yes | How many of the points measured are thinner than \`min\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` body ` | ` string ` | Yes |  |  |
| ` measured ` | ` integer ` | Yes | Points measured: positions of the body's display mesh, spread over every face. | minimum: ` 0 `; format: ` "uint" ` |
| ` thickest ` | [` ThicknessPlace `](#output-json-schema-type-thicknessplace) \| ` null ` | Yes | The thickest of the points measured. |  |
| ` thinnest ` | [` ThicknessPlace `](#output-json-schema-type-thicknessplace) \| ` null ` | Yes | The thinnest of the points measured. |  |
| ` unmeasured ` | ` integer ` | Yes | Points that could not be measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` above_max ` | ` integer \| null ` | No | How many of the points measured are thicker than \`max\`, when there is one. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` not_measured ` | ` string \| null ` | No | Why some points were not measured, when it is not for want of a normal or a hit: the analysis's work for the body was spent (a large or blended body), or it was stopped. |  |
| ` skipped ` | ` string \| null ` | No | Why nothing was measured on the body, if nothing was (a surface body, a mesh body, too many points). |  |


#### Output JSON Schema type ThicknessPlace

` object `

A point a Thickness analysis measured at.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | ` integer ` | Yes | The body face the point is on. | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | ` array ` of (` number `) | Yes | The point on the body's surface, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` thickness ` | ` number ` | Yes | The thickness there (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
          "description": "The thinnest and thickest wall wanted (mm), as given.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "max": {
              "format": "double",
              "type": [
                "number",
                "null"
              ]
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
            "max"
          ],
          "type": "object"
        }
      ]
    },
    "BodyPlace": {
      "description": "The thinnest place of every body measured.",
      "properties": {
        "body": {
          "type": "string"
        },
        "face": {
          "description": "The body face the point is on.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "The point on the body's surface, in world coordinates (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "thickness": {
          "description": "The thickness there (mm).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "body",
        "thickness",
        "point",
        "face"
      ],
      "type": "object"
    },
    "BodyThickness": {
      "description": "What a Thickness analysis measured on one body.",
      "properties": {
        "above_max": {
          "description": "How many of the points measured are thicker than `max`, when there is one.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "below_min": {
          "description": "How many of the points measured are thinner than `min`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "measured": {
          "description": "Points measured: positions of the body's display mesh, spread over every face.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "not_measured": {
          "description": "Why some points were not measured, when it is not for want of a normal or a hit: the\nanalysis's work for the body was spent (a large or blended body), or it was stopped.",
          "type": [
            "string",
            "null"
          ]
        },
        "skipped": {
          "description": "Why nothing was measured on the body, if nothing was (a surface body, a mesh body, too\nmany points).",
          "type": [
            "string",
            "null"
          ]
        },
        "thickest": {
          "anyOf": [
            {
              "$ref": "#/$defs/ThicknessPlace"
            },
            {
              "type": "null"
            }
          ],
          "description": "The thickest of the points measured."
        },
        "thinnest": {
          "anyOf": [
            {
              "$ref": "#/$defs/ThicknessPlace"
            },
            {
              "type": "null"
            }
          ],
          "description": "The thinnest of the points measured."
        },
        "unmeasured": {
          "description": "Points that could not be measured.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "body",
        "measured",
        "unmeasured",
        "thinnest",
        "thickest",
        "below_min"
      ],
      "type": "object"
    },
    "ThicknessPlace": {
      "description": "A point a Thickness analysis measured at.",
      "properties": {
        "face": {
          "description": "The body face the point is on.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "The point on the body's surface, in world coordinates (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "thickness": {
          "description": "The thickness there (mm).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "thickness",
        "point",
        "face"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.thickness` returns.",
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
    "bodies": {
      "description": "Each shown body, as measured.",
      "items": {
        "$ref": "#/$defs/BodyThickness"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "left_out": {
      "description": "The shown bodies past the 64 one call measures, by name: not in `bodies` or `thinnest`\n(the viewport still shades them).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "measuring": {
      "description": "In the desktop app, the shown bodies still being measured beside the window, by name: not\nin `bodies` or `thinnest` yet. The view colours each as it is done; run the command again\nfor their numbers.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "thinnest": {
      "anyOf": [
        {
          "$ref": "#/$defs/BodyPlace"
        },
        {
          "type": "null"
        }
      ],
      "description": "The thinnest place of all the bodies measured."
    }
  },
  "required": [
    "analysis"
  ],
  "title": "ThicknessResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
min?: the thinnest wall wanted, a length (default 1 mm), shown yellow and thinner yellow too; max?: the thickest wall wanted, a length (default none), shown navy and thicker navy too (without it, navy starts at twice `min`), through tan between them; a limit given as an expression follows the parameters it names; clear?: true turns the analysis off. Each shown solid body is shaded by the thickness of material behind its faces: from points of its display mesh into the body along the face's inward normal to the face across, measured on the exact faces. The work is bounded (about a second on ordinary parts): on a large or filleted body the points measured are spread over every face and each face is coloured from its own, and `not_measured` says how many were left. In the desktop app the bodies are measured beside the window (Esc stops it) and `measuring` names those not done yet; run it again for their numbers. → for each body, how many points were measured, the thinnest and thickest of them ({thickness, point, face}) and how many are thinner than `min` (and thicker than `max`); the thinnest place of all, with its body; and, past 64 shown bodies, the ones left out
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "shell",
  "id": "inspect.thickness",
  "label": "Thickness Analysis",
  "panel": "INSPECT",
  "params": "min?: the thinnest wall wanted, a length (default 1 mm), shown yellow and thinner yellow too; max?: the thickest wall wanted, a length (default none), shown navy and thicker navy too (without it, navy starts at twice `min`), through tan between them; a limit given as an expression follows the parameters it names; clear?: true turns the analysis off. Each shown solid body is shaded by the thickness of material behind its faces: from points of its display mesh into the body along the face's inward normal to the face across, measured on the exact faces. The work is bounded (about a second on ordinary parts): on a large or filleted body the points measured are spread over every face and each face is coloured from its own, and `not_measured` says how many were left. In the desktop app the bodies are measured beside the window (Esc stops it) and `measuring` names those not done yet; run it again for their numbers. → for each body, how many points were measured, the thinnest and thickest of them ({thickness, point, face}) and how many are thinner than `min` (and thicker than `max`); the thinnest place of all, with its body; and, past 64 shown bodies, the ones left out",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/inspect.thickness.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/inspect.thickness.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
