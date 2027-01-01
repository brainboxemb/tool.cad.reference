{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.section.curves",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.section.curves.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.section.curves.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.section.curves.json)

## Input JSON Schema

The exact cut of bodies by planes. Nothing is changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies to cut, by name (a mesh or open body is listed in \`unmeasured\`). | minItems: ` 1 `; maxItems: ` 256 ` |
| ` planes ` | ` array ` of ([` SectionCurvesPlane `](#input-json-schema-type-sectioncurvesplane)) | Yes | The planes to cut with, in the order the reply follows. | minItems: ` 1 `; maxItems: ` 256 ` |
| ` sample_tolerance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Largest distance between a curved segment and its polyline, in design units or an expression (1e-6 to 10 mm, default 0.01 mm); never finer than a millionth of an arc's radius. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` planes `

- ` Array item ` — [` SectionCurvesPlane `](#input-json-schema-type-sectioncurvesplane)

### Structure: ` sample_tolerance `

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

#### Input JSON Schema type SectionCurvesPlane

` object `

One cutting plane.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plane ` | [` Plane `](#input-json-schema-type-plane) | Yes | XY/XZ/YZ, a construction plane name or id, or \{origin?, normal\}, whose normal is three numbers (an axis name is refused). |  |
| ` at ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | World coordinate on a named plane's normal axis; mutually exclusive with offset. |  |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Signed distance against the plane's normal, in design units or an expression. |  |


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
    "SectionCurvesPlane": {
      "additionalProperties": false,
      "description": "One cutting plane.",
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
          "description": "XY/XZ/YZ, a construction plane name or id, or {origin?, normal}, whose normal is three\nnumbers (an axis name is refused)."
        }
      },
      "required": [
        "plane"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The exact cut of bodies by planes. Nothing is changed.",
  "properties": {
    "bodies": {
      "description": "The bodies to cut, by name (a mesh or open body is listed in `unmeasured`).",
      "items": {
        "type": "string"
      },
      "maxItems": 256,
      "minItems": 1,
      "type": "array"
    },
    "planes": {
      "description": "The planes to cut with, in the order the reply follows.",
      "items": {
        "$ref": "#/$defs/SectionCurvesPlane"
      },
      "maxItems": 256,
      "minItems": 1,
      "type": "array"
    },
    "sample_tolerance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Largest distance between a curved segment and its polyline, in design units or an expression\n(1e-6 to 10 mm, default 0.01 mm); never finer than a millionth of an arc's radius."
    }
  },
  "required": [
    "bodies",
    "planes"
  ],
  "title": "SectionCurvesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` BodyCurves `](#output-json-schema-type-bodycurves)) | Yes | One entry per body, in the order given. |  |
| ` sample_tolerance ` | ` number ` | Yes | The sampling tolerance used, in mm. | format: ` "double" ` |
| ` unmeasured ` | ` array ` of ([` CurvesUnmeasured `](#output-json-schema-type-curvesunmeasured)) | Yes | The cuts that could not be read, with why. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` bodies `

- ` Array item ` — [` BodyCurves `](#output-json-schema-type-bodycurves)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` unmeasured `

- ` Array item ` — [` CurvesUnmeasured `](#output-json-schema-type-curvesunmeasured)

### Referenced types

#### Output JSON Schema type BodyCurves

` object `

The cuts of one body, one per plane, in the order given.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` planes ` | ` array ` of ([` PlaneCurves `](#output-json-schema-type-planecurves)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CurvesUnmeasured

` object `

A cut \`inspect.section.curves\` could not read.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` plane ` | ` integer ` | Yes | The plane's index in the \`planes\` given, from 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PlaneCurves

` object `

The cut by one plane.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | [` SectionFrame `](#output-json-schema-type-sectionframe) | Yes |  |  |
| ` regions ` | ` array \| null ` | Yes | Empty when the plane misses the body; null when the cut is in \`unmeasured\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SectionFrame

` object `

Where the plane is, in the world (mm), after its offset.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` normal ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x_dir ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y_dir ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SectionLoop

` object `

A closed loop.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` segments ` | ` array ` of ([` SectionSegment `](#output-json-schema-type-sectionsegment)) | Yes |  |  |
| ` signed_area ` | ` number ` | Yes | Signed area in mm2: positive for an outer loop (counter-clockwise), negative for a hole. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SectionRegion

` object `

An outer loop less its holes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area ` | ` number ` | Yes | The outer loop's area less the holes', in mm2. | format: ` "double" ` |
| ` holes ` | ` array ` of ([` SectionLoop `](#output-json-schema-type-sectionloop)) | Yes |  |  |
| ` outer ` | [` SectionLoop `](#output-json-schema-type-sectionloop) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SectionSegment

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

One exact boundary segment, with its sampled polyline.

- ` oneOf 1 ` — ` object `
    - ` a ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` b ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` polyline ` — ` array ` of (` array ` of (` number `)) (required in this object)
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
    - ` type ` — ` "line" ` (required in this object)
- ` oneOf 2 ` — ` object `: Radians; \`sweep\` is signed, positive counter-clockwise, and \`direction\` says so.
    - ` center ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` direction ` — ` string ` (required in this object)
    - ` end_angle ` — ` number ` (required in this object): format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` polyline ` — ` array ` of (` array ` of (` number `)) (required in this object)
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
    - ` radius ` — ` number ` (required in this object): format: ` "double" `
    - ` start_angle ` — ` number ` (required in this object): format: ` "double" `
    - ` sweep ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "arc" ` (required in this object)
- ` oneOf 3 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` p0 ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` p1 ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` p2 ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` p3 ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` polyline ` — ` array ` of (` array ` of (` number `)) (required in this object)
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
    - ` type ` — ` "cubic" ` (required in this object)
- ` oneOf 4 ` — ` object `: Rational quadratic Bezier of weight \`w\` at \`apex\`, weight 1 at both ends.
    - ` a ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` apex ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` b ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` polyline ` — ` array ` of (` array ` of (` number `)) (required in this object)
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
    - ` type ` — ` "conic" ` (required in this object)
    - ` w ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 5 ` — ` object `: Bezier of degree \`degree\`, its \`degree + 1\` control points.
    - ` degree ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` points ` — ` array ` of (` array ` of (` number `)) (required in this object)
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
    - ` polyline ` — ` array ` of (` array ` of (` number `)) (required in this object)
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
    - ` type ` — ` "bezier" ` (required in this object)

### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyCurves": {
      "description": "The cuts of one body, one per plane, in the order given.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "planes": {
          "items": {
            "$ref": "#/$defs/PlaneCurves"
          },
          "type": "array"
        }
      },
      "required": [
        "body",
        "planes"
      ],
      "type": "object"
    },
    "CurvesUnmeasured": {
      "description": "A cut `inspect.section.curves` could not read.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "plane": {
          "description": "The plane's index in the `planes` given, from 0.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "body",
        "plane",
        "reason"
      ],
      "type": "object"
    },
    "PlaneCurves": {
      "description": "The cut by one plane.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "frame": {
          "$ref": "#/$defs/SectionFrame"
        },
        "regions": {
          "description": "Empty when the plane misses the body; null when the cut is in `unmeasured`.",
          "items": {
            "$ref": "#/$defs/SectionRegion"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "frame",
        "regions"
      ],
      "type": "object"
    },
    "SectionFrame": {
      "description": "Where the plane is, in the world (mm), after its offset.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "normal": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "origin": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "x_dir": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "y_dir": {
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
        "x_dir",
        "y_dir",
        "normal"
      ],
      "type": "object"
    },
    "SectionLoop": {
      "description": "A closed loop.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "segments": {
          "items": {
            "$ref": "#/$defs/SectionSegment"
          },
          "type": "array"
        },
        "signed_area": {
          "description": "Signed area in mm2: positive for an outer loop (counter-clockwise), negative for a hole.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "signed_area",
        "segments"
      ],
      "type": "object"
    },
    "SectionRegion": {
      "description": "An outer loop less its holes.",
      "properties": {
        "area": {
          "description": "The outer loop's area less the holes', in mm2.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "holes": {
          "items": {
            "$ref": "#/$defs/SectionLoop"
          },
          "type": "array"
        },
        "outer": {
          "$ref": "#/$defs/SectionLoop"
        }
      },
      "required": [
        "area",
        "outer",
        "holes"
      ],
      "type": "object"
    },
    "SectionSegment": {
      "description": "One exact boundary segment, with its sampled polyline.",
      "oneOf": [
        {
          "properties": {
            "a": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "b": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "polyline": {
              "items": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "type": "array"
            },
            "type": {
              "const": "line",
              "type": "string"
            }
          },
          "required": [
            "type",
            "a",
            "b",
            "polyline"
          ],
          "type": "object"
        },
        {
          "description": "Radians; `sweep` is signed, positive counter-clockwise, and `direction` says so.",
          "properties": {
            "center": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "direction": {
              "type": "string"
            },
            "end_angle": {
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "polyline": {
              "items": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "type": "array"
            },
            "radius": {
              "format": "double",
              "type": "number"
            },
            "start_angle": {
              "format": "double",
              "type": "number"
            },
            "sweep": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "arc",
              "type": "string"
            }
          },
          "required": [
            "type",
            "center",
            "radius",
            "start_angle",
            "end_angle",
            "sweep",
            "direction",
            "polyline"
          ],
          "type": "object"
        },
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "p0": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "p1": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "p2": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "p3": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "polyline": {
              "items": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "type": "array"
            },
            "type": {
              "const": "cubic",
              "type": "string"
            }
          },
          "required": [
            "type",
            "p0",
            "p1",
            "p2",
            "p3",
            "polyline"
          ],
          "type": "object"
        },
        {
          "description": "Rational quadratic Bezier of weight `w` at `apex`, weight 1 at both ends.",
          "properties": {
            "a": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "apex": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "b": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "polyline": {
              "items": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "type": "array"
            },
            "type": {
              "const": "conic",
              "type": "string"
            },
            "w": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "type",
            "a",
            "apex",
            "b",
            "w",
            "polyline"
          ],
          "type": "object"
        },
        {
          "description": "Bezier of degree `degree`, its `degree + 1` control points.",
          "properties": {
            "degree": {
              "format": "uint8",
              "maximum": 255,
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "points": {
              "items": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "type": "array"
            },
            "polyline": {
              "items": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "type": "array"
            },
            "type": {
              "const": "bezier",
              "type": "string"
            }
          },
          "required": [
            "type",
            "degree",
            "points",
            "polyline"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "bodies": {
      "description": "One entry per body, in the order given.",
      "items": {
        "$ref": "#/$defs/BodyCurves"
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
    "sample_tolerance": {
      "description": "The sampling tolerance used, in mm.",
      "format": "double",
      "type": "number"
    },
    "unmeasured": {
      "description": "The cuts that could not be read, with why.",
      "items": {
        "$ref": "#/$defs/CurvesUnmeasured"
      },
      "type": "array"
    }
  },
  "required": [
    "bodies",
    "unmeasured",
    "sample_tolerance"
  ],
  "title": "SectionCurvesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies: 1-256 body names; planes: 1-256 of {plane: XY|XZ|YZ | construction plane name or id | {origin?, normal} (three numbers each, no axis name), offset?: expr or at?: expr, which move it as in inspect.section (offset runs against the normal)}; sample_tolerance?: expr, 1e-6 to 10 mm (default 0.01 mm), the most a polyline may stray from its segment, but never finer than a millionth of an arc's radius → bodies: [{body, planes: [{frame: {origin, x_dir, y_dir, normal} (world, mm), regions: [{area, outer, holes}]}]}] for each plane in the order given, unmeasured: [{body, plane (its index in planes, from 0), reason}], sample_tolerance (mm). A loop is {signed_area, segments}: the outer loop runs counter-clockwise (area > 0), holes clockwise (area < 0), area of a region = outer less holes, in mm2. Coordinates are in the plane's own frame (world = origin + u*x_dir + v*y_dir). Each segment is exact and has a `polyline` of sampled points: line {a, b}; arc {center, radius, start_angle, end_angle, sweep, direction: ccw|cw} (radians); cubic {p0..p3}; conic {a, apex, b, w} (end weights 1); bezier {degree, points}. A plane that misses the body gives no regions ([]); a cut that can't be read exactly, or of a mesh or open body, has regions null and its reason in unmeasured. Read only: the section view and the design are unchanged
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "section",
  "id": "inspect.section.curves",
  "label": "Section Curves",
  "panel": "",
  "params": "bodies: 1-256 body names; planes: 1-256 of {plane: XY|XZ|YZ | construction plane name or id | {origin?, normal} (three numbers each, no axis name), offset?: expr or at?: expr, which move it as in inspect.section (offset runs against the normal)}; sample_tolerance?: expr, 1e-6 to 10 mm (default 0.01 mm), the most a polyline may stray from its segment, but never finer than a millionth of an arc's radius → bodies: [{body, planes: [{frame: {origin, x_dir, y_dir, normal} (world, mm), regions: [{area, outer, holes}]}]}] for each plane in the order given, unmeasured: [{body, plane (its index in planes, from 0), reason}], sample_tolerance (mm). A loop is {signed_area, segments}: the outer loop runs counter-clockwise (area > 0), holes clockwise (area < 0), area of a region = outer less holes, in mm2. Coordinates are in the plane's own frame (world = origin + u*x_dir + v*y_dir). Each segment is exact and has a `polyline` of sampled points: line {a, b}; arc {center, radius, start_angle, end_angle, sweep, direction: ccw|cw} (radians); cubic {p0..p3}; conic {a, apex, b, w} (end weights 1); bezier {degree, points}. A plane that misses the body gives no regions ([]); a cut that can't be read exactly, or of a mesh or open body, has regions null and its reason in unmeasured. Read only: the section view and the design are unchanged",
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
