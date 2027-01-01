{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form.scale",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/form.scale.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/form.scale.json)

Feature definitions \> form \> Form commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/form.scale.json)

## Native command JSON Schema

Scales cage vertices, edges and faces about a center. Result: moved. Its reference: model\_reference \{"command": "form.scale"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.scale" ` | Yes |  |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` center ` | ` array ` of (` number `) | No | The center; left out: the selection's center | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edges ` | ` array ` of (` array ` of (` integer `)) | No | Edges |  |
| ` faces ` | ` array ` of (` integer `) | No | Faces: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) |  |
| ` factor ` | ` number ` | No | One factor for every axis (not zero) |  |
| ` factors ` | ` array ` of (` number `) | No | Instead of factor: factors along x, y and z (not zero) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |
| ` vertices ` | ` array ` of (` integer `) | No | Vertices: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) |  |


### Structure: ` center `

- ` Array item ` — ` number `

### Structure: ` edges `

- ` Array item ` — ` array ` of (` integer `): An edge: \[a, b\], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them); minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `

### Structure: ` faces `

- ` Array item ` — ` integer `

### Structure: ` factors `

- ` Array item ` — ` number `

### Structure: ` vertices `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "form.scale",
    "faces": [
      3
    ],
    "factor": 1.5,
    "form": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Scales cage vertices, edges and faces about a center. Result: moved. Its reference: model_reference {\"command\": \"form.scale\"}.",
  "examples": [
    {
      "cmd": "form.scale",
      "faces": [
        3
      ],
      "factor": 1.5,
      "form": "F1"
    }
  ],
  "properties": {
    "center": {
      "description": "The center; left out: the selection's center",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "form.scale"
    },
    "edges": {
      "description": "Edges",
      "items": {
        "description": "An edge: [a, b], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
        "items": {
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "faces": {
      "description": "Faces: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
      "items": {
        "type": "integer"
      },
      "type": "array"
    },
    "factor": {
      "description": "One factor for every axis (not zero)",
      "type": "number"
    },
    "factors": {
      "description": "Instead of factor: factors along x, y and z (not zero)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "form": {
      "description": "The Form (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "preview": {
      "default": false,
      "description": "Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag",
      "type": "boolean"
    },
    "vertices": {
      "description": "Vertices: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
      "items": {
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "form"
  ],
  "title": "form.scale",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Feature definitions > form > Form commands

| Command | Fields | Result |
|---|---|---|
| `form.scale` | `form`, `vertices`, `edges`, `faces`, `factor` (every axis) or `factors` [x, y, z] (not zero), `center` (default: the selection's centre), `preview` | `moved` |

## Form: one edit that turns and moves

Each picked vertex p goes to R (S (p - c)) + c + `by`, where c is `origin`
(the selection's centre when left out), S scales along the fixed x, y and
z axes by `factors`, before the turn, and R turns about the x axis by
`angles[0]`, then about the y axis by `angles[1]`, then about the z axis
by `angles[2]`, the axes fixed (R = Rz Ry Rx, as Move/Copy's Free Move).
On a symmetric cage it keeps the halves equal as the other moves do: a
mirrored vertex moves by the mirror image of the motion, and a vertex on
the symmetry plane stays on it. With `preview` the answer has the edited
`cage` and its `limit` mesh, and nothing changes. Refused in words as the
other moves: nothing picked (`nothing is selected`), an angle, a move or
an origin that is no finite number (`the turn and the move must be
finite`), and as `form.scale` a factor that is zero or no finite number
(`a scale factor must be finite and not zero`).
