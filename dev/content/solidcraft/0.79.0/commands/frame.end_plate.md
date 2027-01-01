{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "frame.end_plate",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/frame.end_plate.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/frame.end_plate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/frame.end_plate.json)

## Input JSON Schema

The keys \`features::add\_feature\` reads for every feature command, whatever else it takes: the feature's name, the new bodies' names and the bodies taking part. A feature command's parameters include it with \`\`\`ignore #\[serde(flatten, deserialize\_with = "feature\_common")\] pub common: FeatureCommon, \`\`\` Two keys \`add\_feature\` also reads aren't here. \`targets\` it reads only for primitives; the other commands that read it are the ones that combine bodies. \`operation\` it reads for every feature (a cut where the active component has no bodies takes part in all of them), but only the commands that combine bodies take one; those declare it with their own type (\[\`OperationParam\`\] or \[\`ExtrudeOperation\`\]), and for the rest it is a caller's mistake.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` faces ` | ` array ` of ([` EndPick `](#input-json-schema-type-endpick)) | Yes | The member ends to fit, each a planar end face of a frame member. | minItems: ` 1 `; maxItems: ` 256 ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` bolt ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The bolt diameter (default 16). |  |
| ` direction ` | [` Direction `](#input-json-schema-type-direction) \| ` null ` | No | Default inward: the member is cut back by the plates' thickness. |  |
| ` face_plate ` | [` FacePlateParams `](#input-json-schema-type-faceplateparams) \| ` null ` | No | Default: none. |  |
| ` holes ` | ` array ` of ([` HoleParams `](#input-json-schema-type-holeparams)) | No |  | maxItems: ` 64 ` |
| ` mark ` | ` string \| null ` | No | The type's mark (default: the next free \`EP-n\`). | default: ` null `; minLength: ` 1 `; maxLength: ` 64 ` |
| ` mating ` | [` MatingParams `](#input-json-schema-type-matingparams) \| ` null ` | No | Default none; a redefine that leaves it out keeps the type's, unless it gives a face plate. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` plate ` | [` PlateParams `](#input-json-schema-type-plateparams) \| ` null ` | No | Default: the section's bounding box and 20 mm all round, 10 mm thick. |  |
| ` slot ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The end plate's slot length, centre to centre (default 0: round holes). |  |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` bolt `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` Direction `](#input-json-schema-type-direction)
- ` anyOf 2 ` — ` null `

### Structure: ` face_plate `

