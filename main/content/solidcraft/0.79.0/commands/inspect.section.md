{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.section",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.section.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.section.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.section.json)

Section Analysis

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` boolean \| null ` | No | Add the plane to the section instead of replacing it (at most 6 planes). |  |
| ` at ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | World coordinate on a named plane's normal axis; mutually exclusive with offset. |  |
| ` box ` | [` SectionBoxParams `](#input-json-schema-type-sectionboxparams) \| ` null ` | No | Cut to a box: hide everything outside it. It is made of three slices, one square to each world axis, so it uses all 6 planes and stands alone. |  |
| ` clear ` | ` boolean \| null ` | No |  |  |
| ` flip ` | ` boolean \| null ` | No |  |  |
| ` folder ` | ` boolean \| null ` | No | The Analysis folder's eye: false hides the planes on show until true brings them back. |  |
| ` follow ` | [` SectionReference `](#input-json-schema-type-sectionreference) \| ` null ` | No | Follow the named construction plane (true), or place the given world cut relative to this support. Requires a saved section. Omit to keep the cut fixed. |  |
| ` hatch ` | ` boolean \| null ` | No |  |  |
| ` hide ` | [` PlaneIds `](#input-json-schema-type-planeids) \| ` null ` | No | Hide planes (by id): they stay in the section and cut nothing. |  |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Signed distance against the original plane normal (positive cuts more away), in design units or an expression. |  |
| ` pivot ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No |  |  |
| ` plane ` | [` Plane `](#input-json-schema-type-plane) | No | XY/XZ/YZ, construction name/id, or \{origin?,normal\}. Defaults to the support frame with an explicit reference. |  |
| ` remove ` | ` integer \| null ` | No | Take this plane (by id) out of the section. | minimum: ` 0 `; format: ` "uint64" ` |
| ` replace ` | ` integer \| null ` | No | Move this plane (by id) to \`plane\`, keeping the others. | minimum: ` 0 `; format: ` "uint64" ` |
| ` save ` | ` string \| null ` | No | Keep the plane made or moved as a saved section of this name (one plane, on show), replacing a saved section of that name, in the same undo step. |  |
| ` show ` | [` PlaneIds `](#input-json-schema-type-planeids) \| ` null ` | No | Show hidden planes (by id) again. |  |
| ` slice ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Keep only a slab this thick about the plane, hiding both sides (0: just the cut), in design units or an expression; without it the normal side alone is hidden. |  |
| ` x_direction ` | [` AxisDir `](#input-json-schema-type-axisdir) \| ` null ` | No | World X direction of the cut and pivot before storing them relative to the reference. |  |


### Structure: ` at `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` box `

- ` anyOf 1 ` — [` SectionBoxParams `](#input-json-schema-type-sectionboxparams)
- ` anyOf 2 ` — ` null `

### Structure: ` follow `

- ` anyOf 1 ` — [` SectionReference `](#input-json-schema-type-sectionreference)
- ` anyOf 2 ` — ` null `

### Structure: ` hide `

- ` anyOf 1 ` — [` PlaneIds `](#input-json-schema-type-planeids)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` pivot `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` show `

- ` anyOf 1 ` — [` PlaneIds `](#input-json-schema-type-planeids)
- ` anyOf 2 ` — ` null `

### Structure: ` slice `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` x_direction `

- ` anyOf 1 ` — [` AxisDir `](#input-json-schema-type-axisdir)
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

#### Input JSON Schema type PlaneIds

` integer ` \| ` array ` of (` integer `)

One plane's id or a list of them.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` anyOf 2 ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SectionBoxParams

` object `

The box to cut to: \`around\` parts with \`space\` between, or from \`min\` to \`max\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` around ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The parts to put it around: world bodies, or components (with everything inside them), by name. Default: every visible body. |  |
| ` max ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | The box's highest corner \[x, y, z\], in the world (mm). |  |
| ` min ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | The box's lowest corner \[x, y, z\], in the world (mm); give it with \`max\`, without \`around\` and \`space\`. |  |
| ` space ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far the box stands off the parts on every side, 0 or more, in design units or an expression (default 5 mm). |  |


#### Input JSON Schema type SectionReference

` boolean ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

A one-time pick. A face or edge index is converted to persistent topology on save.

- ` anyOf 1 ` — ` boolean `
- ` anyOf 2 ` — ` object `
    - ` feature ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` path ` — ` array ` of (` integer `): default: ` [] `
        - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` anyOf 3 ` — ` object `
    - ` body ` — ` string ` (required in this object)
    - ` face ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
- ` anyOf 4 ` — ` object `
    - ` body ` — ` string ` (required in this object)
    - ` edge ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
- ` anyOf 5 ` — ` object `
    - ` plane ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` saved ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `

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
    "PlaneIds": {
      "anyOf": [
        {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      ],
      "description": "One plane's id or a list of them."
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
    "SectionBoxParams": {
      "additionalProperties": false,
      "description": "The box to cut to: `around` parts with `space` between, or from `min` to `max`.",
      "properties": {
        "around": {
          "anyOf": [
            {
              "$ref": "#/$defs/StringList"
            },
            {
              "type": "null"
            }
          ],
          "description": "The parts to put it around: world bodies, or components (with everything inside them), by\nname. Default: every visible body."
        },
        "max": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "type": "null"
            }
          ],
          "description": "The box's highest corner [x, y, z], in the world (mm)."
        },
        "min": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "type": "null"
            }
          ],
          "description": "The box's lowest corner [x, y, z], in the world (mm); give it with `max`, without `around`\nand `space`."
        },
        "space": {
          "anyOf": [
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "How far the box stands off the parts on every side, 0 or more, in design units or an\nexpression (default 5 mm)."
        }
      },
      "type": "object"
    },
    "SectionReference": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "additionalProperties": false,
          "properties": {
            "feature": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "path": {
              "default": [],
              "items": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            }
          },
          "required": [
            "feature"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "body": {
              "type": "string"
            },
            "face": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "body",
            "face"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "body": {
              "type": "string"
            },
            "edge": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "body",
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "plane": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "saved": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "saved",
            "plane"
          ],
          "type": "object"
        }
      ],
      "description": "A one-time pick. A face or edge index is converted to persistent topology on save."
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
  "properties": {
    "add": {
      "description": "Add the plane to the section instead of replacing it (at most 6 planes).",
      "type": [
        "boolean",
        "null"
      ]
    },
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
    "box": {
      "anyOf": [
        {
          "$ref": "#/$defs/SectionBoxParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Cut to a box: hide everything outside it. It is made of three slices, one square to each\nworld axis, so it uses all 6 planes and stands alone."
    },
    "clear": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "flip": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "folder": {
      "description": "The Analysis folder's eye: false hides the planes on show until true brings them back.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "follow": {
      "anyOf": [
        {
          "$ref": "#/$defs/SectionReference"
        },
        {
          "type": "null"
        }
      ],
      "description": "Follow the named construction plane (true), or place the given world cut relative to this support.\nRequires a saved section. Omit to keep the cut fixed."
    },
    "hatch": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "hide": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlaneIds"
        },
        {
          "type": "null"
        }
      ],
      "description": "Hide planes (by id): they stay in the section and cut nothing."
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
      "description": "Signed distance against the original plane normal (positive cuts more away), in design units or an expression."
    },
    "pivot": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ]
    },
    "plane": {
      "$ref": "#/$defs/Plane",
      "description": "XY/XZ/YZ, construction name/id, or {origin?,normal}. Defaults to the support frame with an explicit reference."
    },
    "remove": {
      "description": "Take this plane (by id) out of the section.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "replace": {
      "description": "Move this plane (by id) to `plane`, keeping the others.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "save": {
      "description": "Keep the plane made or moved as a saved section of this name (one plane, on show),\nreplacing a saved section of that name, in the same undo step.",
      "type": [
        "string",
        "null"
      ]
    },
    "show": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlaneIds"
        },
        {
          "type": "null"
        }
      ],
      "description": "Show hidden planes (by id) again."
    },
    "slice": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Keep only a slab this thick about the plane, hiding both sides (0: just the cut), in\ndesign units or an expression; without it the normal side alone is hidden."
    },
    "x_direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/AxisDir"
        },
        {
          "type": "null"
        }
      ],
      "description": "World X direction of the cut and pivot before storing them relative to the reference."
    }
  },
  "title": "SectionParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` folder ` | ` array \| null ` | Yes | While the Analysis folder is hidden: the ids that come back with it. |  |
