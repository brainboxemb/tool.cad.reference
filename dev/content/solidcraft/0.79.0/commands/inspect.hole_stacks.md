{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.hole_stacks",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.hole_stacks.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.hole_stacks.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.hole_stacks.json)

## Input JSON Schema

\`inspect.hole\_stacks\`: find the holes that line up through two or more touching bodies.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis_tolerance ` | ` number \| null ` | No | The largest offset between the axes of one line of holes, in mm from 0 to 10 (default 0.1). | default: ` null `; minimum: ` 0 `; maximum: ` 10.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to look at (default: every body but already placed standard parts). |  |
| ` diameters ` | ` array \| null ` | No | Diameter ranges in mm, \`\[\[min, max\], …\]\` with min ≤ max: only holes and slot widths inside a range count (default: every size). | default: ` null `; maxItems: ` 64 ` |
| ` slots ` | ` boolean \| null ` | No | Whether obround slots count (default true). | default: ` null ` |
| ` touching ` | ` number \| null ` | No | The largest gap between the layers of one stack, in mm from 0 to 10 (default 0.05). | default: ` null `; minimum: ` 0 `; maximum: ` 10.0 `; exclusiveMaximum: ` 1000000000.0 ` |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` diameters `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Referenced types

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
  "description": "`inspect.hole_stacks`: find the holes that line up through two or more touching bodies.",
  "properties": {
    "axis_tolerance": {
      "default": null,
      "description": "The largest offset between the axes of one line of holes, in mm from 0 to 10\n(default 0.1).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 10.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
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
      "description": "The bodies to look at (default: every body but already placed standard parts)."
    },
    "diameters": {
      "default": null,
      "description": "Diameter ranges in mm, `[[min, max], …]` with min ≤ max: only holes and slot widths\ninside a range count (default: every size).",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 64,
      "type": [
        "array",
        "null"
      ]
    },
    "slots": {
      "default": null,
      "description": "Whether obround slots count (default true).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "touching": {
      "default": null,
      "description": "The largest gap between the layers of one stack, in mm from 0 to 10 (default 0.05).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 10.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "HoleStacksParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`inspect.hole\_stacks\`'s reply: the stacks, and the holes in no stack.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lone ` | ` array ` of ([` LoneHole `](#output-json-schema-type-lonehole)) | Yes | Holes in no stack. |  |
| ` stacks ` | ` array ` of ([` Stack `](#output-json-schema-type-stack)) | Yes | Stacks of holes through two or more touching bodies, ordered by their start points. |  |
| ` unchecked ` | ` array ` of ([` Unchecked `](#output-json-schema-type-unchecked)) | Yes | Bodies looked at whose holes could not be read, with why (a mesh body has no exact faces). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` lone `

- ` Array item ` — [` LoneHole `](#output-json-schema-type-lonehole)

### Structure: ` stacks `

- ` Array item ` — [` Stack `](#output-json-schema-type-stack)

### Structure: ` unchecked `

- ` Array item ` — [` Unchecked `](#output-json-schema-type-unchecked)

### Referenced types

#### Output JSON Schema type Layer

` object `

One layer of a stack: the bores of one body that run together (a counterbore and its through hole are one layer, of their narrowest opening).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` d_mm ` | ` number ` | Yes | The layer's narrowest diameter, in mm. | format: ` "double" ` |
| ` slot ` | [` Slot `](#output-json-schema-type-slot) \| ` null ` | Yes | The narrowest bore's slot shape. |  |
| ` t ` | ` array ` of (` number `) | Yes | The extent from the stack's start, in mm. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LoneHole

` object `

A hole in no stack.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | A point on the hole's axis. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` axis ` | ` array ` of (` number `) | Yes | The unit axis, either way round. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` d_mm ` | ` number ` | Yes | The hole's diameter, in mm. | format: ` "double" ` |
| ` depth_mm ` | ` number ` | Yes | The wall's extent along the axis, in mm. | format: ` "double" ` |
| ` slot ` | [` Slot `](#output-json-schema-type-slot) \| ` null ` | Yes | The slot's shape. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Slot

` object `

An obround slot's shape across the axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` along ` | ` array ` of (` number `) | Yes | The unit direction of the length. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` length_mm ` | ` number ` | Yes | The overall length, end to end, in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Stack

` object `

One stack: holes that line up through two or more touching bodies.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | Unit axis, from the start into the stack (−z for a vertical stack). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` end ` | ` array ` of (` number `) | Yes | The point on the axis the last layer ends at. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` grip_mm ` | ` number ` | Yes | The clamped thickness, in mm. | format: ` "double" ` |
| ` layers ` | ` array ` of ([` Layer `](#output-json-schema-type-layer)) | Yes | The stack's layers, from its start along \`axis\`. |  |
| ` start ` | ` array ` of (` number `) | Yes | The point on the axis the first layer starts at. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Unchecked

` object `

A body that could not be inspected.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` reason ` | ` string ` | Yes | Why not. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Layer": {
      "description": "One layer of a stack: the bores of one body that run together (a counterbore and its\nthrough hole are one layer, of their narrowest opening).",
      "properties": {
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "d_mm": {
          "description": "The layer's narrowest diameter, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "slot": {
          "anyOf": [
            {
              "$ref": "#/$defs/Slot"
            },
            {
              "type": "null"
            }
          ],
          "description": "The narrowest bore's slot shape."
        },
        "t": {
          "description": "The extent from the stack's start, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "body",
        "d_mm",
        "t",
        "slot"
      ],
      "type": "object"
    },
    "LoneHole": {
      "description": "A hole in no stack.",
      "properties": {
        "at": {
          "description": "A point on the hole's axis.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "axis": {
          "description": "The unit axis, either way round.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "d_mm": {
          "description": "The hole's diameter, in mm.",
          "format": "double",
          "type": "number"
        },
        "depth_mm": {
          "description": "The wall's extent along the axis, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "slot": {
          "anyOf": [
            {
              "$ref": "#/$defs/Slot"
            },
            {
              "type": "null"
            }
          ],
          "description": "The slot's shape."
        }
      },
      "required": [
        "body",
        "d_mm",
        "at",
        "axis",
        "depth_mm",
        "slot"
      ],
      "type": "object"
    },
    "Slot": {
      "description": "An obround slot's shape across the axis.",
      "properties": {
        "along": {
          "description": "The unit direction of the length.",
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
        "length_mm": {
          "description": "The overall length, end to end, in mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "length_mm",
        "along"
      ],
      "type": "object"
    },
    "Stack": {
      "description": "One stack: holes that line up through two or more touching bodies.",
      "properties": {
        "axis": {
          "description": "Unit axis, from the start into the stack (−z for a vertical stack).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "end": {
          "description": "The point on the axis the last layer ends at.",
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
        "grip_mm": {
          "description": "The clamped thickness, in mm.",
          "format": "double",
          "type": "number"
        },
        "layers": {
          "description": "The stack's layers, from its start along `axis`.",
          "items": {
            "$ref": "#/$defs/Layer"
          },
          "type": "array"
        },
        "start": {
          "description": "The point on the axis the first layer starts at.",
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
        "axis",
        "start",
        "end",
        "grip_mm",
        "layers"
      ],
      "type": "object"
    },
    "Unchecked": {
      "description": "A body that could not be inspected.",
      "properties": {
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "Why not.",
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
  "description": "`inspect.hole_stacks`'s reply: the stacks, and the holes in no stack.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "lone": {
      "description": "Holes in no stack.",
      "items": {
        "$ref": "#/$defs/LoneHole"
      },
      "type": "array"
    },
    "stacks": {
      "description": "Stacks of holes through two or more touching bodies, ordered by their start points.",
      "items": {
        "$ref": "#/$defs/Stack"
      },
      "type": "array"
    },
    "unchecked": {
      "description": "Bodies looked at whose holes could not be read, with why (a mesh body has no exact faces).",
      "items": {
        "$ref": "#/$defs/Unchecked"
      },
      "type": "array"
    }
  },
  "required": [
    "stacks",
    "lone",
    "unchecked"
  ],
  "title": "HoleStacks",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [names] (default all but standard parts); diameters?: [[min, max]] (mm; holes and slot widths in any range); slots?: bool (default true: obround slots count); touching?: mm (largest gap between layers, default 0.05); axis_tolerance?: mm (largest offset between hole axes, default 0.1) → stacks: [{axis (unit, from the start into the stack: −z for a vertical stack), start, end: [x,y,z] on the axis, grip_mm, layers: [{body, d_mm, t: [t0, t1] (mm from start), slot?: {length_mm, along}}]}] (two or more bodies each); lone: [{body, d_mm, at, axis, depth_mm, slot?}] (holes in no stack); unchecked: [{body, reason}] (mesh bodies: no exact faces to read holes from). Standard parts' bodies count only when named in `bodies`
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.hole_stacks",
  "label": "Find Hole Stacks",
  "panel": "",
  "params": "bodies?: [names] (default all but standard parts); diameters?: [[min, max]] (mm; holes and slot widths in any range); slots?: bool (default true: obround slots count); touching?: mm (largest gap between layers, default 0.05); axis_tolerance?: mm (largest offset between hole axes, default 0.1) → stacks: [{axis (unit, from the start into the stack: −z for a vertical stack), start, end: [x,y,z] on the axis, grip_mm, layers: [{body, d_mm, t: [t0, t1] (mm from start), slot?: {length_mm, along}}]}] (two or more bodies each); lone: [{body, d_mm, at, axis, depth_mm, slot?}] (holes in no stack); unchecked: [{body, reason}] (mesh bodies: no exact faces to read holes from). Standard parts' bodies count only when named in `bodies`",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
