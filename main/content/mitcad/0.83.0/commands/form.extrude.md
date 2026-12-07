{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "form.extrude",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/form.extrude.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/form.extrude.json)

Form: subdivision surfaces from a control cage: \`form\` and \`form.\*\`

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/form.extrude.json)

## Native command JSON Schema

Extrudes cage faces along their normals. Result: vertices, faces (the side faces); the faces moved keep their ids. Its reference: model\_reference \{"command": "form.extrude"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.extrude" ` | Yes |  |  |
| ` distance ` | ` number ` | Yes | mm along the faces' normals; negative: inwards |  |
| ` faces ` | ` array ` of (` integer `) | Yes | The faces: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |


### Structure: ` faces `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "form.extrude",
    "distance": 10,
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
  "description": "Extrudes cage faces along their normals. Result: vertices, faces (the side faces); the faces moved keep their ids. Its reference: model_reference {\"command\": \"form.extrude\"}.",
  "examples": [
    {
      "cmd": "form.extrude",
      "distance": 10,
      "faces": [
        3
      ],
      "form": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "form.extrude"
    },
    "distance": {
      "description": "mm along the faces' normals; negative: inwards",
      "type": "number"
    },
    "faces": {
      "description": "The faces: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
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
    "preview": {
      "default": false,
      "description": "Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "form",
    "faces",
    "distance"
  ],
  "title": "form.extrude",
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
| `form.extrude` | `form`, `faces`, `distance` (along the faces' normals, each vertex along the mean of its faces'; negative: inwards), `preview` | `vertices`, `faces` (the side faces on the edges round the selection); the faces moved keep their ids |
