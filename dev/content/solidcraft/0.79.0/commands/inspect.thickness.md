{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.thickness",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.thickness.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.thickness.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.thickness.json)

Thickness Analysis

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clear ` | ` boolean \| null ` | No |  |  |
| ` edge_margin ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Exclude points within this distance of a sharp convex edge (a number in the design's length unit, or an expression; 0 or more and less than 1e6 mm). Default 0. |  |
| ` focus ` | ` boolean \| null ` | No | When true, draw in-range points in the body's own shading and highlight only out-of-range clipped regions. Default false. | default: ` null ` |
| ` max ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thickest wall wanted: a number in the design's length unit, or an expression. More than \`min\` and less than 1e6 mm. Default none. |  |
| ` method ` | [` ThicknessMethod `](#input-json-schema-type-thicknessmethod) \| ` null ` | No | Measurement method: \`ray\` (inward normal to opposite face, default) or \`ball\` (largest inscribed sphere diameter). | default: ` null ` |
| ` min ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thinnest wall wanted: a number in the design's length unit, or an expression. More than 0 and less than 1e6 mm. Default 1 mm. |  |
| ` places ` | ` integer \| null ` | No | List the thin places: at most this many per body (1 to 256), one for each face that has points thinner than \`min\`, the thinnest first, in \`thin\_places\`. Default: none listed (only the thinnest place and the counts). | default: ` null `; minimum: ` 1 `; maximum: ` 256 `; format: ` "uint64" ` |


### Structure: ` edge_margin `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` max `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` method `

- ` anyOf 1 ` — [` ThicknessMethod `](#input-json-schema-type-thicknessmethod)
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

#### Input JSON Schema type ThicknessMethod

` "ray" ` \| ` "ball" `

How Thickness Analysis measures wall thickness behind each face point.

- ` oneOf 1 ` — ` "ray" `: Ray along the face's inward normal to the opposite face (default).
- ` oneOf 2 ` — ` "ball" `: Diameter of the largest inscribed sphere touching the face at the point (shrinking ball).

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
    "edge_margin": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Exclude points within this distance of a sharp convex edge (a number in the design's\nlength unit, or an expression; 0 or more and less than 1e6 mm). Default 0."
    },
    "focus": {
      "default": null,
      "description": "When true, draw in-range points in the body's own shading and highlight only out-of-range\nclipped regions. Default false.",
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
    "method": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThicknessMethod"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Measurement method: `ray` (inward normal to opposite face, default) or `ball` (largest\ninscribed sphere diameter)."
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
    },
    "places": {
      "default": null,
      "description": "List the thin places: at most this many per body (1 to 256), one for each face that has\npoints thinner than `min`, the thinnest first, in `thin_places`. Default: none listed\n(only the thinnest place and the counts).",
      "format": "uint64",
      "maximum": 256,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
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
| ` method ` | [` ThicknessMethod `](#output-json-schema-type-thicknessmethod) | Yes | Which measurement method produced these numbers (\`ray\` or \`ball\`). |  |
| ` bodies ` | ` array ` of ([` BodyThickness `](#output-json-schema-type-bodythickness)) | No | Each shown body, as measured. |  |
| ` complete ` | ` boolean \| null ` | No | Whether every shown body was checked at every point the analysis has on it. False: a wall thinner than \`min\` may be there with \`below\_min\` 0, so the reply is no pass (#36377); \`incomplete\` says what was not checked. Left out when the analysis is turned off. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` incomplete ` | ` array ` of (` string `) | No | What was not checked, one sentence for each reason with its bodies' names, when \`complete\` is false. |  |
| ` left_out ` | ` array ` of (` string `) | No | The shown bodies past the 64 one call measures, by name: not in \`bodies\` or \`thinnest\` (the viewport still shades them). |  |
| ` measuring ` | ` array ` of (` string `) | No | In the desktop app, the shown bodies still being measured beside the window, by name: not in \`bodies\` or \`thinnest\` yet. The view colours each as it is done; run the command again for their numbers. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` thickest ` | [` BodyPlace `](#output-json-schema-type-bodyplace) \| ` null ` | No | The thickest place of all the bodies measured. |  |
| ` thinnest ` | [` BodyPlace `](#output-json-schema-type-bodyplace) \| ` null ` | No | The thinnest place of all the bodies measured. |  |


### Structure: ` analysis `

- ` anyOf 1 ` — [` Analysis `](#output-json-schema-type-analysis)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` Array item ` — [` BodyThickness `](#output-json-schema-type-bodythickness)

### Structure: ` incomplete `

- ` Array item ` — ` string `

### Structure: ` left_out `

- ` Array item ` — ` string `

### Structure: ` measuring `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` thickest `

- ` anyOf 1 ` — [` BodyPlace `](#output-json-schema-type-bodyplace)
- ` anyOf 2 ` — ` null `

### Structure: ` thinnest `

- ` anyOf 1 ` — [` BodyPlace `](#output-json-schema-type-bodyplace)
- ` anyOf 2 ` — ` null `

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

#### Output JSON Schema type BodyPlace

` object `

An extreme thickness place across all measured bodies.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` face ` | ` integer ` | Yes | The body face the point is on. | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | ` array ` of (` number `) | Yes | The point on the body's surface, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` thickness ` | ` number ` | Yes | The thickness there (mm). | format: ` "double" ` |
| ` center ` | ` array \| null ` | No | Centre of the largest inscribed sphere in world coordinates (mm), for \`method: "ball"\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BodyThickness

` object `

What a Thickness analysis measured on one body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` below_min ` | ` integer \| null ` | Yes | How many of the points measured are thinner than \`min\`, or \`null\` when none were measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` body ` | ` string ` | Yes |  |  |
| ` measured ` | ` integer ` | Yes | Points measured: positions of the body's display mesh, spread over its faces. | minimum: ` 0 `; format: ` "uint" ` |
| ` near_edge ` | ` integer ` | Yes | Points left out because they lie within \`edge\_margin\` of a sharp convex edge (not counted in \`below\_min\`). | minimum: ` 0 `; format: ` "uint" ` |
| ` thickest ` | [` ThicknessPlace `](#output-json-schema-type-thicknessplace) \| ` null ` | Yes | The thickest of the points measured. |  |
| ` thinnest ` | [` ThicknessPlace `](#output-json-schema-type-thicknessplace) \| ` null ` | Yes | The thinnest of the points measured. |  |
| ` unmeasured ` | ` integer ` | Yes | Points that could not be measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` above_max ` | ` integer \| null ` | No | How many of the points measured are thicker than \`max\`, when there is one, or \`null\` when \`max\` is set and none were measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` not_measured ` | ` string \| null ` | No | Why some points were not measured, when it is not for want of a normal or a hit: the analysis's work for the body was spent (a large or blended body), or it was stopped. |  |
| ` skipped ` | ` string \| null ` | No | Why nothing was measured on the body, if nothing was (a surface body, a mesh body, too many points). |  |
| ` thin_places ` | ` array ` of ([` ThinPlace `](#output-json-schema-type-thinplace)) | No | With \`places\`: where they are, one entry for each face that has such points, thinnest first (cut at \`places\`). |  |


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

#### Output JSON Schema type ThicknessPlace

` object `

A point a Thickness analysis measured at.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | ` integer ` | Yes | The body face the point is on. | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | ` array ` of (` number `) | Yes | The point on the body's surface, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` thickness ` | ` number ` | Yes | The thickness there (mm). | format: ` "double" ` |
| ` center ` | ` array \| null ` | No | Centre of the largest inscribed sphere in world coordinates (mm), for \`method: "ball"\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThinPlace

` object `

The thinnest point of one face that has points thinner than \`min\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | ` integer ` | Yes | The body face the point is on. | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | ` array ` of (` number `) | Yes | The point on the body's surface, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` points ` | ` integer ` | Yes | How many points measured on this face are thinner than \`min\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` thickness ` | ` number ` | Yes | The thickness there (mm). | format: ` "double" ` |
| ` face_name ` | ` string \| null ` | No | The face's name, as \`body\_topology\` gives it (it starts with the feature that made the face). Absent when the body names no such face. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    "BodyPlace": {
      "description": "An extreme thickness place across all measured bodies.",
      "properties": {
        "body": {
          "type": "string"
        },
        "center": {
          "description": "Centre of the largest inscribed sphere in world coordinates (mm), for `method: \"ball\"`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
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
          "description": "How many of the points measured are thicker than `max`, when there is one, or `null` when\n`max` is set and none were measured.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "below_min": {
          "description": "How many of the points measured are thinner than `min`, or `null` when none were measured.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "measured": {
          "description": "Points measured: positions of the body's display mesh, spread over its faces.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "near_edge": {
          "description": "Points left out because they lie within `edge_margin` of a sharp convex edge (not counted\nin `below_min`).",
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
        "thin_places": {
          "description": "With `places`: where they are, one entry for each face that has such points, thinnest\nfirst (cut at `places`).",
          "items": {
            "$ref": "#/$defs/ThinPlace"
          },
          "type": "array"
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
        "near_edge",
        "thinnest",
        "thickest",
        "below_min"
      ],
      "type": "object"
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
    "ThicknessPlace": {
      "description": "A point a Thickness analysis measured at.",
      "properties": {
        "center": {
          "description": "Centre of the largest inscribed sphere in world coordinates (mm), for `method: \"ball\"`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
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
        "thickness",
        "point",
        "face"
      ],
      "type": "object"
    },
    "ThinPlace": {
      "description": "The thinnest point of one face that has points thinner than `min`.",
      "properties": {
        "face": {
          "description": "The body face the point is on.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "face_name": {
          "description": "The face's name, as `body_topology` gives it (it starts with the feature that made the\nface). Absent when the body names no such face.",
          "type": [
            "string",
            "null"
          ]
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
        "points": {
          "description": "How many points measured on this face are thinner than `min`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "thickness": {
          "description": "The thickness there (mm).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "face",
        "thickness",
        "point",
        "points"
      ],
      "type": "object"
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
    "complete": {
      "description": "Whether every shown body was checked at every point the analysis has on it. False: a wall\nthinner than `min` may be there with `below_min` 0, so the reply is no pass (#36377);\n`incomplete` says what was not checked. Left out when the analysis is turned off.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "incomplete": {
      "description": "What was not checked, one sentence for each reason with its bodies' names, when `complete`\nis false.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "method": {
      "$ref": "#/$defs/ThicknessMethod",
      "description": "Which measurement method produced these numbers (`ray` or `ball`)."
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "thickest": {
      "anyOf": [
        {
          "$ref": "#/$defs/BodyPlace"
        },
        {
          "type": "null"
        }
      ],
      "description": "The thickest place of all the bodies measured."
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
    "analysis",
    "method"
  ],
  "title": "ThicknessResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
min?: the thinnest wall wanted, a length (default 1 mm); points thinner than `min` are clipped to hatched black; max?: the thickest wall wanted, a length (default none; without it, dark blue starts at twice `min` and thicker points are not clipped); when given, points thicker than `max` are clipped to hatched white; method?: `ray` (default, inward normal to opposite face) or `ball` (largest inscribed sphere diameter, for thick spots at junctions and corners); focus?: true draws in-range points in the body's own shading and highlights only clipped out-of-range regions (default false); edge_margin?: a length (default 0) leaving out points within that distance of a sharp convex edge (counted in `near_edge`, not `below_min`, and drawn in the body's own colour); places?: 1 to 256, lists the thin places (`thin_places` of each body: the thinnest point of every face that has points under `min`, with its face name and count, thinnest first; default none); limits given as expressions follow the parameters they name; clear?: true turns the analysis off. Measured on the exact faces within a bounded amount of work (in the desktop app, beside the window; Esc stops it). → complete (false: some points or bodies were not checked, so below_min 0 is no pass; incomplete says which), method, for each body measured/unmeasured/near_edge counts, thinnest and thickest ({thickness, point, face, center? in ball mode}), below_min/above_max counts (null when none were measured), overall thinnest and thickest places, and left_out
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "shell",
  "id": "inspect.thickness",
  "label": "Thickness Analysis",
  "panel": "INSPECT",
  "params": "min?: the thinnest wall wanted, a length (default 1 mm); points thinner than `min` are clipped to hatched black; max?: the thickest wall wanted, a length (default none; without it, dark blue starts at twice `min` and thicker points are not clipped); when given, points thicker than `max` are clipped to hatched white; method?: `ray` (default, inward normal to opposite face) or `ball` (largest inscribed sphere diameter, for thick spots at junctions and corners); focus?: true draws in-range points in the body's own shading and highlights only clipped out-of-range regions (default false); edge_margin?: a length (default 0) leaving out points within that distance of a sharp convex edge (counted in `near_edge`, not `below_min`, and drawn in the body's own colour); places?: 1 to 256, lists the thin places (`thin_places` of each body: the thinnest point of every face that has points under `min`, with its face name and count, thinnest first; default none); limits given as expressions follow the parameters they name; clear?: true turns the analysis off. Measured on the exact faces within a bounded amount of work (in the desktop app, beside the window; Esc stops it). → complete (false: some points or bodies were not checked, so below_min 0 is no pass; incomplete says which), method, for each body measured/unmeasured/near_edge counts, thinnest and thickest ({thickness, point, face, center? in ball mode}), below_min/above_max counts (null when none were measured), overall thinnest and thickest places, and left_out",
  "ribbon": [
    {
      "group": "Check",
      "in_menu": true,
      "label": "Thickness Analysis",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | output: modified |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