| ` planes ` | ` array ` of ([` SectionPlaneState `](#output-json-schema-type-sectionplanestate)) | Yes | Every plane of the section, by id. |  |
| ` section ` | [` Section `](#output-json-schema-type-section) \| ` null ` | Yes |  |  |
| ` box ` | [` SectionBox `](#output-json-schema-type-sectionbox) \| ` null ` | No | The box the section cuts to, when its planes are the three slices of one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` box `

- ` anyOf 1 ` — [` SectionBox `](#output-json-schema-type-sectionbox)
- ` anyOf 2 ` — ` null `

### Structure: ` folder `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` planes `

- ` Array item ` — [` SectionPlaneState `](#output-json-schema-type-sectionplanestate)

### Structure: ` section `

- ` anyOf 1 ` — [` Section `](#output-json-schema-type-section)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type Section

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hatch ` | ` boolean ` | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` normal ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` at ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` axis ` | ` string \| null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` slice ` | ` number \| null ` | No | A slice's thickness. | format: ` "double" ` |


#### Output JSON Schema type SectionBox

` object `

A box a section cuts to, in the world (mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes | Its highest corner. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes | Its lowest corner. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` size ` | ` array ` of (` number `) | Yes | Its size along X, Y and Z. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` around ` | ` array ` of (` string `) | No | The bodies it was put around, when \`around\` named some. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | Why nothing shows, when no visible body reaches into the box. |  |


#### Output JSON Schema type SectionPlaneState

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hidden ` | ` boolean ` | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` normal ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reference ` | ` string \| null ` | No |  |  |
| ` slice ` | ` number \| null ` | No | A slice's thickness. | format: ` "double" ` |
| ` stale ` | ` boolean \| null ` | No | Attached planes always report whether this is only their last known location. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Section": {
      "properties": {
        "at": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "axis": {
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hatch": {
          "type": "boolean"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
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
        "slice": {
          "description": "A slice's thickness.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "origin",
        "normal",
        "hatch"
      ],
      "type": "object"
    },
    "SectionBox": {
      "description": "A box a section cuts to, in the world (mm).",
      "properties": {
        "around": {
          "description": "The bodies it was put around, when `around` named some.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "description": "Its highest corner.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
          "description": "Its lowest corner.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "note": {
          "description": "Why nothing shows, when no visible body reaches into the box.",
          "type": [
            "string",
            "null"
          ]
        },
        "size": {
          "description": "Its size along X, Y and Z.",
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
        "min",
        "max",
        "size"
      ],
      "type": "object"
    },
    "SectionPlaneState": {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hidden": {
          "type": "boolean"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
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
        "reference": {
          "type": [
            "string",
            "null"
          ]
        },
        "slice": {
          "description": "A slice's thickness.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "stale": {
          "description": "Attached planes always report whether this is only their last known location.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "origin",
        "normal",
        "hidden"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "box": {
      "anyOf": [
        {
          "$ref": "#/$defs/SectionBox"
        },
        {
          "type": "null"
        }
      ],
      "description": "The box the section cuts to, when its planes are the three slices of one."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "folder": {
      "description": "While the Analysis folder is hidden: the ids that come back with it.",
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
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "planes": {
      "description": "Every plane of the section, by id.",
      "items": {
        "$ref": "#/$defs/SectionPlaneState"
      },
      "type": "array"
    },
    "section": {
      "anyOf": [
        {
          "$ref": "#/$defs/Section"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "required": [
    "section",
    "planes",
    "folder"
  ],
  "title": "SectionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
box: {around?: [body or component names], space?: expr} | {min: [x,y,z], max: [x,y,z]} (hide everything outside a box square to the world axes: around the exact size of the parts named, or of every visible body, with `space` between on every side, default 5 mm; or from corner to corner in mm. It is three slices, one square to each axis, so it uses all 6 planes and replaces the section; with add it is refused while the section has planes; takes hatch and save, and nothing else), or plane: XY|XZ|YZ | construction plane name or id | {origin, normal}; offset?: expr, how far the cut moves against the plane's normal as given (before any flip), so a positive distance cuts more away: into the part from a face's outward plane (XY: -Z, XZ: -Y, YZ: -X; negative moves it the other way); at?: expr, the cut's world coordinate on the named plane's axis (XY: Z, XZ: Y, YZ: X), instead of offset; flip?: bool (hide the other side; the plane stays where it is); slice?: expr, a thickness of 0 or more (hide both sides, keeping only a slab that thick centred on the plane, 0 for just the cut; it counts as two planes; without it, a plane made or moved hides one side); hatch?: bool (hatch the cut faces, in each body's colour; default true, or as it was with add or replace); add?: bool (add the plane to the section, starting one if there is none, instead of replacing it: each plane hides what lies on its positive side, so the section keeps only what every plane keeps, a quarter for two square planes; at most 6 planes, hidden ones included; the new plane takes the lowest id no plane has); replace?: a plane's id (move that plane to `plane`, keeping its id and the others; a hidden one is shown); or remove: a plane's id (take that plane out; the last turns the section off); or hide / show: a plane's id or [ids] (a hidden plane stays in the section and cuts nothing until shown); or folder: false (hide the Analysis folder: the planes on show stop cutting and come back with folder: true; while it is hidden, hide and show change only which planes come back, and a plane added or moved shows it again, with them, and so does adding a plane it would bring back, which adds none); or clear: true (all planes); save?: a name, to keep the plane made or moved as a saved section of that name too (one plane, or a box's three; replaces a saved section of that name; saved with the design). Each change is one undo step; the design is untouched unless `save` is given. follow?: true for a unique named construction plane, {feature,path} for a placed plane or axis, {body,face} or {body,edge} for an exact indexed pick, or {saved,plane} to reuse a support. Requires save. An explicit world plane, x_direction and pivot are kept relative to the support. Omit follow to fix a cut in world space. Returns section: the plane made {id, origin, normal, hatch, slice if a slice, and for a named plane axis and at} (null when the section is off, or for remove, hide, show and folder), planes: [{id, origin, normal, hidden, slice?}], every plane of the section by id, box: {min, max, size, around?, note?} when the planes are the three slices of a box (note: no visible part reaches into it), and folder: null, or while the folder is hidden the ids that come back with it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "section",
  "id": "inspect.section",
  "label": "Section Analysis",
  "panel": "INSPECT",
  "params": "box: {around?: [body or component names], space?: expr} | {min: [x,y,z], max: [x,y,z]} (hide everything outside a box square to the world axes: around the exact size of the parts named, or of every visible body, with `space` between on every side, default 5 mm; or from corner to corner in mm. It is three slices, one square to each axis, so it uses all 6 planes and replaces the section; with add it is refused while the section has planes; takes hatch and save, and nothing else), or plane: XY|XZ|YZ | construction plane name or id | {origin, normal}; offset?: expr, how far the cut moves against the plane's normal as given (before any flip), so a positive distance cuts more away: into the part from a face's outward plane (XY: -Z, XZ: -Y, YZ: -X; negative moves it the other way); at?: expr, the cut's world coordinate on the named plane's axis (XY: Z, XZ: Y, YZ: X), instead of offset; flip?: bool (hide the other side; the plane stays where it is); slice?: expr, a thickness of 0 or more (hide both sides, keeping only a slab that thick centred on the plane, 0 for just the cut; it counts as two planes; without it, a plane made or moved hides one side); hatch?: bool (hatch the cut faces, in each body's colour; default true, or as it was with add or replace); add?: bool (add the plane to the section, starting one if there is none, instead of replacing it: each plane hides what lies on its positive side, so the section keeps only what every plane keeps, a quarter for two square planes; at most 6 planes, hidden ones included; the new plane takes the lowest id no plane has); replace?: a plane's id (move that plane to `plane`, keeping its id and the others; a hidden one is shown); or remove: a plane's id (take that plane out; the last turns the section off); or hide / show: a plane's id or [ids] (a hidden plane stays in the section and cuts nothing until shown); or folder: false (hide the Analysis folder: the planes on show stop cutting and come back with folder: true; while it is hidden, hide and show change only which planes come back, and a plane added or moved shows it again, with them, and so does adding a plane it would bring back, which adds none); or clear: true (all planes); save?: a name, to keep the plane made or moved as a saved section of that name too (one plane, or a box's three; replaces a saved section of that name; saved with the design). Each change is one undo step; the design is untouched unless `save` is given. follow?: true for a unique named construction plane, {feature,path} for a placed plane or axis, {body,face} or {body,edge} for an exact indexed pick, or {saved,plane} to reuse a support. Requires save. An explicit world plane, x_direction and pivot are kept relative to the support. Omit follow to fix a cut in world space. Returns section: the plane made {id, origin, normal, hatch, slice if a slice, and for a named plane axis and at} (null when the section is off, or for remove, hide, show and folder), planes: [{id, origin, normal, hidden, slice?}], every plane of the section by id, box: {min, max, size, around?, note?} when the planes are the three slices of a box (note: no visible part reaches into it), and folder: null, or while the folder is hidden the ids that come back with it",
  "ribbon": [
    {
      "group": "Section",
      "in_menu": false,
      "label": "Section",
      "tab": "Inspect"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": false,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified, output: modified |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | metadata changed | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
