{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parts",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parts.insert",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parts.insert.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parts.insert.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parts.insert.json)

## Input JSON Schema

Insert a standard part as a new component: seated in holes with a rigid joint each (\`at\`), placed at a point (\`point\`) or at many (\`placements\`), or at the origin. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` family ` | ` string ` | Yes | The family, as \`parts.library\` lists it: socket\_head\_cap\_screw, button\_head\_cap\_screw, countersunk\_socket\_screw, pan\_head\_screw, hex\_bolt, hex\_nut, hex\_nut\_thin (ISO 4035; also taken as iso\_4035), coupling\_nut (DIN 6334; also taken as din\_6334), hex\_nut\_flange (ISO 4161; also taken as iso\_4161 or flange\_nut), washer, set\_screw, dowel\_pin, parallel\_pin\_unhardened (ISO 2338; also taken as iso\_2338), bearing, hex\_bolt\_gost, socket\_head\_cap\_screw\_gost, set\_screw\_gost, hex\_nut\_gost, hex\_nut\_thin\_gost, washer\_gost, washer\_large\_gost, dowel\_pin\_gost, hex\_cap\_screw\_inch, socket\_head\_cap\_screw\_inch, button\_head\_cap\_screw\_inch, countersunk\_socket\_screw\_inch (82°), set\_screw\_cup\_inch, hex\_nut\_inch, machine\_screw\_nut\_inch, washer\_sae, washer\_uss, lock\_washer\_inch, washer\_narrow (ISO 7092 / DIN 433; also taken as iso\_7092, din\_433 or narrow\_washer), washer\_large (ISO 7093-1 / DIN 9021; also taken as iso\_7093, din\_9021 or fender\_washer), washer\_extra\_large (ISO 7094; also taken as iso\_7094), wood\_screw or tee\_nut. |  |
| ` at ` | [` Point3 `](#input-json-schema-type-point3) \| ` array ` of ([` Point3 `](#input-json-schema-type-point3)) \| ` null ` | No |  |  |
| ` auto_length ` | ` boolean \| null ` | No | A screw's length from the stack of its hole (default false; \`length\` wins when given): with \`at\`, the coaxial bores under each picked rim are measured (clamped plates with clearance holes, then a tapped hole) and the shortest standard length that engages the tapped layer by \`min\_engagement\_d\` diameters without passing a blind tapped hole's floor less two thread pitches (bottoming clearance) is taken. The engagement is capped at the tapped layer's depth, with a warning. With no tapped layer and \`through\_bolt\`, it clears a nut and two thread pitches. When nothing fits, the default length stays and \`warnings\` says why. A boolean rather than \`length: "auto"\`, which \`length\`'s number contract (shared with \`parts.resize\`) would refuse. | default: ` null ` |
| ` direction ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No | With \`point\`: the direction the part's +Z turns to (default +Z), a non-zero \`\[x, y, z\]\`. |  |
| ` flip ` | ` boolean \| null ` | No | Turn the part over from the way it is placed: with \`at\`, head into the material and shank out of the face; with \`point\`, its +Z against \`direction\`; with \`placements\`, each turned over about its own X axis, its +X kept (default false). | default: ` null ` |
| ` grade ` | ` string \| null ` | No | The material it is made in, one of the family's own (\`materials\` in \`parts.library\`: \`8.8\`, \`10.9\`, \`12.9\`, \`A2\`, \`A4\`, \`Aluminium\` for a threaded part and a washer, \`Steel\`, \`A1\`, \`A4\` for a pin), saved as a part property and added to the name the insert gives it (\`Socket Head Cap Screw M3x20 A2\`). Left out: the name keeps to the size. | default: ` null ` |
| ` hardness_class ` | ` string \| null ` | No | For an ISO plain washer (\`washer\`, \`washer\_narrow\`): its hardness class, \`200 HV\`, \`300 HV\` or \`380 HV\`, saved as a part property. Left out: none is recorded. | default: ` null `; enum: ` ["200 HV", "300 HV", "380 HV", null] ` |
| ` length ` | ` number \| null ` | No | For screws, bolts, set screws, pins and wood screws: the length in mm, inch parts too (default: a standard length near 2.5 diameters); for a tee nut, its overall height, one of its size's (default: the lowest). | default: ` null `; maximum: ` 2000 `; exclusiveMinimum: ` 0 ` |
| ` material ` | ` string \| null ` | No | Physical material for the generated solid (default: "Steel"). | default: ` null ` |
| ` min_engagement_d ` | ` number \| null ` | No | With \`auto\_length\`: the thread's engagement as a multiple of the nominal diameter (above 0, at most 10; default 1.5). | default: ` null `; maximum: ` 10 `; exclusiveMinimum: ` 0 ` |
| ` name ` | ` string \| null ` | No | The component's name (default: the part's, such as \`Socket Head Cap Screw M6x20\`). | default: ` null ` |
| ` offset ` | [` JointValue `](#input-json-schema-type-jointvalue) \| ` null ` | No | With \`at\` or \`picks\`: how far each part is moved out of its face along the hole, in mm, negative into the hole. It is its joint's offset, so an expression makes the part follow the parameters it names. |  |
| ` parent ` | ` number \| string \| null ` | No | The component the new part goes inside, by id or name (default: the active component). Its placements (\`point\`, \`placements\`) are in this component's frame. | default: ` null ` |
| ` picks ` | ` array \| null ` | No | Structured face or edge selections on bore walls, countersinks, their rims, or flat faces (at most 1000). Preserves the exact picked surface when coordinates would be ambiguous. Mutually exclusive with \`at\`. | minItems: ` 1 `; maxItems: ` 1000 ` |
| ` placements ` | ` array \| null ` | No | Many free poses at once: one component, placed once per item (at most 1000), with no joints, in the parent component's frame. Each item is \`\{point, direction?, x\_axis?\}\` or \`\{matrix\}\`. Not with \`at\`, \`picks\`, \`point\` or \`direction\`. | minItems: ` 1 `; maxItems: ` 1000 ` |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | Without \`at\`: where the part's origin goes, with no joint. |  |
| ` property_class ` | ` string \| null ` | No | For a screw or bolt: its property class (ISO 898-1), saved as a part property. A washer of 200 HV under a screw of 10.9 or 12.9 makes the insert warn. | default: ` null `; enum: ` ["4.6", "4.8", "5.6", "5.8", "6.8", "8.8", "9.8", "10.9", "12.9", null] ` |
| ` size ` | ` string \| null ` | No | The size, as \`parts.library\` lists it: \`M6\`, \`M10x1\` with one of the size's \`fine\_pitches\` (hex\_bolt, hex\_nut, socket\_head\_cap\_screw), \`608\` or \`683ZZ\` for a bearing, \`1/2-13 UNC\` or \`#10-32 UNF\` for an inch screw or nut, \`1/2\` or \`#10\` for an inch washer, \`4\` for a wood screw. Left out with \`at\` or \`picks\`: the size the first picked hole was made for. | default: ` null ` |
| ` thread ` | ` string \| null ` | No | For a part with a metric thread: \`cosmetic\` (default: recorded on the face, the body unchanged) or \`modeled\` (cut into the body over the standard's thread length from the tip, the start chamfered; slower, and refused past 80 turns). | default: ` null ` |
| ` through_bolt ` | ` boolean \| null ` | No | With \`auto\_length\`: with no tapped layer, size the screw for a nut (its height) and two thread pitches of protrusion (default false). | default: ` null ` |
| ` washer_thickness_mm ` | ` number \| null ` | No | With \`auto\_length\`: the thickness in mm of washers under the head that are NOT placed in the model (0 to 100, default 0). A pick on a placed washer already counts it, and this is then ignored with a warning. | default: ` null `; minimum: ` 0.0 `; maximum: ` 100.0 `; format: ` "double" ` |


### Structure: ` at `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3) \| ` array ` of ([` Point3 `](#input-json-schema-type-point3)): A point on a hole's rim or wall, or a list of them (one per hole, at most 1000): the part seats on each hole's face with a rigid joint.
    - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 2 ` — ` array ` of ([` Point3 `](#input-json-schema-type-point3)): maxItems: ` 1000 `
        - ` Array item ` — [` Point3 `](#input-json-schema-type-point3)
        - ` Item 1 ` — ` array<not specified> ` & [` Point3 `](#input-json-schema-type-point3)
            - ` allOf 1 ` — ` array<not specified> `
            - ` allOf 2 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` Direction3 `](#input-json-schema-type-direction3)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` JointValue `](#input-json-schema-type-jointvalue)
- ` anyOf 2 ` — ` null `

### Structure: ` picks `

- ` Array item ` — [` BorePick `](#input-json-schema-type-borepick)

### Structure: ` placements `

- ` Array item ` — [` PartPlacement `](#input-json-schema-type-partplacement)

### Structure: ` point `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BorePick

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) | Yes |  |  |
| ` type ` | [` BorePickKind `](#input-json-schema-type-borepickkind) | Yes |  |  |


#### Input JSON Schema type BorePickKind

` string `

enum: ` ["edge", "face"] `


#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type JointValue

` number ` \| ` string `

A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as "width / 2" or "30 deg".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type MoveMatrix

` array ` of (` number `) \| ` array ` of (` number `) \| ` array ` of (` array ` of (` number `))

A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 12 `; maxItems: ` 12 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` array ` of (` number `): minItems: ` 16 `; maxItems: ` 16 `
    - ` Array item ` — ` number `
- ` anyOf 3 ` — ` array ` of (` array ` of (` number `)): minItems: ` 3 `; maxItems: ` 4 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` number `

#### Input JSON Schema type PartPlacement

` object `

One free pose of \`parts.insert\`'s \`placements\`: \`point\` with \`direction?\` and \`x\_axis?\`, or a \`matrix\`, in the parent component's frame.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No | The way the part's +Z points, from the shank's tip toward the head (default \`\[0, 0, 1\]\`); non-zero. |  |
| ` matrix ` | [` MoveMatrix `](#input-json-schema-type-movematrix) \| ` null ` | No | Instead of \`point\`, \`direction\` and \`x\_axis\`: the whole pose as a rigid row-major 3x4 or 4x4 matrix, as \`occurrence.move\`'s \`to\_matrix\` takes it. |  |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | Where the part's seating plane's centre (its origin) goes. |  |
| ` x_axis ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No | The way the part's +X points, which sets its turn about \`direction\` (only its part across \`direction\` counts; not parallel to it). Default: the shortest turn from +Z to \`direction\`, as \`point\` places a single part. |  |


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "BorePick": {
      "properties": {
        "body": {
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "point": {
          "$ref": "#/$defs/Point3"
        },
        "type": {
          "$ref": "#/$defs/BorePickKind"
        }
      },
      "required": [
        "type",
        "body",
        "index",
        "point"
      ],
      "type": "object"
    },
    "BorePickKind": {
      "enum": [
        "edge",
        "face"
      ],
      "type": "string"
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
    "JointValue": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "type": "string"
        }
      ],
      "description": "A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as \"width / 2\" or \"30 deg\"."
    },
    "MoveMatrix": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 12,
          "minItems": 12,
          "type": "array"
        },
        {
          "items": {
            "type": "number"
          },
          "maxItems": 16,
          "minItems": 16,
          "type": "array"
        },
        {
          "items": {
            "items": {
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "maxItems": 4,
          "minItems": 3,
          "type": "array"
        }
      ],
      "description": "A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4."
    },
    "PartPlacement": {
      "additionalProperties": false,
      "description": "One free pose of `parts.insert`'s `placements`: `point` with `direction?` and `x_axis?`, or a\n`matrix`, in the parent component's frame.",
      "properties": {
        "direction": {
          "anyOf": [
            {
              "$ref": "#/$defs/Direction3"
            },
            {
              "type": "null"
            }
          ],
          "description": "The way the part's +Z points, from the shank's tip toward the head (default `[0, 0, 1]`);\nnon-zero."
        },
        "matrix": {
          "anyOf": [
            {
              "$ref": "#/$defs/MoveMatrix"
            },
            {
              "type": "null"
            }
          ],
          "description": "Instead of `point`, `direction` and `x_axis`: the whole pose as a rigid row-major 3x4 or\n4x4 matrix, as `occurrence.move`'s `to_matrix` takes it."
        },
        "point": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "type": "null"
            }
          ],
          "description": "Where the part's seating plane's centre (its origin) goes."
        },
        "x_axis": {
          "anyOf": [
            {
              "$ref": "#/$defs/Direction3"
            },
            {
              "type": "null"
            }
          ],
          "description": "The way the part's +X points, which sets its turn about `direction` (only its part across\n`direction` counts; not parallel to it). Default: the shortest turn from +Z to\n`direction`, as `point` places a single part."
        }
      },
      "type": "object"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Insert a standard part as a new component: seated in holes with a rigid joint each (`at`),\nplaced at a point (`point`) or at many (`placements`), or at the origin. One undo step.",
  "properties": {
    "at": {
      "anyOf": [
        {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "items": {
                "$ref": "#/$defs/Point3"
              },
              "maxItems": 1000,
              "prefixItems": [
                {
                  "allOf": [
                    {
                      "type": "array"
                    },
                    {
                      "$ref": "#/$defs/Point3"
                    }
                  ]
                }
              ],
              "type": "array"
            }
          ],
          "description": "A point on a hole's rim or wall, or a list of them (one per hole, at most 1000): the part seats on each hole's face with a rigid joint."
        },
        {
          "type": "null"
        }
      ]
    },
    "auto_length": {
      "default": null,
      "description": "A screw's length from the stack of its hole (default false; `length` wins when given):\nwith `at`, the coaxial bores under each picked rim are measured (clamped plates with\nclearance holes, then a tapped hole) and the shortest standard length that engages the\ntapped layer by `min_engagement_d` diameters without passing a blind tapped hole's floor\nless two thread pitches (bottoming clearance) is taken. The engagement is capped at the\ntapped layer's depth, with a warning. With no tapped layer and `through_bolt`, it clears a\nnut and two thread pitches.\nWhen nothing fits, the default length stays and `warnings` says why. A boolean rather\nthan `length: \"auto\"`, which `length`'s number contract (shared with `parts.resize`)\nwould refuse.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction3"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `point`: the direction the part's +Z turns to (default +Z), a non-zero `[x, y, z]`."
    },
    "family": {
      "description": "The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, pan_head_screw, hex_bolt, hex_nut, hex_nut_thin (ISO 4035; also taken\nas iso_4035), coupling_nut (DIN 6334; also taken as din_6334),\nhex_nut_flange (ISO 4161; also taken as iso_4161 or flange_nut),\nwasher, set_screw, dowel_pin, parallel_pin_unhardened (ISO 2338; also taken as iso_2338),\nbearing, hex_bolt_gost, socket_head_cap_screw_gost, set_screw_gost, hex_nut_gost,\nhex_nut_thin_gost, washer_gost, washer_large_gost, dowel_pin_gost, hex_cap_screw_inch,\nsocket_head_cap_screw_inch, button_head_cap_screw_inch, countersunk_socket_screw_inch (82°),\nset_screw_cup_inch, hex_nut_inch, machine_screw_nut_inch, washer_sae, washer_uss,\nlock_washer_inch, washer_narrow (ISO 7092 / DIN 433; also taken as iso_7092, din_433 or\nnarrow_washer), washer_large (ISO 7093-1 / DIN 9021; also taken as iso_7093, din_9021 or\nfender_washer), washer_extra_large (ISO 7094; also taken as iso_7094), wood_screw or tee_nut.",
      "type": "string"
    },
    "flip": {
      "default": null,
      "description": "Turn the part over from the way it is placed: with `at`, head into the material and shank\nout of the face; with `point`, its +Z against `direction`; with `placements`, each turned\nover about its own X axis, its +X kept (default false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "grade": {
      "default": null,
      "description": "The material it is made in, one of the family's own (`materials` in `parts.library`: `8.8`,\n`10.9`, `12.9`, `A2`, `A4`, `Aluminium` for a threaded part and a washer, `Steel`, `A1`,\n`A4` for a pin), saved as a part property and added to the name the insert gives it\n(`Socket Head Cap Screw M3x20 A2`). Left out: the name keeps to the size.",
      "type": [
        "string",
        "null"
      ]
    },
    "hardness_class": {
      "default": null,
      "description": "For an ISO plain washer (`washer`, `washer_narrow`): its hardness class, `200 HV`, `300 HV`\nor `380 HV`, saved as a part property. Left out: none is recorded.",
      "enum": [
        "200 HV",
        "300 HV",
        "380 HV",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "length": {
      "default": null,
      "description": "For screws, bolts, set screws, pins and wood screws: the length in mm, inch parts too (default: a standard length near 2.5 diameters); for a tee nut, its overall height, one of its size's (default: the lowest).",
      "exclusiveMinimum": 0,
      "maximum": 2000,
      "type": [
        "number",
        "null"
      ]
    },
    "material": {
      "default": null,
      "description": "Physical material for the generated solid (default: \"Steel\").",
      "type": [
        "string",
        "null"
      ]
    },
    "min_engagement_d": {
      "default": null,
      "description": "With `auto_length`: the thread's engagement as a multiple of the nominal diameter\n(above 0, at most 10; default 1.5).",
      "exclusiveMinimum": 0,
      "maximum": 10,
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The component's name (default: the part's, such as `Socket Head Cap Screw M6x20`).",
      "type": [
        "string",
        "null"
      ]
    },
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointValue"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `at` or `picks`: how far each part is moved out of its face along the hole, in mm, negative into the hole.\nIt is its joint's offset, so an expression makes the part follow the parameters it names."
    },
    "parent": {
      "default": null,
      "description": "The component the new part goes inside, by id or name (default: the active component).\nIts placements (`point`, `placements`) are in this component's frame.",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "picks": {
      "description": "Structured face or edge selections on bore walls, countersinks, their rims, or flat faces\n(at most 1000). Preserves the exact picked surface when coordinates would be ambiguous.\nMutually exclusive with `at`.",
      "items": {
        "$ref": "#/$defs/BorePick"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": [
        "array",
        "null"
      ]
    },
    "placements": {
      "description": "Many free poses at once: one component, placed once per item (at most 1000), with no\njoints, in the parent component's frame. Each item is `{point, direction?, x_axis?}` or\n`{matrix}`. Not with `at`, `picks`, `point` or `direction`.",
      "items": {
        "$ref": "#/$defs/PartPlacement"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": [
        "array",
        "null"
      ]
    },
    "point": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "Without `at`: where the part's origin goes, with no joint."
    },
    "property_class": {
      "default": null,
      "description": "For a screw or bolt: its property class (ISO 898-1), saved as a part property. A washer\nof 200 HV under a screw of 10.9 or 12.9 makes the insert warn.",
      "enum": [
        "4.6",
        "4.8",
        "5.6",
        "5.8",
        "6.8",
        "8.8",
        "9.8",
        "10.9",
        "12.9",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "size": {
      "default": null,
      "description": "The size, as `parts.library` lists it: `M6`, `M10x1` with one of the size's `fine_pitches`\n(hex_bolt, hex_nut, socket_head_cap_screw), `608` or `683ZZ` for a bearing, `1/2-13 UNC` or\n`#10-32 UNF` for an inch screw or nut, `1/2` or `#10` for an inch washer, `4` for a wood screw. Left out with `at` or\n`picks`: the size the first picked hole was made for.",
      "type": [
        "string",
        "null"
      ]
    },
    "thread": {
      "default": null,
      "description": "For a part with a metric thread: `cosmetic` (default: recorded on the face, the body\nunchanged) or `modeled` (cut into the body over the standard's thread length from the tip,\nthe start chamfered; slower, and refused past 80 turns).",
      "type": [
        "string",
        "null"
      ]
    },
    "through_bolt": {
      "default": null,
      "description": "With `auto_length`: with no tapped layer, size the screw for a nut (its height) and two\nthread pitches of protrusion (default false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "washer_thickness_mm": {
      "default": null,
      "description": "With `auto_length`: the thickness in mm of washers under the head that are NOT placed in\nthe model (0 to 100, default 0). A pick on a placed washer already counts it, and this is\nthen ignored with a warning.",
      "format": "double",
      "maximum": 100.0,
      "minimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "family"
  ],
  "title": "PartsInsertParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parts.insert\` and \`parts.fastener\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The new component's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The component's name. |  |
| ` occurrence ` | ` integer ` | Yes | Its first occurrence's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` size ` | ` string ` | Yes | The size it was made in. |  |
| ` directions ` | ` array ` of (` array ` of (` number `)) | No | The way each placement's head points (its +Z, from the shank's tip toward the head), in world coordinates and in pick order: the direction that was chosen. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` grade ` | ` string \| null ` | No | The material it was made in, when one was given. |  |
| ` hardness_class ` | ` string \| null ` | No | The washer's hardness class (\`200 HV\`, \`300 HV\` or \`380 HV\`), when one was given. |  |
| ` joint ` | ` integer \| null ` | No | With \`at\`: the first hole's joint. | minimum: ` 0 `; format: ` "uint64" ` |
| ` joints ` | ` array \| null ` | No | With \`at\`: a joint per hole, in pick order. |  |
| ` length_mm ` | ` number \| null ` | No | Non-blocking notes on what was placed: a washer under 300 HV with a screw of property class 10.9 or 12.9. Left out when there are none. With \`auto\_length\`: the length it chose, in mm (left out when none was). | format: ` "double" ` |
| ` occurrences ` | ` array \| null ` | No | With \`at\` or \`picks\`: an occurrence per hole, in pick order; with \`placements\`: one per placement, in order. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` property_class ` | ` string \| null ` | No | The screw's property class, when one was given. |  |
| ` thread ` | ` string \| null ` | No | How its thread was made (\`cosmetic\` or \`modeled\`), for a part with a metric thread. |  |
| ` warnings ` | ` array ` of (` string `) | No | With \`auto\_length\`: what kept it from a length, or from the engagement asked for. |  |


### Structure: ` directions `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` joints `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` occurrences `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parts.insert` and `parts.fastener` return.",
  "properties": {
    "component": {
      "description": "The new component's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "directions": {
      "description": "The way each placement's head points (its +Z, from the shank's tip toward the head), in\nworld coordinates and in pick order: the direction that was chosen.",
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
    "grade": {
      "description": "The material it was made in, when one was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "hardness_class": {
      "description": "The washer's hardness class (`200 HV`, `300 HV` or `380 HV`), when one was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "joint": {
      "description": "With `at`: the first hole's joint.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "joints": {
      "description": "With `at`: a joint per hole, in pick order.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "length_mm": {
      "description": "Non-blocking notes on what was placed: a washer under 300 HV with a screw of property\nclass 10.9 or 12.9. Left out when there are none.\nWith `auto_length`: the length it chose, in mm (left out when none was).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The component's name.",
      "type": "string"
    },
    "occurrence": {
      "description": "Its first occurrence's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "occurrences": {
      "description": "With `at` or `picks`: an occurrence per hole, in pick order; with `placements`: one per\nplacement, in order.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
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
    "property_class": {
      "description": "The screw's property class, when one was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "size": {
      "description": "The size it was made in.",
      "type": "string"
    },
    "thread": {
      "description": "How its thread was made (`cosmetic` or `modeled`), for a part with a metric thread.",
      "type": [
        "string",
        "null"
      ]
    },
    "warnings": {
      "description": "With `auto_length`: what kept it from a length, or from the engagement asked for.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "component",
    "occurrence",
    "size",
    "name"
  ],
  "title": "InsertedPart",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
family (socket_head_cap_screw | button_head_cap_screw | countersunk_socket_screw | pan_head_screw | hex_bolt | hex_nut | hex_nut_thin | coupling_nut | hex_nut_flange | washer | set_screw | dowel_pin | parallel_pin_unhardened | bearing | shoulder_screw | hex_bolt_gost | socket_head_cap_screw_gost | set_screw_gost | set_screw_cone | set_screw_dog | hex_nut_gost | hex_nut_thin_gost | washer_gost | washer_large_gost | dowel_pin_gost | hex_cap_screw_inch | socket_head_cap_screw_inch | button_head_cap_screw_inch | countersunk_socket_screw_inch | set_screw_cup_inch | hex_nut_inch | machine_screw_nut_inch | washer_sae | washer_uss | lock_washer_inch | washer_narrow | washer_large | washer_extra_large, also iso_7092, din_433, narrow_washer, iso_7093, din_9021, fender_washer, iso_7094, din_6334, iso_4035, iso_4161, iso_2338 | wood_screw | tee_nut); size? ("M6", "M10x1" with a fine pitch parts.library lists under fine_pitches (hex_bolt, hex_nut, socket_head_cap_screw), "608" or "683ZZ" for bearings, "1/2-13 UNC" for inch screws and nuts, "#10-32 UNF" for the number sizes, "1/2" for inch washers, "4" for a 4 mm wood screw; left out with at or picks: the size the first picked hole was made for — the screw the hole is tapped for, or the bolt a clearance hole's feature was made for while the hole is ISO 273's for it, whatever allowance widened it, else the largest that fits it, "parts.hole_size" asks the same); length? (mm, inch parts too; screws, bolts, set screws, pins, wood screws; a tee nut's overall height, one of its size's; default a standard length near 2.5 d, a tee nut's lowest height); at?: [x,y,z] on a hole's rim or wall (the part seats on the hole's face with a rigid joint, head on the picked face and shank into the hole, whichever way the face points; a countersunk screw picked anywhere on a countersink, its rim or its cone, seats on the hole's axis with its head in the countersink) or on a flat face (seated at that point, head out of the face), or a list of them (one component, placed and seated once per pick) | point?: [x,y,z] with direction?: [x,y,z] (no joint: the part's seating plane, under a head or the bottom of a nut, washer or bearing, the top of a set screw, pin or countersunk head, goes to point, and direction is its +z, from the shank's tip toward the head; default [0,0,1], head up, shank down -z) | placements?: up to 1000 free poses, each {point: [x,y,z], direction?: [x,y,z] (as point's), x_axis?: [x,y,z] (the part's +x, setting its turn about direction; default: the shortest turn from +z)} or {matrix: a rigid row-major 3x4 or 4x4, as occurrence.move's to_matrix} (one component placed once per pose, no joints: many copies in one undo step and one evaluation); parent?: component id|name the new part goes inside (default: the active component; point and placements are in its frame); flip?: bool (default false: turned over, head into the material with at, +z against direction with point; each of placements turned over about its own x axis, its +x kept); material?: physical material (default "Steel"); hardness_class?: "200 HV" | "300 HV" | "380 HV" (washer, washer_narrow, washer_large: saved as a part property; a washer under 300 HV under a property class 10.9 or 12.9 screw adds a warning); property_class?: "4.6" … "12.9" (ISO 898-1, metric only) (screws and bolts: saved as a part property); grade?: the material it is made in, one of the family's own (parts.library: materials): "8.8" (the default when the dialog inserts), "10.9", "12.9", "A2", "A4" or "Aluminium" for a screw, bolt, nut or washer, "Steel", "A1" or "A4" for a pin, none for a bearing (saved as a part property, and added to the name the insert gives it); name?; thread?: for a part with a metric thread, cosmetic (default: recorded on the face, the body unchanged) | modeled (cut into the body over the standard's thread length from the tip, the start chamfered; slower, and refused past 80 turns); offset?: mm or an expression, with at or picks: how far the part is moved out of the face along its hole, negative into it; auto_length?: bool (default false; with at, and no length: measure the stack of coaxial holes under each picked rim and take the shortest standard length that engages the tapped layer min_engagement_d? nominal diameters (default 1.5; capped at the tapped layer's depth, with a warning) without passing a blind tapped hole's floor less two thread pitches (bottoming clearance), or, with no thread, with through_bolt?: bool, clears a nut and two pitches; washer_thickness_mm? (default 0) is the thickness of a washer not placed in the model, added under the head (ignored, with a warning, when the pick is on a placed washer); when nothing fits the default length stays and warnings says why) → component, occurrence, thread? (how the thread was made, for a part with a metric thread), joint?, directions (each placement's head direction in the world, the one chosen), and with at: occurrences, joints (one per pick, in pick order), with placements: occurrences (one per pose, in order); hardness_class?, property_class?, grade?, length_mm?, warnings? (non-blocking)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "fastener",
  "id": "parts.insert",
  "label": "Insert Part",
  "panel": "",
  "params": "family (socket_head_cap_screw | button_head_cap_screw | countersunk_socket_screw | pan_head_screw | hex_bolt | hex_nut | hex_nut_thin | coupling_nut | hex_nut_flange | washer | set_screw | dowel_pin | parallel_pin_unhardened | bearing | shoulder_screw | hex_bolt_gost | socket_head_cap_screw_gost | set_screw_gost | set_screw_cone | set_screw_dog | hex_nut_gost | hex_nut_thin_gost | washer_gost | washer_large_gost | dowel_pin_gost | hex_cap_screw_inch | socket_head_cap_screw_inch | button_head_cap_screw_inch | countersunk_socket_screw_inch | set_screw_cup_inch | hex_nut_inch | machine_screw_nut_inch | washer_sae | washer_uss | lock_washer_inch | washer_narrow | washer_large | washer_extra_large, also iso_7092, din_433, narrow_washer, iso_7093, din_9021, fender_washer, iso_7094, din_6334, iso_4035, iso_4161, iso_2338 | wood_screw | tee_nut); size? (\"M6\", \"M10x1\" with a fine pitch parts.library lists under fine_pitches (hex_bolt, hex_nut, socket_head_cap_screw), \"608\" or \"683ZZ\" for bearings, \"1/2-13 UNC\" for inch screws and nuts, \"#10-32 UNF\" for the number sizes, \"1/2\" for inch washers, \"4\" for a 4 mm wood screw; left out with at or picks: the size the first picked hole was made for — the screw the hole is tapped for, or the bolt a clearance hole's feature was made for while the hole is ISO 273's for it, whatever allowance widened it, else the largest that fits it, \"parts.hole_size\" asks the same); length? (mm, inch parts too; screws, bolts, set screws, pins, wood screws; a tee nut's overall height, one of its size's; default a standard length near 2.5 d, a tee nut's lowest height); at?: [x,y,z] on a hole's rim or wall (the part seats on the hole's face with a rigid joint, head on the picked face and shank into the hole, whichever way the face points; a countersunk screw picked anywhere on a countersink, its rim or its cone, seats on the hole's axis with its head in the countersink) or on a flat face (seated at that point, head out of the face), or a list of them (one component, placed and seated once per pick) | point?: [x,y,z] with direction?: [x,y,z] (no joint: the part's seating plane, under a head or the bottom of a nut, washer or bearing, the top of a set screw, pin or countersunk head, goes to point, and direction is its +z, from the shank's tip toward the head; default [0,0,1], head up, shank down -z) | placements?: up to 1000 free poses, each {point: [x,y,z], direction?: [x,y,z] (as point's), x_axis?: [x,y,z] (the part's +x, setting its turn about direction; default: the shortest turn from +z)} or {matrix: a rigid row-major 3x4 or 4x4, as occurrence.move's to_matrix} (one component placed once per pose, no joints: many copies in one undo step and one evaluation); parent?: component id|name the new part goes inside (default: the active component; point and placements are in its frame); flip?: bool (default false: turned over, head into the material with at, +z against direction with point; each of placements turned over about its own x axis, its +x kept); material?: physical material (default \"Steel\"); hardness_class?: \"200 HV\" | \"300 HV\" | \"380 HV\" (washer, washer_narrow, washer_large: saved as a part property; a washer under 300 HV under a property class 10.9 or 12.9 screw adds a warning); property_class?: \"4.6\" … \"12.9\" (ISO 898-1, metric only) (screws and bolts: saved as a part property); grade?: the material it is made in, one of the family's own (parts.library: materials): \"8.8\" (the default when the dialog inserts), \"10.9\", \"12.9\", \"A2\", \"A4\" or \"Aluminium\" for a screw, bolt, nut or washer, \"Steel\", \"A1\" or \"A4\" for a pin, none for a bearing (saved as a part property, and added to the name the insert gives it); name?; thread?: for a part with a metric thread, cosmetic (default: recorded on the face, the body unchanged) | modeled (cut into the body over the standard's thread length from the tip, the start chamfered; slower, and refused past 80 turns); offset?: mm or an expression, with at or picks: how far the part is moved out of the face along its hole, negative into it; auto_length?: bool (default false; with at, and no length: measure the stack of coaxial holes under each picked rim and take the shortest standard length that engages the tapped layer min_engagement_d? nominal diameters (default 1.5; capped at the tapped layer's depth, with a warning) without passing a blind tapped hole's floor less two thread pitches (bottoming clearance), or, with no thread, with through_bolt?: bool, clears a nut and two pitches; washer_thickness_mm? (default 0) is the thickness of a washer not placed in the model, added under the head (ignored, with a warning, when the pick is on a placed washer); when nothing fits the default length stays and warnings says why) → component, occurrence, thread? (how the thread was made, for a part with a metric thread), joint?, directions (each placement's head direction in the world, the one chosen), and with at: occurrences, joints (one per pick, in pick order), with placements: occurrences (one per pose, in order); hardness_class?, property_class?, grade?, length_mm?, warnings? (non-blocking)",
  "ribbon": [
    {
      "group": "Library",
      "in_menu": true,
      "label": "Insert Part",
      "tab": "Insert"
    }
  ],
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | input: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified, output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified, output: modified |
| 0.49.0 | metadata changed | input: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | metadata changed | input: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
