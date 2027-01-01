{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.capture_position",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.capture_position.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.capture_position.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.capture_position.json)

## Input JSON Schema

Make every pending occurrence move a timeline \`CapturePosition\` feature and save every moving joint's current values for Revert Position, or record explicit moves and joints (\`timeline.redefine\`). The exploded view is shown, never captured: it stays shown, and the design keeps its placements.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joints ` | ` array \| null ` | No | Explicit non-rigid joint snapshots to record instead of reading current joints. |  |
| ` moves ` | ` array \| null ` | No | Explicit occurrence moves to record instead of draining pending moves. |  |
| ` name ` | ` string \| null ` | No | Optional timeline feature name. | default: ` null ` |


### Structure: ` joints `

- ` Array item ` — [` CapturedJointParam `](#input-json-schema-type-capturedjointparam)

### Structure: ` moves `

- ` Array item ` — [` CapturedMoveParam `](#input-json-schema-type-capturedmoveparam)

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type CapturedJointParam

` object `

One non-rigid joint snapshot in explicit \[\`CapturePositionParams::joints\`\] (used by \`timeline.redefine\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The non-rigid joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` exprs ` | ` array ` of (` string \| null `) | No | Optional expressions per DOF. | default: ` [] ` |
| ` values ` | ` array ` of (` number `) | No | Captured DOF values (mm for translations, radians for angles). | default: ` [] ` |


#### Input JSON Schema type CapturedMoveParam

` object `

One occurrence move in explicit \[\`CapturePositionParams::moves\`\] (used by \`timeline.redefine\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | Optional rotation angle (degrees if numeric, or angle expression like \`"30 deg"\`). |  |
| ` origin ` | ` array \| null ` | No | Optional rotation pivot \[x, y, z\] as length numbers or expressions. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) \| ` null ` | No | Optional placement path from root to \`occurrence\` for nested \`world\` moves. |  |
| ` rotate_axis ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No | Optional rotation axis \`\[x, y, z\]\` (default \`\[0, 0, 1\]\`). |  |
| ` rotation ` | ` array \| null ` | No | Optional column-major 4×4 pure rotation matrix (\`col 3 == \[0, 0, 0, 1\]\`). | default: ` null `; minItems: ` 4 `; maxItems: ` 4 ` |
| ` space ` | [` MoveSpace `](#input-json-schema-type-movespace) \| ` null ` | No | Frame for \`translate\` and \`rotate\_axis\`: \`local\` (default) or \`world\`. |  |
| ` translate ` | ` array \| null ` | No | Translation \[x, y, z\] as length numbers (design unit) or expressions. | minItems: ` 3 `; maxItems: ` 3 ` |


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

#### Input JSON Schema type MoveSpace

` string `

Which frame \`occurrence.move\` reads its move in: \`local\` or \`world\`. enum: ` ["local", "world"] `


#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleExpr": {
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
      "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
    },
    "CapturedJointParam": {
      "additionalProperties": false,
      "description": "One non-rigid joint snapshot in explicit [`CapturePositionParams::joints`] (used by `timeline.redefine`).",
      "properties": {
        "exprs": {
          "default": [],
          "description": "Optional expressions per DOF.",
          "items": {
            "type": [
              "string",
              "null"
            ]
          },
          "type": "array"
        },
        "joint": {
          "description": "The non-rigid joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "values": {
          "default": [],
          "description": "Captured DOF values (mm for translations, radians for angles).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        }
      },
      "required": [
        "joint"
      ],
      "type": "object"
    },
    "CapturedMoveParam": {
      "additionalProperties": false,
      "description": "One occurrence move in explicit [`CapturePositionParams::moves`] (used by `timeline.redefine`).",
      "properties": {
        "angle": {
          "anyOf": [
            {
              "$ref": "#/$defs/AngleExpr"
            },
            {
              "type": "null"
            }
          ],
          "description": "Optional rotation angle (degrees if numeric, or angle expression like `\"30 deg\"`)."
        },
        "occurrence": {
          "description": "The occurrence, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "origin": {
          "description": "Optional rotation pivot [x, y, z] as length numbers or expressions.",
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "path": {
          "anyOf": [
            {
              "$ref": "#/$defs/OccurrencePath"
            },
            {
              "type": "null"
            }
          ],
          "description": "Optional placement path from root to `occurrence` for nested `world` moves."
        },
        "rotate_axis": {
          "anyOf": [
            {
              "$ref": "#/$defs/Direction3"
            },
            {
              "type": "null"
            }
          ],
          "description": "Optional rotation axis `[x, y, z]` (default `[0, 0, 1]`)."
        },
        "rotation": {
          "default": null,
          "description": "Optional column-major 4×4 pure rotation matrix (`col 3 == [0, 0, 0, 1]`).",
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
          "type": [
            "array",
            "null"
          ]
        },
        "space": {
          "anyOf": [
            {
              "$ref": "#/$defs/MoveSpace"
            },
            {
              "type": "null"
            }
          ],
          "description": "Frame for `translate` and `rotate_axis`: `local` (default) or `world`."
        },
        "translate": {
          "description": "Translation [x, y, z] as length numbers (design unit) or expressions.",
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "occurrence"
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
    "MoveSpace": {
      "description": "Which frame `occurrence.move` reads its move in: `local` or `world`.",
      "enum": [
        "local",
        "world"
      ],
      "type": "string"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make every pending occurrence move a timeline `CapturePosition` feature and save every moving\njoint's current values for Revert Position, or record explicit moves and joints (`timeline.redefine`).\nThe exploded view is shown, never captured: it stays shown, and the design keeps its placements.",
  "properties": {
    "joints": {
      "description": "Explicit non-rigid joint snapshots to record instead of reading current joints.",
      "items": {
        "$ref": "#/$defs/CapturedJointParam"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "moves": {
      "description": "Explicit occurrence moves to record instead of draining pending moves.",
      "items": {
        "$ref": "#/$defs/CapturedMoveParam"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "Optional timeline feature name.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "CapturePositionParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.capture\_position\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` captured ` | ` integer ` | Yes | How many pending moves became the occurrences' placements. | minimum: ` 0 `; format: ` "uint" ` |
| ` joints ` | ` integer ` | Yes | How many joints had their current values saved, for Revert Position to put back. | minimum: ` 0 `; format: ` "uint" ` |
| ` feature ` | ` integer \| null ` | No | The timeline feature created, when at least one move or joint was captured. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` reverted ` | ` array ` of (` string `) | No | The occurrences whose move was not kept, by name: the joints put them back where they hold them. Left out when there are none. |  |
| ` warning ` | ` string \| null ` | No | With \`reverted\`: what to change instead. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` reverted `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.capture_position` returns.",
  "properties": {
    "captured": {
      "description": "How many pending moves became the occurrences' placements.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "feature": {
      "description": "The timeline feature created, when at least one move or joint was captured.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joints": {
      "description": "How many joints had their current values saved, for Revert Position to put back.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reverted": {
      "description": "The occurrences whose move was not kept, by name: the joints put them back where they hold\nthem. Left out when there are none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warning": {
      "description": "With `reverted`: what to change instead.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "captured",
    "joints"
  ],
  "title": "CapturePositionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
keeps pending occurrence moves and saves every moving joint's values → captured, joints; when joints put occurrences back, reverted (their names) and a warning
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "capture",
  "id": "component.capture_position",
  "label": "Capture Position",
  "panel": "POSITION",
  "params": "keeps pending occurrence moves and saves every moving joint's values → captured, joints; when joints put occurrences back, reverted (their names) and a warning",
  "ribbon": [
    {
      "group": "Position",
      "in_menu": false,
      "label": "Capture Pos.",
      "tab": "Assemble"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | input: modified, output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
