{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "form.prototype.topology",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/form.prototype.topology.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/form.prototype.topology.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/form.prototype.topology.json)

Edit Form Topology

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` tool ` | ` string ` | Yes |  |  |
| ` displacement ` | ` array ` of (` number `) | No |  | default: ` [0.0, 0.0, 0.0] `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` distance ` | ` number ` | No |  | default: ` 0.0 `; format: ` "double" ` |
| ` edges ` | ` array ` of (` array ` of (` integer `)) | No |  | default: ` [] ` |
| ` faces ` | ` array ` of (` integer `) | No |  | default: ` [] ` |
| ` fill_mode ` | [` FillMode `](#input-json-schema-type-fillmode) | No |  |  |
| ` sharp ` | ` boolean ` | No |  | default: ` true ` |
| ` tolerance ` | ` number \| null ` | No | CAD fit tolerance in millimetres for refined Fill, Erase and Fill or cap removal. | format: ` "double" ` |
| ` vertices ` | ` array ` of (` integer `) | No |  | default: ` [] ` |


### Structure: ` displacement `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` edges `

- ` Array item ` — ` array ` of (` integer `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` faces `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` vertices `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Referenced types

#### Input JSON Schema type FillMode

` string `

enum: ` ["automatic", "single", "minimal", "reduced_star", "new_cap"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FillMode": {
      "enum": [
        "automatic",
        "single",
        "minimal",
        "reduced_star",
        "new_cap"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "displacement": {
      "default": [
        0.0,
        0.0,
        0.0
      ],
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "distance": {
      "default": 0.0,
      "format": "double",
      "type": "number"
    },
    "edges": {
      "default": [],
      "items": {
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "faces": {
      "default": [],
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "fill_mode": {
      "$ref": "#/$defs/FillMode"
    },
    "sharp": {
      "default": true,
      "type": "boolean"
    },
    "tolerance": {
      "description": "CAD fit tolerance in millimetres for refined Fill, Erase and Fill or cap removal.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "tool": {
      "type": "string"
    },
    "vertices": {
      "default": [],
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "tool"
  ],
  "title": "Topology",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` boolean ` | Yes |  |  |
| ` consumed_features ` | ` array \| null ` | No |  |  |
| ` edge_creases ` | ` any ` | No |  |  |
| ` editing_feature ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` faces ` | ` array \| null ` | No |  |  |
| ` finish_options ` | [` FinishOptions `](#output-json-schema-type-finishoptions) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` hierarchy ` | ` any ` | No |  |  |
| ` imported ` | ` any ` | No |  |  |
| ` levels ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` loop_seams ` | ` array \| null ` | No | Logical seam edges created by base cage Insert Loop. |  |
| ` make_symmetric ` | ` not specified ` | No | What Make Symmetric did: groups (mirrored pairs), fixed (points on the plane), moved, largest\_move, mismatched, deviation. |  |
| ` match_report ` | ` any ` | No |  |  |
| ` matching ` | ` any ` | No |  |  |
| ` parameters ` | ` any ` | No |  |  |
| ` parts ` | ` array \| null ` | No |  |  |
| ` pipe ` | ` any ` | No |  |  |
| ` pipe_segments ` | ` array \| null ` | No |  |  |
| ` placement ` | ` any ` | No |  |  |
| ` points ` | ` array \| null ` | No |  |  |
| ` profile ` | ` any ` | No |  |  |
| ` redo ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` repair ` | ` string \| null ` | No | Retained authoring data whose external support needs explicit reattachment (null when there is none). |  |
| ` revision ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` symmetry ` | ` integer \| null ` | No | The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off, but also with a mirror about another plane, an offset one included. | minimum: ` 0 `; format: ` "uint" ` |
| ` symmetry_plane ` | ` not specified ` | No | The mirror plane whenever the Form is mirrored: \{origin, normal\} in mm in the editor's frame. |  |
| ` tool_preview ` | ` boolean \| null ` | No |  |  |
| ` triangles ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` undo ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` vertex_creases ` | ` any ` | No |  |  |


### Structure: ` consumed_features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` faces `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` finish_options `

- ` anyOf 1 ` — [` FinishOptions `](#output-json-schema-type-finishoptions)
- ` anyOf 2 ` — ` null `

### Structure: ` loop_seams `

- ` Array item ` — ` array ` of (` integer `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` parts `

- ` Array item ` — ` any `

### Structure: ` pipe_segments `

- ` Array item ` — ` any `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type FinishOptions

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` operation ` | ` string \| null ` | No |  |  |
| ` tolerance ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FinishOptions": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "operation": {
          "type": [
            "string",
            "null"
          ]
        },
        "tolerance": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "active": {
      "type": "boolean"
    },
    "consumed_features": {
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
    "edge_creases": true,
    "editing_feature": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "faces": {
      "items": {
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "finish_options": {
      "anyOf": [
        {
          "$ref": "#/$defs/FinishOptions"
        },
        {
          "type": "null"
        }
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hierarchy": true,
    "imported": true,
    "levels": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "loop_seams": {
      "description": "Logical seam edges created by base cage Insert Loop.",
      "items": {
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "make_symmetric": {
      "description": "What Make Symmetric did: groups (mirrored pairs), fixed (points on the plane), moved,\nlargest_move, mismatched, deviation."
    },
    "match_report": true,
    "matching": true,
    "parameters": true,
    "parts": {
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "pipe": true,
    "pipe_segments": {
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "placement": true,
    "points": {
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "profile": true,
    "redo": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "repair": {
      "description": "Retained authoring data whose external support needs explicit reattachment (null when\nthere is none).",
      "type": [
        "string",
        "null"
      ]
    },
    "revision": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "symmetry": {
      "description": "The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off,\nbut also with a mirror about another plane, an offset one included.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "symmetry_plane": {
      "description": "The mirror plane whenever the Form is mirrored: {origin, normal} in mm in the editor's\nframe."
    },
    "tool_preview": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "triangles": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "undo": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "vertex_creases": true
  },
  "required": [
    "active"
  ],
  "title": "Reply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
tool: extrude_faces|extrude_edges|delete_faces|dissolve|erase_and_fill|fill_hole|bridge|weld|unweld|thicken|subdivide|crease|uncrease; faces?, edges?, vertices?, displacement?, distance?. Crease uses distance as sharpness 0..10. Refined Fill accepts fill_mode: automatic|single|new_cap. Delete a derived cap by its sole face ID. Refined Fill, Erase and Fill and cap deletion accept tolerance? in mm. Atomic validated topology edit.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.prototype.topology",
  "label": "Edit Form Topology",
  "panel": "",
  "params": "tool: extrude_faces|extrude_edges|delete_faces|dissolve|erase_and_fill|fill_hole|bridge|weld|unweld|thicken|subdivide|crease|uncrease; faces?, edges?, vertices?, displacement?, distance?. Crease uses distance as sharpness 0..10. Refined Fill accepts fill_mode: automatic|single|new_cap. Delete a derived cap by its sole face ID. Refined Fill, Erase and Fill and cap deletion accept tolerance? in mm. Atomic validated topology edit.",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/form.prototype.topology.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/form.prototype.topology.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/form.prototype.topology.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/form.prototype.topology.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/form.prototype.topology.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