- ` anyOf 1 ` — [` FacePlateParams `](#input-json-schema-type-faceplateparams)
- ` anyOf 2 ` — ` null `

### Structure: ` faces `

- ` Array item ` — [` EndPick `](#input-json-schema-type-endpick)

### Structure: ` holes `

- ` Array item ` — [` HoleParams `](#input-json-schema-type-holeparams)

### Structure: ` mating `

- ` anyOf 1 ` — [` MatingParams `](#input-json-schema-type-matingparams)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` plate `

- ` anyOf 1 ` — [` PlateParams `](#input-json-schema-type-plateparams)
- ` anyOf 2 ` — ` null `

### Structure: ` slot `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ChamfersParams

` object `

A plate's chamfers (default 0: none).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bottom ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The Top Chamfer: the outline's edges on the member side, the face welded to the member. |  |
| ` corner ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The four corners, 45°. |  |
| ` hole_bottom ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The Hole Top Chamfer: the holes' edges on the member side. |  |
| ` hole_top ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The Hole Bottom Chamfer: the holes' edges on the face away from the member. |  |
| ` top ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The Bottom Chamfer: the outline's edges on the face away from the member, towards the beam it bolts to (named \`top\` in older files). |  |


#### Input JSON Schema type Direction

` "outward" ` \| ` "inward" `



- ` oneOf 1 ` — ` "outward" `: Past the end: the frame gets longer by the thickness.
- ` oneOf 2 ` — ` "inward" `: Into the member, which is cut back by the thickness.

#### Input JSON Schema type EndPick

` object `

A member end picked in the view (a face pick, as End Cap's), and its number in the plate names (\`EP-1.3\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) | Yes |  |  |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` number ` | ` integer \| null ` | No | The end's number; default: one past the highest the type has. | default: ` null `; minimum: ` 1 `; maximum: ` 1000000 `; format: ` "uint32" ` |
| ` path ` | ` array \| null ` | No |  | default: ` null `; maxItems: ` 64 ` |
| ` turn ` | ` number \| null ` | No | How far the end's plates are turned in their plane about the profile's centre, in degrees, anticlockwise seen from outside the member (default 0; 180 flips them). The member doesn't move. | default: ` null `; minimum: ` -3600.0 `; maximum: ` 3600.0 `; format: ` "double" ` |


#### Input JSON Schema type FacePlateParams

` object `

The face plate: the end plate's fields, its own, and its own slot length.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` x0 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` x1 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` y0 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` y1 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` chamfer ` | [` ChamfersParams `](#input-json-schema-type-chamfersparams) \| ` null ` | No |  |  |
| ` edge_limit ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing and the checks (default 0). |  |
| ` hole ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The hole diameter; default: the end plate's. |  |
| ` slot ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The slot length, centre to centre (default 0: round holes). |  |


#### Input JSON Schema type HoleParams

` object `

A hole's centre on the plates, and whether its slot runs along y.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` x ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` y ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` vertical ` | ` boolean ` | No |  | default: ` false ` |


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type MatingParams

` object `

The Mating Surface: holes cut through the member face each end plate bolts to, at the plate's hole positions.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hole ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The hole diameter; default (or null): the end plate's. |  |
| ` hole_bottom ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The chamfer where the hole leaves the member (default 0). |  |
| ` hole_top ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The chamfer on the face against the end plate (default 0). |  |
| ` slot ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The slot length, centre to centre (default 0: round holes). |  |


#### Input JSON Schema type PlateParams

` object `

The end plate: its outline from the profile's centre along its x and y, thickness, hole diameter and chamfers.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` x0 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` x1 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` y0 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` y1 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` chamfer ` | [` ChamfersParams `](#input-json-schema-type-chamfersparams) \| ` null ` | No |  |  |
| ` edge_limit ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing and the checks (default 0). |  |
| ` hole ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The hole diameter; default: the bolt's clearance (ISO 273 medium below M12, the bolt + 2 mm from M12). |  |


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

````json
{
  "$defs": {
    "ChamfersParams": {
      "additionalProperties": false,
      "description": "A plate's chamfers (default 0: none).",
      "properties": {
        "bottom": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The Top Chamfer: the outline's edges on the member side, the face welded to the member."
        },
        "corner": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The four corners, 45°."
        },
        "hole_bottom": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The Hole Top Chamfer: the holes' edges on the member side."
        },
        "hole_top": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The Hole Bottom Chamfer: the holes' edges on the face away from the member."
        },
        "top": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The Bottom Chamfer: the outline's edges on the face away from the member, towards the beam\nit bolts to (named `top` in older files)."
        }
      },
      "type": "object"
    },
    "Direction": {
      "oneOf": [
        {
          "const": "outward",
          "description": "Past the end: the frame gets longer by the thickness.",
          "type": "string"
        },
        {
          "const": "inward",
          "description": "Into the member, which is cut back by the thickness.",
          "type": "string"
        }
      ]
    },
    "EndPick": {
      "additionalProperties": false,
      "description": "A member end picked in the view (a face pick, as End Cap's), and its number in the plate names\n(`EP-1.3`).",
      "properties": {
        "body": {
          "type": "string"
        },
        "face": {
          "$ref": "#/$defs/Point3"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "number": {
          "default": null,
          "description": "The end's number; default: one past the highest the type has.",
          "format": "uint32",
          "maximum": 1000000,
          "minimum": 1,
          "type": [
            "integer",
            "null"
          ]
        },
        "path": {
          "default": null,
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 64,
          "type": [
            "array",
            "null"
          ]
        },
        "turn": {
          "default": null,
          "description": "How far the end's plates are turned in their plane about the profile's centre, in degrees,\nanticlockwise seen from outside the member (default 0; 180 flips them). The member doesn't move.",
          "format": "double",
          "maximum": 3600.0,
          "minimum": -3600.0,
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "face",
        "body",
        "index"
      ],
      "type": "object"
    },
    "FacePlateParams": {
      "additionalProperties": false,
      "description": "The face plate: the end plate's fields, its own, and its own slot length.",
      "properties": {
        "chamfer": {
          "anyOf": [
            {
              "$ref": "#/$defs/ChamfersParams"
            },
            {
              "type": "null"
            }
          ]
        },
        "edge_limit": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing\nand the checks (default 0)."
        },
        "hole": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The hole diameter; default: the end plate's."
        },
        "slot": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The slot length, centre to centre (default 0: round holes)."
        },
        "thickness": {
          "$ref": "#/$defs/LengthExpr"
        },
        "x0": {
          "$ref": "#/$defs/LengthExpr"
        },
        "x1": {
          "$ref": "#/$defs/LengthExpr"
        },
        "y0": {
          "$ref": "#/$defs/LengthExpr"
        },
        "y1": {
          "$ref": "#/$defs/LengthExpr"
        }
      },
      "required": [
        "x0",
        "x1",
        "y0",
        "y1",
        "thickness"
      ],
      "type": "object"
    },
    "HoleParams": {
      "additionalProperties": false,
      "description": "A hole's centre on the plates, and whether its slot runs along y.",
      "properties": {
        "vertical": {
          "default": false,
          "type": "boolean"
        },
        "x": {
          "$ref": "#/$defs/LengthExpr"
        },
        "y": {
          "$ref": "#/$defs/LengthExpr"
        }
      },
      "required": [
        "x",
        "y"
      ],
      "type": "object"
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
    "MatingParams": {
      "additionalProperties": false,
      "description": "The Mating Surface: holes cut through the member face each end plate bolts to, at the plate's\nhole positions.",
      "properties": {
        "hole": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The hole diameter; default (or null): the end plate's."
        },
        "hole_bottom": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The chamfer where the hole leaves the member (default 0)."
        },
        "hole_top": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The chamfer on the face against the end plate (default 0)."
        },
        "slot": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The slot length, centre to centre (default 0: round holes)."
        }
      },
      "type": "object"
    },
    "PlateParams": {
      "additionalProperties": false,
      "description": "The end plate: its outline from the profile's centre along its x and y, thickness, hole\ndiameter and chamfers.",
      "properties": {
        "chamfer": {
          "anyOf": [
            {
              "$ref": "#/$defs/ChamfersParams"
            },
            {
              "type": "null"
            }
          ]
        },
        "edge_limit": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing\nand the checks (default 0)."
        },
        "hole": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "The hole diameter; default: the bolt's clearance (ISO 273 medium below M12, the bolt + 2 mm from M12)."
        },
        "thickness": {
          "$ref": "#/$defs/LengthExpr"
        },
        "x0": {
          "$ref": "#/$defs/LengthExpr"
        },
        "x1": {
          "$ref": "#/$defs/LengthExpr"
        },
        "y0": {
          "$ref": "#/$defs/LengthExpr"
        },
        "y1": {
          "$ref": "#/$defs/LengthExpr"
        }
      },
      "required": [
        "x0",
        "x1",
        "y0",
        "y1",
        "thickness"
      ],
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
  "description": "The keys `features::add_feature` reads for every feature command, whatever else it takes:\nthe feature's name, the new bodies' names and the bodies taking part. A feature command's\nparameters include it with\n\n```ignore\n#[serde(flatten, deserialize_with = \"feature_common\")]\npub common: FeatureCommon,\n```\n\nTwo keys `add_feature` also reads aren't here. `targets` it reads only for primitives; the\nother commands that read it are the ones that combine bodies. `operation` it reads for every\nfeature (a cut where the active component has no bodies takes part in all of them), but only\nthe commands that combine bodies take one; those declare it with their own type\n([`OperationParam`] or [`ExtrudeOperation`]), and for the rest it is a caller's mistake.",
  "properties": {
    "body_name": {
      "default": null,
      "description": "The new body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Names for the new bodies, in order."
    },
    "bolt": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bolt diameter (default 16)."
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction"
        },
        {
          "type": "null"
        }
      ],
      "description": "Default inward: the member is cut back by the plates' thickness."
    },
    "face_plate": {
      "anyOf": [
        {
          "$ref": "#/$defs/FacePlateParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Default: none."
    },
    "faces": {
      "description": "The member ends to fit, each a planar end face of a frame member.",
      "items": {
        "$ref": "#/$defs/EndPick"
      },
      "maxItems": 256,
      "minItems": 1,
      "type": "array"
    },
    "holes": {
      "items": {
        "$ref": "#/$defs/HoleParams"
      },
      "maxItems": 64,
      "type": "array"
    },
    "mark": {
      "default": null,
      "description": "The type's mark (default: the next free `EP-n`).",
      "maxLength": 64,
      "minLength": 1,
      "type": [
        "string",
        "null"
      ]
    },
    "mating": {
      "anyOf": [
        {
          "$ref": "#/$defs/MatingParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Default none; a redefine that leaves it out keeps the type's, unless it gives a face plate."
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "participants": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
    },
    "plate": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlateParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Default: the section's bounding box and 20 mm all round, 10 mm thick."
    },
    "slot": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The end plate's slot length, centre to centre (default 0: round holes)."
    }
  },
  "required": [
    "faces"
  ],
  "title": "EndPlateParams",
  "type": "object"
}
````

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`frame.end\_plate\` returns: a feature command's reply, with the ends it left out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` left_out ` | ` array ` of ([` LeftOut `](#output-json-schema-type-leftout)) | Yes |  |  |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` broken ` | ` array \| null ` | No | A fillet or chamfer made with \`after\` and \`allow\_errors: true\`: the later features it broke; empty when it broke none. Left out otherwise. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |
| ` sides ` | ` array ` of ([` BoundarySide `](#output-json-schema-type-boundaryside)) | No | A boundary surface's sides with g1 or g2, \`u\` before \`v\`: how the surface meets the faces beside each. Left out by every other feature, and where no side has either. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` left_out `

- ` Array item ` — [` LeftOut `](#output-json-schema-type-leftout)

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` picks `

- ` Array item ` — [` PickedEdge `](#output-json-schema-type-pickededge)

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Structure: ` sides `

- ` Array item ` — [` BoundarySide `](#output-json-schema-type-boundaryside)

### Referenced types

#### Output JSON Schema type BoundarySide

` object `

How one side of a boundary surface meets the faces beside it, measured on the surface as built.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body its edges are on. |  |
| ` continuity ` | ` string ` | Yes | The continuity asked for: g1 or g2. |  |
| ` curve ` | ` string ` | Yes | The curve: \`U1\` is the first of \`u\`, \`V2\` the second of \`v\`. |  |
| ` edges ` | ` array ` of ([` EdgeReport `](#output-json-schema-type-edgereport)) | Yes | Each of the curve's edges, as \`inspect.continuity\` reports a seam at its default stations and tolerances: the largest gap, angle and curvature difference, each with its place in the world. Of an edge that runs on past the surface's corners, the part between them. \`edge\` is the edge's index in \`body\`, or with \`operation: join\` in the joined body, where one edge can be several seams. |  |
| ` skipped ` | ` integer ` | Yes | Edges left out of the measurement. | minimum: ` 0 `; format: ` "uint" ` |
| ` unmeasured ` | ` integer ` | Yes | Edges that could not be measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BrokenFeature

` object `

A feature a move broke, which worked before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails now. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EdgeReport

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curvature_change_jump_per_mm2 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_change_rate_jump_per_mm3 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_jump_per_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` edge ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` gap_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` length_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` normal_angle_deg ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` order ` | ` string \| null ` | Yes | The highest continuity order met along the whole edge (\`g0\`…\`g4\`), null where the faces do not meet. |  |
| ` samples ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` verdict ` | [` Verdict `](#output-json-schema-type-verdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LeftOut

` object `

An end the command left out, by its place in \`faces\`, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Metric

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edge_fraction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PickedEdge

` object `

Where one edge pick of a fillet or chamfer landed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body the edge is on. |  |
| ` distance ` | ` number \| null ` | Yes | The distance from the pick to the edge, in mm; \`null\` where none is measured (a seam). | format: ` "double" ` |
| ` edge ` | ` string ` | Yes | The edge's name (as \`model.faces\` names its faces); empty when it has none. |  |
| ` index ` | ` integer ` | Yes | The edge's index in its body's edge order (as \`body\_topology\` lists them). | minimum: ` 0 `; format: ` "uint" ` |
| ` pick ` | ` array ` of (` number `) | Yes | The point picked. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Verdict

` string `

enum: ` ["smooth", "curvature_jump", "sharp", "gap"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoundarySide": {
      "description": "How one side of a boundary surface meets the faces beside it, measured on the surface as built.",
      "properties": {
        "body": {
          "description": "The body its edges are on.",
          "type": "string"
        },
        "continuity": {
          "description": "The continuity asked for: g1 or g2.",
          "type": "string"
        },
        "curve": {
          "description": "The curve: `U1` is the first of `u`, `V2` the second of `v`.",
          "type": "string"
        },
        "edges": {
          "description": "Each of the curve's edges, as `inspect.continuity` reports a seam at its default stations\nand tolerances: the largest gap, angle and curvature difference, each with its place in the\nworld. Of an edge that runs on past the surface's corners, the part between them. `edge` is\nthe edge's index in `body`, or with `operation: join` in the joined body, where one edge can\nbe several seams.",
          "items": {
            "$ref": "#/$defs/EdgeReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "description": "Edges left out of the measurement.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured": {
          "description": "Edges that could not be measured.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "curve",
        "body",
        "continuity",
        "edges",
        "skipped",
        "unmeasured"
      ],
      "type": "object"
    },
    "BrokenFeature": {
      "description": "A feature a move broke, which worked before.",
      "properties": {
        "error": {
          "description": "Why it fails now.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    },
    "EdgeReport": {
      "properties": {
        "curvature_change_jump_per_mm2": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_change_rate_jump_per_mm3": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_jump_per_mm": {
          "$ref": "#/$defs/Metric"
        },
        "edge": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "$ref": "#/$defs/Metric"
        },
        "length_mm": {
          "format": "double",
          "type": "number"
        },
        "normal_angle_deg": {
          "$ref": "#/$defs/Metric"
        },
        "order": {
          "description": "The highest continuity order met along the whole edge (`g0`…`g4`), null where the faces do\nnot meet.",
          "type": [
            "string",
            "null"
          ]
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "verdict": {
          "$ref": "#/$defs/Verdict"
        }
      },
      "required": [
        "edge",
        "length_mm",
        "samples",
        "gap_mm",
        "normal_angle_deg",
        "curvature_jump_per_mm",
        "curvature_change_jump_per_mm2",
        "curvature_change_rate_jump_per_mm3",
        "order",
        "verdict"
      ],
      "type": "object"
    },
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "description": "The text to show.",
          "type": "string"
        }
      },
      "required": [
        "message",
        "contact",
        "action"
      ],
      "type": "object"
    },
    "LeftOut": {
      "description": "An end the command left out, by its place in `faces`, and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "index",
        "reason"
      ],
      "type": "object"
    },
    "Metric": {
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "edge_fraction": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "at",
        "edge_fraction"
      ],
      "type": "object"
    },
    "NoticeAction": {
      "description": "A command a notice offers to run.",
      "properties": {
        "command": {
          "description": "The command's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "The action's label.",
          "type": "string"
        },
        "params": {
          "description": "Its parameters."
        }
      },
      "required": [
        "label",
        "command",
        "params"
      ],
      "type": "object"
    },
    "PickedEdge": {
      "description": "Where one edge pick of a fillet or chamfer landed.",
      "properties": {
        "body": {
          "description": "The body the edge is on.",
          "type": "string"
        },
        "distance": {
          "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edge": {
          "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "pick": {
          "description": "The point picked.",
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
        "pick",
        "body",
        "edge",
        "index",
        "distance"
      ],
      "type": "object"
    },
    "Verdict": {
      "enum": [
        "smooth",
        "curvature_jump",
        "sharp",
        "gap"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `frame.end_plate` returns: a feature command's reply, with the ends it left out.",
  "properties": {
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "broken": {
      "description": "A fillet or chamfer made with `after` and `allow_errors: true`: the later features it\nbroke; empty when it broke none. Left out otherwise.",
      "items": {
        "$ref": "#/$defs/BrokenFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "changed_bodies": {
      "description": "Bodies that were there before and now have other geometry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The component a feature made with `operation: new_component`. Left out otherwise.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "error": {
      "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "feature": {
      "description": "The new feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "left_out": {
      "items": {
        "$ref": "#/$defs/LeftOut"
      },
      "type": "array"
    },
    "ms": {
      "description": "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The new feature's name.",
      "type": "string"
    },
    "note": {
      "description": "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302).",
      "type": [
        "string",
        "null"
      ]
    },
    "notice": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureNotice"
        },
        {
          "type": "null"
        }
      ],
      "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "picks": {
      "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
      "items": {
        "$ref": "#/$defs/PickedEdge"
      },
      "type": "array"
    },
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sides": {
      "description": "A boundary surface's sides with g1 or g2, `u` before `v`: how the surface meets the faces\nbeside each. Left out by every other feature, and where no side has either.",
      "items": {
        "$ref": "#/$defs/BoundarySide"
      },
      "type": "array"
    },
    "warning": {
      "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "bodies",
    "created_bodies",
    "changed_bodies",
    "removed_bodies",
    "warning",
    "ms",
    "left_out"
  ],
  "title": "EndPlateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
faces: [{face:[x,y,z],body,index,path?,number?,turn?}] planar end faces of frame members, picked in world mm (1–256): any flat end, square or cut about one profile axis; the first that fits sets the type's profile and cut, and ends of another profile or cut, picked twice, or already on another Endplate Connector are left out (listed in the reply's left_out with the reason; none fitting is refused); number: the end's number in the plate names (default: one past the highest); turn: degrees the end's plates, their holes and mating holes are turned about the profile's centre, anticlockwise seen from outside the member (default 0; 180 flips them; the member stays); mark?: the type's mark (default the next EP-n no other type has and no body is called after); plate?: {x0,x1,y0,y1 (the outline from the profile's centre along its x and y), thickness, hole? (default the bolt's clearance: M4 4.5, M5 5.5, M6 6.6, M8 9, M10 11, M12 up the bolt + 2), edge_limit? (the Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing and the checks; default 0), chamfer?: {corner?, bottom? (the Top Chamfer: the member side, welded to it), top? (the Bottom Chamfer: the face away from the member), hole_bottom?, hole_top? (the same for the holes)}} (default: the bounding box of every end's section where its member meets the plate, and 20 mm all round, 10 thick, no chamfers); holes?: [{x,y,vertical?}] (at most 64, shared by both plates; vertical: the slot runs along y); bolt? (default 16); slot?: the end plate's slot length centre to centre (default 0: round holes); face_plate?: {plate's fields, slot?} (default none; hole defaults to the end plate's); mating?: {hole?, slot?, hole_top?, hole_bottom?} the Mating Surface: holes cut through the member face each end plate bolts to, found by itself per end (default none; hole defaults to the end plate's, the rest to 0; not with face_plate; a redefine that leaves it out keeps the type's unless it gives a face plate, null takes it off); direction?: outward|inward (default inward: the member is cut back by the plates' thickness; outward: the plates stand past the end). One end plate body per end, named `<mark>.<number>`, and `<mark>.<number> FP` for its face plate; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab) → left_out: [{index, reason}]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "end_plate",
  "id": "frame.end_plate",
  "label": "Endplate Connector",
  "panel": "CREATE",
  "params": "faces: [{face:[x,y,z],body,index,path?,number?,turn?}] planar end faces of frame members, picked in world mm (1–256): any flat end, square or cut about one profile axis; the first that fits sets the type's profile and cut, and ends of another profile or cut, picked twice, or already on another Endplate Connector are left out (listed in the reply's left_out with the reason; none fitting is refused); number: the end's number in the plate names (default: one past the highest); turn: degrees the end's plates, their holes and mating holes are turned about the profile's centre, anticlockwise seen from outside the member (default 0; 180 flips them; the member stays); mark?: the type's mark (default the next EP-n no other type has and no body is called after); plate?: {x0,x1,y0,y1 (the outline from the profile's centre along its x and y), thickness, hole? (default the bolt's clearance: M4 4.5, M5 5.5, M6 6.6, M8 9, M10 11, M12 up the bolt + 2), edge_limit? (the Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing and the checks; default 0), chamfer?: {corner?, bottom? (the Top Chamfer: the member side, welded to it), top? (the Bottom Chamfer: the face away from the member), hole_bottom?, hole_top? (the same for the holes)}} (default: the bounding box of every end's section where its member meets the plate, and 20 mm all round, 10 thick, no chamfers); holes?: [{x,y,vertical?}] (at most 64, shared by both plates; vertical: the slot runs along y); bolt? (default 16); slot?: the end plate's slot length centre to centre (default 0: round holes); face_plate?: {plate's fields, slot?} (default none; hole defaults to the end plate's); mating?: {hole?, slot?, hole_top?, hole_bottom?} the Mating Surface: holes cut through the member face each end plate bolts to, found by itself per end (default none; hole defaults to the end plate's, the rest to 0; not with face_plate; a redefine that leaves it out keeps the type's unless it gives a face plate, null takes it off); direction?: outward|inward (default inward: the member is cut back by the plates' thickness; outward: the plates stand past the end). One end plate body per end, named `<mark>.<number>`, and `<mark>.<number> FP` for its face plate; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab) → left_out: [{index, reason}]",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Endplate Connector",
      "tab": "Weldments"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "WELDMENTS"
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
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
