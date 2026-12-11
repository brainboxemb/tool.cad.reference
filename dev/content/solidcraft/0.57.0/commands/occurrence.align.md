{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "occurrence.align",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/occurrence.align.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/occurrence.align.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/occurrence.align.json)

## Input JSON Schema

Align one or more component occurrence placements in world coordinates without modifying shared component geometry.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` capture ` | ` boolean ` | No | Capture the aligned position immediately (default: \`true\`); \`false\` leaves it pending. |  |
| ` flip ` | ` boolean ` | No | Flip face/plane normal alignment so normals point the same way instead of meeting opposite. |  |
| ` from ` | [` AlignPick `](#input-json-schema-type-alignpick) | No | Source point (\`\[x, y, z\]\`, \`"origin"\`, or \`\{snap, at\}\`). |  |
| ` from_face ` | [` Point3 `](#input-json-schema-type-point3) | No | Point on a planar source face in world coordinates (turns to meet \`to\_face\` or \`to\_plane\`). |  |
| ` from_plane ` | [` AlignPlane `](#input-json-schema-type-alignplane) | No | Source plane (\`XY\`, \`XZ\`, \`YZ\`, a construction plane, or \`\{origin, normal\}\`). |  |
| ` move_grounded ` | ` boolean ` | No | Allow aligning a grounded occurrence while keeping it grounded (default: \`false\`). |  |
| ` occurrence ` | [` IdOrName `](#input-json-schema-type-idorname) | No | A single occurrence to align, by id or name (optionally disambiguated by \`path\`). |  |
| ` occurrences ` | [` OccurrenceList `](#input-json-schema-type-occurrencelist) | No | One or more occurrences to align together, by id or name. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) | No | Exact placement path \`\[occ\_id, ...\]\` of a single occurrence. |  |
| ` paths ` | [` OccurrencePaths `](#input-json-schema-type-occurrencepaths) | No | Exact placement paths \`\[\[occ\_id, ...\], ...\]\` of one or more occurrences to align together. |  |
| ` to ` | [` AlignPick `](#input-json-schema-type-alignpick) | No | Destination point (\`\[x, y, z\]\`, \`"origin"\`, or \`\{snap, at\}\`). |  |
| ` to_face ` | [` Point3 `](#input-json-schema-type-point3) | No | Point on a planar destination face in world coordinates. |  |
| ` to_plane ` | [` AlignPlane `](#input-json-schema-type-alignplane) | No | Destination plane (\`XY\`, \`XZ\`, \`YZ\`, a construction plane, or \`\{origin, normal\}\`). |  |


### Referenced types

#### Input JSON Schema type AlignPick

[` Point3 `](#input-json-schema-type-point3) \| ` string ` \| ` object `

A world point \[x, y, z\], "origin", or a snap point \{"snap": "vertex"\|"edge\_mid"\|"face\_center"\|"circle\_center", "at": \[x, y, z\]\}.

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` string `: pattern: ` "^[Oo][Rr][Ii][Gg][Ii][Nn]$" `
- ` anyOf 3 ` — ` object `
    - ` at ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` snap ` — ` string `: enum: ` ["vertex", "edge_mid", "face_center", "circle_center"] `

#### Input JSON Schema type AlignPlane

` string ` \| ` integer ` \| ` object ` \| ` object `

XY, XZ, YZ, a construction plane name or feature id, or an explicit plane \{origin?, normal\} / \{origin?, x\_dir, y\_dir\}.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` object `
    - ` normal ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
- ` anyOf 4 ` — ` object `
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
    - ` x_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` y_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type OccurrenceList

[` IdOrName `](#input-json-schema-type-idorname) \| ` array ` of ([` IdOrName `](#input-json-schema-type-idorname))

An occurrence id/name, or 1 to 64 occurrence ids/names.

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` array ` of ([` IdOrName `](#input-json-schema-type-idorname)): minItems: ` 1 `; maxItems: ` 64 `
    - ` Array item ` — [` IdOrName `](#input-json-schema-type-idorname)

#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type OccurrencePaths

` array ` of ([` OccurrencePath `](#input-json-schema-type-occurrencepath))

1 to 64 exact occurrence placement paths. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PointExpr3

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point: \[x, y, z\] or \{"x", "y", "z"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` z ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AlignPick": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "pattern": "^[Oo][Rr][Ii][Gg][Ii][Nn]$",
          "type": "string"
        },
        {
          "properties": {
            "at": {
              "$ref": "#/$defs/Point3"
            },
            "snap": {
              "enum": [
                "vertex",
                "edge_mid",
                "face_center",
                "circle_center"
              ],
              "type": "string"
            }
          },
          "required": [
            "at"
          ],
          "type": "object"
        }
      ],
      "description": "A world point [x, y, z], \"origin\", or a snap point {\"snap\": \"vertex\"|\"edge_mid\"|\"face_center\"|\"circle_center\", \"at\": [x, y, z]}."
    },
    "AlignPlane": {
      "anyOf": [
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        },
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "properties": {
            "normal": {
              "$ref": "#/$defs/Direction3"
            },
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "required": [
            "normal"
          ],
          "type": "object"
        },
        {
          "properties": {
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            },
            "x_dir": {
              "$ref": "#/$defs/Direction3"
            },
            "y_dir": {
              "$ref": "#/$defs/Direction3"
            }
          },
          "required": [
            "x_dir",
            "y_dir"
          ],
          "type": "object"
        }
      ],
      "description": "XY, XZ, YZ, a construction plane name or feature id, or an explicit plane {origin?, normal} / {origin?, x_dir, y_dir}."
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
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
    "OccurrenceList": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "items": {
            "$ref": "#/$defs/IdOrName"
          },
          "maxItems": 64,
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "An occurrence id/name, or 1 to 64 occurrence ids/names."
    },
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "OccurrencePaths": {
      "description": "1 to 64 exact occurrence placement paths.",
      "items": {
        "$ref": "#/$defs/OccurrencePath"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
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
    "PointExpr3": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "$ref": "#/$defs/LengthExpr"
            },
            "y": {
              "$ref": "#/$defs/LengthExpr"
            },
            "z": {
              "$ref": "#/$defs/LengthExpr"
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
      "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Align one or more component occurrence placements in world coordinates without modifying\nshared component geometry.",
  "properties": {
    "capture": {
      "description": "Capture the aligned position immediately (default: `true`); `false` leaves it pending.",
      "type": "boolean"
    },
    "flip": {
      "description": "Flip face/plane normal alignment so normals point the same way instead of meeting opposite.",
      "type": "boolean"
    },
    "from": {
      "$ref": "#/$defs/AlignPick",
      "description": "Source point (`[x, y, z]`, `\"origin\"`, or `{snap, at}`)."
    },
    "from_face": {
      "$ref": "#/$defs/Point3",
      "description": "Point on a planar source face in world coordinates (turns to meet `to_face` or `to_plane`)."
    },
    "from_plane": {
      "$ref": "#/$defs/AlignPlane",
      "description": "Source plane (`XY`, `XZ`, `YZ`, a construction plane, or `{origin, normal}`)."
    },
    "move_grounded": {
      "description": "Allow aligning a grounded occurrence while keeping it grounded (default: `false`).",
      "type": "boolean"
    },
    "occurrence": {
      "$ref": "#/$defs/IdOrName",
      "description": "A single occurrence to align, by id or name (optionally disambiguated by `path`)."
    },
    "occurrences": {
      "$ref": "#/$defs/OccurrenceList",
      "description": "One or more occurrences to align together, by id or name."
    },
    "path": {
      "$ref": "#/$defs/OccurrencePath",
      "description": "Exact placement path `[occ_id, ...]` of a single occurrence."
    },
    "paths": {
      "$ref": "#/$defs/OccurrencePaths",
      "description": "Exact placement paths `[[occ_id, ...], ...]` of one or more occurrences to align together."
    },
    "to": {
      "$ref": "#/$defs/AlignPick",
      "description": "Destination point (`[x, y, z]`, `\"origin\"`, or `{snap, at}`)."
    },
    "to_face": {
      "$ref": "#/$defs/Point3",
      "description": "Point on a planar destination face in world coordinates."
    },
    "to_plane": {
      "$ref": "#/$defs/AlignPlane",
      "description": "Destination plane (`XY`, `XZ`, `YZ`, a construction plane, or `{origin, normal}`)."
    }
  },
  "title": "OccurrenceAlignParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Result of \`occurrence.align\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | ` array ` of (` integer `) | Yes | Occurrence ids whose placements were updated, in order. |  |
| ` paths ` | ` array ` of (` array ` of (` integer `)) | Yes | Exact placement paths aligned, in order. |  |
| ` pending ` | ` boolean ` | Yes | True when \`capture: false\` kept the aligned positions as pending moves. |  |
| ` world_transform ` | ` array ` of (` array ` of (` number `)) | Yes | World-space rigid transform applied (column-major 4×4 matrix). | minItems: ` 4 `; maxItems: ` 4 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` shared ` | ` array ` of (` array ` of (` integer `)) | No | Aligned paths that sit inside a component placed more than once: they moved in every placement of it. Left out when there are none. |  |


### Structure: ` occurrences `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` paths `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` shared `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` world_transform `

- ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
    - ` Array item ` — ` number `: format: ` "double" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Result of `occurrence.align`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "occurrences": {
      "description": "Occurrence ids whose placements were updated, in order.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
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
    "paths": {
      "description": "Exact placement paths aligned, in order.",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": "array"
    },
    "pending": {
      "description": "True when `capture: false` kept the aligned positions as pending moves.",
      "type": "boolean"
    },
    "shared": {
      "description": "Aligned paths that sit inside a component placed more than once: they moved in every\nplacement of it. Left out when there are none.",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": "array"
    },
    "world_transform": {
      "description": "World-space rigid transform applied (column-major 4×4 matrix).",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": "array"
    }
  },
  "required": [
    "occurrences",
    "paths",
    "world_transform",
    "pending"
  ],
  "title": "OccurrenceAlignResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence?, occurrences?, path?, paths?: placements to move together; from | from_face | from_plane; to | to_face | to_plane; flip?: bool; capture?: bool (default true); move_grounded?: bool (default false). Moves only the chosen occurrence placements in world coordinates without changing shared component geometry; a placement inside a component placed more than once moves in every placement of it, and the reply's `shared` lists those paths
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "align",
  "id": "occurrence.align",
  "label": "Align Occurrence",
  "panel": "",
  "params": "occurrence?, occurrences?, path?, paths?: placements to move together; from | from_face | from_plane; to | to_face | to_plane; flip?: bool; capture?: bool (default true); move_grounded?: bool (default false). Moves only the chosen occurrence placements in world coordinates without changing shared component geometry; a placement inside a component placed more than once moves in every placement of it, and the reply's `shared` lists those paths",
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
| [0.61.0](../../0.61.0/commands/occurrence.align.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/occurrence.align.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/occurrence.align.md) | unchanged | input: modified |
| [0.53.0](../../0.53.0/commands/occurrence.align.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/occurrence.align.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/occurrence.align.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/occurrence.align.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/occurrence.align.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/occurrence.align.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/occurrence.align.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/occurrence.align.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
