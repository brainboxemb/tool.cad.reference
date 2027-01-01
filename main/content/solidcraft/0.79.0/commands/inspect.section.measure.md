{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.section.measure",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.section.measure.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.section.measure.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.section.measure.json)

## Input JSON Schema

Measure where a plane cuts the bodies (\`inspect.section.measure\`), without showing a section.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | World coordinate on a named plane's normal axis; mutually exclusive with offset. |  |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The world bodies to measure, hidden or not (default: the visible bodies the plane cuts). |  |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Signed distance against the plane's normal, in design units or an expression. |  |
| ` plane ` | [` Plane `](#input-json-schema-type-plane) | No | XY/XZ/YZ, construction name/id, or \{origin?,normal\}. |  |


### Structure: ` at `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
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

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Plane

` string ` \| ` integer ` \| ` object `



- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` anyOf 3 ` — ` object `
    - ` normal ` — [` AxisDir `](#input-json-schema-type-axisdir) (required in this object)
    - ` origin ` — [` Point3 `](#input-json-schema-type-point3) \| ` null `
        - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
        - ` anyOf 2 ` — ` null `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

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
    "Plane": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        {
          "properties": {
            "normal": {
              "$ref": "#/$defs/AxisDir"
            },
            "origin": {
              "anyOf": [
                {
                  "$ref": "#/$defs/Point3"
                },
                {
                  "type": "null"
                }
              ]
            }
          },
          "required": [
            "normal"
          ],
          "type": "object"
        }
      ]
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
  "description": "Measure where a plane cuts the bodies (`inspect.section.measure`), without showing a section.",
  "properties": {
    "at": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "World coordinate on a named plane's normal axis; mutually exclusive with offset."
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The world bodies to measure, hidden or not (default: the visible bodies the plane cuts)."
    },
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Signed distance against the plane's normal, in design units or an expression."
    },
    "plane": {
      "$ref": "#/$defs/Plane",
      "description": "XY/XZ/YZ, construction name/id, or {origin?,normal}."
    }
  },
  "title": "SectionMeasureParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.section.measure\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes | The area of the cut over every body measured. | format: ` "double" ` |
| ` bodies ` | ` array ` of ([` SectionBody `](#output-json-schema-type-sectionbody)) | Yes | The bodies measured. |  |
| ` normal ` | ` array ` of (` number `) | Yes | The plane's unit normal. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes | A point on the plane. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` unmeasured ` | ` array ` of ([` SectionUnmeasured `](#output-json-schema-type-sectionunmeasured)) | Yes | The bodies left out of \`area\_mm2\`, with why. |  |
| ` x_axis ` | ` array ` of (` number `) | Yes | The direction of the X axis the second moments are about: along the world's X as seen on the plane, or its Y on a plane square to X. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y_axis ` | ` array ` of (` number `) | Yes | The direction of the Y axis: a quarter turn to the left of X, seen from the side the normal points to. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` bodies `

- ` Array item ` — [` SectionBody `](#output-json-schema-type-sectionbody)

### Structure: ` normal `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` origin `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` unmeasured `

- ` Array item ` — [` SectionUnmeasured `](#output-json-schema-type-sectionunmeasured)

### Structure: ` x_axis `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` y_axis `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type SecondMoments

` object `

Second moments of area about a centroid, along the reply's \`x\_axis\` and \`y\_axis\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ixx_mm4 ` | ` number ` | Yes | ∫ y² dA (mm⁴): bending about the X axis. | format: ` "double" ` |
| ` ixy_mm4 ` | ` number ` | Yes | ∫ x·y dA (mm⁴). | format: ` "double" ` |
| ` iyy_mm4 ` | ` number ` | Yes | ∫ x² dA (mm⁴): bending about the Y axis. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SectionBody

` object `

One body's section.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes | The area of its regions, their holes taken away. | format: ` "double" ` |
| ` body ` | ` string ` | Yes |  |  |
| ` perimeter_mm ` | ` number ` | Yes | The length of every loop of its regions, outer loops and holes. | format: ` "double" ` |
| ` region_count ` | ` integer ` | Yes | How many separate regions the section has. | minimum: ` 0 `; format: ` "uint" ` |
| ` regions ` | ` array ` of ([` SectionRegion `](#output-json-schema-type-sectionregion)) | Yes |  |  |
| ` centroid ` | ` array \| null ` | No | The centre of area of its regions together, in the world (mm); left out without a region. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` second_moments ` | [` SecondMoments `](#output-json-schema-type-secondmoments) \| ` null ` | No | The second moments of area of its regions together, about axes through \`centroid\`. |  |


#### Output JSON Schema type SectionRegion

` object `

One separate region of a body's section.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes | Its area, its holes taken away. | format: ` "double" ` |
| ` centroid ` | ` array ` of (` number `) | Yes | Its centre of area, in the world (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` holes ` | ` integer ` | Yes | How many holes it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` perimeter_mm ` | ` number ` | Yes | The length of its outer loop and its holes. | format: ` "double" ` |
| ` second_moments ` | [` SecondMoments `](#output-json-schema-type-secondmoments) | Yes | Its second moments of area, about axes through its own centroid. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SectionUnmeasured

` object `

A body \`inspect.section.measure\` could not measure.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SecondMoments": {
      "description": "Second moments of area about a centroid, along the reply's `x_axis` and `y_axis`.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "ixx_mm4": {
          "description": "∫ y² dA (mm⁴): bending about the X axis.",
          "format": "double",
          "type": "number"
        },
        "ixy_mm4": {
          "description": "∫ x·y dA (mm⁴).",
          "format": "double",
          "type": "number"
        },
        "iyy_mm4": {
          "description": "∫ x² dA (mm⁴): bending about the Y axis.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "ixx_mm4",
        "iyy_mm4",
        "ixy_mm4"
      ],
      "type": "object"
    },
    "SectionBody": {
      "description": "One body's section.",
      "properties": {
        "area_mm2": {
          "description": "The area of its regions, their holes taken away.",
          "format": "double",
          "type": "number"
        },
        "body": {
          "type": "string"
        },
        "centroid": {
          "description": "The centre of area of its regions together, in the world (mm); left out without a region.",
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "perimeter_mm": {
          "description": "The length of every loop of its regions, outer loops and holes.",
          "format": "double",
          "type": "number"
        },
        "region_count": {
          "description": "How many separate regions the section has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "regions": {
          "items": {
            "$ref": "#/$defs/SectionRegion"
          },
          "type": "array"
        },
        "second_moments": {
          "anyOf": [
            {
              "$ref": "#/$defs/SecondMoments"
            },
            {
              "type": "null"
            }
          ],
          "description": "The second moments of area of its regions together, about axes through `centroid`."
        }
      },
      "required": [
        "body",
        "area_mm2",
        "perimeter_mm",
        "region_count",
        "regions"
      ],
      "type": "object"
    },
    "SectionRegion": {
      "description": "One separate region of a body's section.",
      "properties": {
        "area_mm2": {
          "description": "Its area, its holes taken away.",
          "format": "double",
          "type": "number"
        },
        "centroid": {
          "description": "Its centre of area, in the world (mm).",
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
        "holes": {
          "description": "How many holes it has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "perimeter_mm": {
          "description": "The length of its outer loop and its holes.",
          "format": "double",
          "type": "number"
        },
        "second_moments": {
          "$ref": "#/$defs/SecondMoments",
          "description": "Its second moments of area, about axes through its own centroid."
        }
      },
      "required": [
        "area_mm2",
        "perimeter_mm",
        "centroid",
        "holes",
        "second_moments"
      ],
      "type": "object"
    },
    "SectionUnmeasured": {
      "description": "A body `inspect.section.measure` could not measure.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "body",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.section.measure` returns.",
  "properties": {
    "area_mm2": {
      "description": "The area of the cut over every body measured.",
      "format": "double",
      "type": "number"
    },
    "bodies": {
      "description": "The bodies measured.",
      "items": {
        "$ref": "#/$defs/SectionBody"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "normal": {
      "description": "The plane's unit normal.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "origin": {
      "description": "A point on the plane.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "unmeasured": {
      "description": "The bodies left out of `area_mm2`, with why.",
      "items": {
        "$ref": "#/$defs/SectionUnmeasured"
      },
      "type": "array"
    },
    "x_axis": {
      "description": "The direction of the X axis the second moments are about: along the world's X as seen on the\nplane, or its Y on a plane square to X.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "y_axis": {
      "description": "The direction of the Y axis: a quarter turn to the left of X, seen from the side the normal\npoints to.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "origin",
    "normal",
    "x_axis",
    "y_axis",
    "area_mm2",
    "bodies",
    "unmeasured"
  ],
  "title": "SectionMeasured",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plane: XY|XZ|YZ | construction plane name or id | {origin, normal}; offset?: expr or at?: expr, which move it as in inspect.section; bodies?: [world body names] (default: the visible bodies the plane cuts; a named body is measured hidden or not, and listed with area 0 when the plane misses it) → the area of the cut, from the exact faces: area_mm2 (every body's summed), bodies: [{body, area_mm2, perimeter_mm (outer loops and holes), region_count, centroid?, second_moments?: {ixx_mm4, iyy_mm4, ixy_mm4} (its regions together, about axes through that centroid along the reply's x_axis and y_axis), regions: [{area_mm2, perimeter_mm, centroid: [x,y,z] in the world, holes, second_moments (about its own centroid)}]}], unmeasured: [{body, reason}] (mesh bodies, open bodies and sections that can't be read exactly: they are left out of area_mm2). A plane within 1e-6 mm of a flat face, on either side, measures that face. Shows nothing and changes nothing: the section on show stays
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "section",
  "id": "inspect.section.measure",
  "label": "Measure Section",
  "panel": "",
  "params": "plane: XY|XZ|YZ | construction plane name or id | {origin, normal}; offset?: expr or at?: expr, which move it as in inspect.section; bodies?: [world body names] (default: the visible bodies the plane cuts; a named body is measured hidden or not, and listed with area 0 when the plane misses it) → the area of the cut, from the exact faces: area_mm2 (every body's summed), bodies: [{body, area_mm2, perimeter_mm (outer loops and holes), region_count, centroid?, second_moments?: {ixx_mm4, iyy_mm4, ixy_mm4} (its regions together, about axes through that centroid along the reply's x_axis and y_axis), regions: [{area_mm2, perimeter_mm, centroid: [x,y,z] in the world, holes, second_moments (about its own centroid)}]}], unmeasured: [{body, reason}] (mesh bodies, open bodies and sections that can't be read exactly: they are left out of area_mm2). A plane within 1e-6 mm of a flat face, on either side, measures that face. Shows nothing and changes nothing: the section on show stays",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
