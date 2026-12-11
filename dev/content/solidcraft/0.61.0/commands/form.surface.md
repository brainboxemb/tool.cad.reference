{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "form.surface",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/form.surface.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/form.surface.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/form.surface.json)

Form Surface

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` face ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` continuity ` | [` FormContinuity `](#input-json-schema-type-formcontinuity) | No |  |  |
| ` partition ` | ` boolean \| null ` | No |  |  |
| ` reattach ` | [` SurfaceMapping `](#input-json-schema-type-surfacemapping) \| ` null ` | No | Required only for retained-source repair; preserves the existing guide counts and sculpt offsets. |  |
| ` segments ` | ` array ` of (` integer `) | No |  | default: ` [2, 2] `; minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` reattach `

- ` anyOf 1 ` — [` SurfaceMapping `](#input-json-schema-type-surfacemapping)
- ` anyOf 2 ` — ` null `

### Structure: ` segments `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Referenced types

#### Input JSON Schema type FormContinuity

` string ` \| ` integer `

A continuity: \`g0\`, \`g1\` or \`g2\`, or its number (0, 1 or 2).

- ` anyOf 1 ` — ` string `: pattern: ` "^\\s*[gG][0-4]\\s*$" `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type SurfaceMapping

` object `

An explicit logical chart correspondence, never inferred during repair.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` reverse_u ` | ` boolean ` | Yes |  |  |
| ` reverse_v ` | ` boolean ` | Yes |  |  |
| ` swap ` | ` boolean ` | Yes |  |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FormContinuity": {
      "anyOf": [
        {
          "pattern": "^\\s*[gG][0-4]\\s*$",
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A continuity: `g0`, `g1` or `g2`, or its number (0, 1 or 2)."
    },
    "SurfaceMapping": {
      "additionalProperties": false,
      "description": "An explicit logical chart correspondence, never inferred during repair.",
      "properties": {
        "reverse_u": {
          "type": "boolean"
        },
        "reverse_v": {
          "type": "boolean"
        },
        "swap": {
          "type": "boolean"
        }
      },
      "required": [
        "swap",
        "reverse_u",
        "reverse_v"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "body": {
      "type": "string"
    },
    "continuity": {
      "$ref": "#/$defs/FormContinuity"
    },
    "face": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "partition": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "reattach": {
      "anyOf": [
        {
          "$ref": "#/$defs/SurfaceMapping"
        },
        {
          "type": "null"
        }
      ],
      "description": "Required only for retained-source repair; preserves the existing guide counts and sculpt offsets."
    },
    "segments": {
      "default": [
        2,
        2
      ],
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "body",
    "face"
  ],
  "title": "Surface",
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
body, face: existing CAD source; segments?: [U,V] (2,2); continuity?:0|1. Edit interior guide points while retaining the source rim; Finish replaces that face in its solid. A retained-repair tool preview requires reattach:{swap,reverse_u,reverse_v} and unchanged guide counts.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.surface",
  "label": "Form Surface",
  "panel": "FORMS",
  "params": "body, face: existing CAD source; segments?: [U,V] (2,2); continuity?:0|1. Edit interior guide points while retaining the source rim; Finish replaces that face in its solid. A retained-repair tool preview requires reattach:{swap,reverse_u,reverse_v} and unchanged guide counts.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SURFACE"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/form.surface.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/form.surface.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/form.surface.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/form.surface.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/form.surface.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
