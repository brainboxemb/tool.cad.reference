{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "form.scale",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/form.scale.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/form.scale.json)

Form: subdivision surfaces from a control cage: \`form\` and \`form.\*\`

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/form.scale.json)

## Native command JSON Schema

Scales cage vertices, edges and faces about a centre. Result: moved. Its reference: model\_reference \{"command": "form.scale"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.scale" ` | Yes |  |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` center ` | ` array ` of (` number `) | No | The centre; left out: the selection's centre | minItems: ` 3 `; maxItems: ` 3 ` |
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
  "description": "Scales cage vertices, edges and faces about a centre. Result: moved. Its reference: model_reference {\"command\": \"form.scale\"}.",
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
      "description": "The centre; left out: the selection's centre",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Form: subdivision surfaces from a control cage: `form` and `form.*`

| Command | Fields | Result |
|---|---|---|
| `form.scale` | `form`, `vertices`, `edges`, `faces`, `factor` (every axis) or `factors` [x, y, z] (not zero), `center` (default: the selection's centre), `preview` | `moved` |
