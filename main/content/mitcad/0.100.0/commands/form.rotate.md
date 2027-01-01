{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form.rotate",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/form.rotate.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/form.rotate.json)

Feature definitions \> form \> Form commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/form.rotate.json)

## Native command JSON Schema

Turns cage vertices, edges and faces about an axis. Result: moved. Its reference: model\_reference \{"command": "form.rotate"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number ` | Yes | Radians, right-handed about the axis |  |
| ` axis ` | ` array ` of (` number `) | Yes | The axis' direction | minItems: ` 3 `; maxItems: ` 3 ` |
| ` cmd ` | ` "form.rotate" ` | Yes |  |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` edges ` | ` array ` of (` array ` of (` integer `)) | No | Edges |  |
| ` faces ` | ` array ` of (` integer `) | No | Faces: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) |  |
| ` origin ` | ` array ` of (` number `) | No | A point of the axis; left out: the selection's center | minItems: ` 3 `; maxItems: ` 3 ` |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |
| ` vertices ` | ` array ` of (` integer `) | No | Vertices: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) |  |


### Structure: ` axis `

- ` Array item ` — ` number `

### Structure: ` edges `

- ` Array item ` — ` array ` of (` integer `): An edge: \[a, b\], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them); minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `

### Structure: ` faces `

- ` Array item ` — ` integer `

### Structure: ` origin `

- ` Array item ` — ` number `

### Structure: ` vertices `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "angle": 0.5,
    "axis": [
      0,
      0,
      1
    ],
    "cmd": "form.rotate",
    "faces": [
      3
    ],
    "form": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turns cage vertices, edges and faces about an axis. Result: moved. Its reference: model_reference {\"command\": \"form.rotate\"}.",
  "examples": [
    {
      "angle": 0.5,
      "axis": [
        0,
        0,
        1
      ],
      "cmd": "form.rotate",
      "faces": [
        3
      ],
      "form": "F1"
    }
  ],
  "properties": {
    "angle": {
      "description": "Radians, right-handed about the axis",
      "type": "number"
    },
    "axis": {
      "description": "The axis' direction",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "form.rotate"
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
    "form": {
      "description": "The Form (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "origin": {
      "description": "A point of the axis; left out: the selection's center",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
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
    "form",
    "axis",
    "angle"
  ],
  "title": "form.rotate",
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
| `form.rotate` | `form`, `vertices`, `edges`, `faces`, `axis` [x, y, z] (its direction), `origin` (default: the selection's centre), `angle` (radians, right-handed), `preview` | `moved` |
