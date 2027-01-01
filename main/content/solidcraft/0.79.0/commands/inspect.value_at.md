{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.value_at",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.value_at.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.value_at.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.value_at.json)

## Input JSON Schema

Read selected measurements on a body's surface at one point.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | [` Point3 `](#input-json-schema-type-point3) | Yes | A world-space point on the body, in mm. It may lie on the display mesh: it is moved to the nearest point of the exact faces first. A point farther from them than 1 mm, or than the coarsest display mesh of a large body (0.3 % of its size), is refused. |  |
| ` body ` | ` string ` | Yes | The body's name (1–512 UTF-8 bytes), including a placed copy's name for an occurrence. | minLength: ` 1 `; maxLength: ` 512 ` |
| ` values ` | ` array ` of ([` SurfaceValue `](#input-json-schema-type-surfacevalue)) | Yes | The values to read, at least one. | minItems: ` 1 ` |
| ` angle ` | ` number \| null ` | No | Overhang limit from vertical in degrees. Defaults to the active limit, otherwise 45. | minimum: ` 0.0 `; maximum: ` 90.0 `; format: ` "double" ` |
| ` angle_tolerance_deg ` | ` number \| null ` | No | Extra degrees allowed above the limit. Defaults to the active allowance, otherwise 0. | minimum: ` 0.0 `; maximum: ` 90.0 `; format: ` "double" ` |
| ` direction ` | [` AxisDir `](#input-json-schema-type-axisdir) | No | Build direction for overhang. Defaults to the active Overhang direction, otherwise +Z. |  |
| ` edge_margin ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Exclude points this close to sharp convex edges, in design units or as a length expression. From 0 to less than 1e6 mm. Defaults to the active Thickness margin, otherwise 0. |  |
| ` method ` | [` ThicknessMethod `](#input-json-schema-type-thicknessmethod) \| ` null ` | No | Wall measurement method. Defaults to the active Thickness method, otherwise ray. |  |
| ` pull ` | [` AxisDir `](#input-json-schema-type-axisdir) \| ` null ` | No | The pull direction \`draft\` is measured to. Default +Z. |  |


### Structure: ` edge_margin `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` method `

- ` anyOf 1 ` — [` ThicknessMethod `](#input-json-schema-type-thicknessmethod)
- ` anyOf 2 ` — ` null `

### Structure: ` pull `

- ` anyOf 1 ` — [` AxisDir `](#input-json-schema-type-axisdir)
- ` anyOf 2 ` — ` null `

### Structure: ` values `

- ` Array item ` — [` SurfaceValue `](#input-json-schema-type-surfacevalue)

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

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SurfaceValue

` string `

A value \`inspect.value\_at\` reads. enum: ` ["draft", "curvature", "thickness", "overhang"] `


#### Input JSON Schema type ThicknessMethod

` "ray" ` \| ` "ball" `

How Thickness Analysis measures wall thickness behind each face point.

- ` oneOf 1 ` — ` "ray" `: Ray along the face's inward normal to the opposite face (default).
- ` oneOf 2 ` — ` "ball" `: Diameter of the largest inscribed sphere touching the face at the point (shrinking ball).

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
    "SurfaceValue": {
      "description": "A value `inspect.value_at` reads.",
      "enum": [
        "draft",
        "curvature",
        "thickness",
        "overhang"
      ],
      "type": "string"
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
  "description": "Read selected measurements on a body's surface at one point.",
  "properties": {
    "angle": {
      "description": "Overhang limit from vertical in degrees. Defaults to the active limit, otherwise 45.",
      "format": "double",
      "maximum": 90.0,
      "minimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    },
    "angle_tolerance_deg": {
      "description": "Extra degrees allowed above the limit. Defaults to the active allowance, otherwise 0.",
      "format": "double",
      "maximum": 90.0,
      "minimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    },
    "at": {
      "$ref": "#/$defs/Point3",
      "description": "A world-space point on the body, in mm. It may lie on the display mesh: it is moved to the\nnearest point of the exact faces first. A point farther from them than 1 mm, or than the\ncoarsest display mesh of a large body (0.3 % of its size), is refused."
    },
    "body": {
      "description": "The body's name (1–512 UTF-8 bytes), including a placed copy's name for an occurrence.",
      "maxLength": 512,
      "minLength": 1,
      "type": "string"
    },
    "direction": {
      "$ref": "#/$defs/AxisDir",
      "description": "Build direction for overhang. Defaults to the active Overhang direction, otherwise +Z."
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
      "description": "Exclude points this close to sharp convex edges, in design units or as a length expression.\nFrom 0 to less than 1e6 mm. Defaults to the active Thickness margin, otherwise 0."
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
      "description": "Wall measurement method. Defaults to the active Thickness method, otherwise ray."
    },
    "pull": {
      "anyOf": [
        {
          "$ref": "#/$defs/AxisDir"
        },
        {
          "type": "null"
        }
      ],
      "description": "The pull direction `draft` is measured to. Default +Z."
    },
    "values": {
      "description": "The values to read, at least one.",
      "items": {
        "$ref": "#/$defs/SurfaceValue"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "body",
    "at",
    "values"
  ],
  "title": "ValueAtParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The exact values at one point of a body's surface.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The point of the exact face the values are read at, in world-space mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` body ` | ` string ` | Yes | The body's world-space name. |  |
| ` exact ` | ` boolean ` | Yes | Whether the values are the exact face's. Always true: a mesh body is refused. |  |
| ` face ` | ` integer ` | Yes | The face's index in model.faces. On an edge or a corner, one of the faces that meet there. | minimum: ` 0 `; format: ` "uint" ` |
| ` normal ` | ` array \| null ` | Yes | Outward unit normal in world coordinates, away from material (on a surface body, to the side the face looks to). Null where the face has none, such as the tip of a cone. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` curvature ` | [` SurfaceCurvature `](#output-json-schema-type-surfacecurvature) \| ` null ` | No | Left out when not asked for, and where the face has no curvature (\`note\` says so). |  |
| ` draft_deg ` | ` number \| null ` | No | 90° less the angle between the normal and the pull direction, as Draft Analysis shades it: positive where the face looks along the pull, negative where it looks against it. Left out when not asked for, and where the face has no normal (\`note\` says so). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | Why a value asked for is left out. |  |
| ` on_build_plate ` | ` boolean \| null ` | No | Contact with the build plate defined by the visible scene along the build direction. |  |
| ` overhang ` | ` boolean \| null ` | No | Whether this point is beyond the effective overhang limit and off the build plate. |  |
| ` overhang_deg ` | ` number \| null ` | No | Signed angle from vertical in degrees. A downward face reads +90, an upward one −90. | format: ` "double" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` thickness_mm ` | ` number \| null ` | No | Wall thickness in mm. Zero is a measurement. Omitted if unavailable or not requested. | format: ` "double" ` |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` curvature `

- ` anyOf 1 ` — [` SurfaceCurvature `](#output-json-schema-type-surfacecurvature)
- ` anyOf 2 ` — ` null `

### Structure: ` normal `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type SurfaceCurvature

` object `

The principal curvatures of a face at a point: positive where it bends round the material (a shaft), negative where it bends round the space outside (a bore).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max_per_mm ` | ` number ` | Yes | The larger of the two, in 1/mm. | format: ` "double" ` |
| ` min_per_mm ` | ` number ` | Yes | The smaller of the two, in 1/mm. | format: ` "double" ` |
| ` min_radius_mm ` | ` number \| null ` | Yes | The radius of the tighter bend, whichever way it goes. Null where the face is flat. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SurfaceCurvature": {
      "description": "The principal curvatures of a face at a point: positive where it bends round the material (a\nshaft), negative where it bends round the space outside (a bore).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_per_mm": {
          "description": "The larger of the two, in 1/mm.",
          "format": "double",
          "type": "number"
        },
        "min_per_mm": {
          "description": "The smaller of the two, in 1/mm.",
          "format": "double",
          "type": "number"
        },
        "min_radius_mm": {
          "description": "The radius of the tighter bend, whichever way it goes. Null where the face is flat.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "max_per_mm",
        "min_per_mm",
        "min_radius_mm"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The exact values at one point of a body's surface.",
  "properties": {
    "at": {
      "description": "The point of the exact face the values are read at, in world-space mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "body": {
      "description": "The body's world-space name.",
      "type": "string"
    },
    "curvature": {
      "anyOf": [
        {
          "$ref": "#/$defs/SurfaceCurvature"
        },
        {
          "type": "null"
        }
      ],
      "description": "Left out when not asked for, and where the face has no curvature (`note` says so)."
    },
    "draft_deg": {
      "description": "90° less the angle between the normal and the pull direction, as Draft Analysis shades it:\npositive where the face looks along the pull, negative where it looks against it. Left out\nwhen not asked for, and where the face has no normal (`note` says so).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "exact": {
      "description": "Whether the values are the exact face's. Always true: a mesh body is refused.",
      "type": "boolean"
    },
    "face": {
      "description": "The face's index in model.faces. On an edge or a corner, one of the faces that meet there.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "normal": {
      "description": "Outward unit normal in world coordinates, away from material (on a surface body, to the\nside the face looks to). Null where the face has none, such as the tip of a cone.",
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
    "note": {
      "description": "Why a value asked for is left out.",
      "type": [
        "string",
        "null"
      ]
    },
    "on_build_plate": {
      "description": "Contact with the build plate defined by the visible scene along the build direction.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "overhang": {
      "description": "Whether this point is beyond the effective overhang limit and off the build plate.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "overhang_deg": {
      "description": "Signed angle from vertical in degrees. A downward face reads +90, an upward one −90.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "thickness_mm": {
      "description": "Wall thickness in mm. Zero is a measurement. Omitted if unavailable or not requested.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "body",
    "face",
    "at",
    "normal",
    "exact"
  ],
  "title": "ValueAtResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: name; at: [x,y,z] a world-space point on the body in mm (it may lie on the display mesh: it is moved to the nearest point of the exact faces; one farther off than 1 mm, or than 0.3 % of a large body's size, is refused); values: [draft, curvature, thickness, overhang] (at least one); pull?: X, Y, Z or [x,y,z] direction for draft (default +Z); thickness: method? (ray or ball), edge_margin? (length); overhang: direction? (build axis), angle?, angle_tolerance_deg? (0…90). Defaults from the active analysis or ray, 0, +Z, 45, 0 → face (model.faces index), at (the point on the exact face), normal (outward), draft_deg? (90° less the angle between normal and pull: positive where the face looks along the pull), curvature? {max_per_mm, min_per_mm (positive round the material), min_radius_mm (null: flat)}, thickness_mm?, overhang_deg? (positive downward), overhang? (past the limit and off the plate), on_build_plate?, exact, note? (why a value asked for is left out: the tip of a cone has no normal). Mesh bodies refused
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.value_at",
  "label": "Value at Point",
  "panel": "",
  "params": "body: name; at: [x,y,z] a world-space point on the body in mm (it may lie on the display mesh: it is moved to the nearest point of the exact faces; one farther off than 1 mm, or than 0.3 % of a large body's size, is refused); values: [draft, curvature, thickness, overhang] (at least one); pull?: X, Y, Z or [x,y,z] direction for draft (default +Z); thickness: method? (ray or ball), edge_margin? (length); overhang: direction? (build axis), angle?, angle_tolerance_deg? (0…90). Defaults from the active analysis or ray, 0, +Z, 45, 0 → face (model.faces index), at (the point on the exact face), normal (outward), draft_deg? (90° less the angle between normal and pull: positive where the face looks along the pull), curvature? {max_per_mm, min_per_mm (positive round the material), min_radius_mm (null: flat)}, thickness_mm?, overhang_deg? (positive downward), overhang? (past the limit and off the plate), on_build_plate?, exact, note? (why a value asked for is left out: the tip of a cone has no normal). Mesh bodies refused",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
