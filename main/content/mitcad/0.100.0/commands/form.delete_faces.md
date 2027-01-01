{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form.delete_faces",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/form.delete_faces.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/form.delete_faces.json)

Feature definitions \> form \> Form commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/form.delete_faces.json)

## Native command JSON Schema

Deletes cage faces; the cage opens there. Result: removed\_faces, removed\_vertices. Its reference: model\_reference \{"command": "form.delete\_faces"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.delete_faces" ` | Yes |  |  |
| ` faces ` | ` array ` of (` integer `) | Yes | The faces: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |


### Structure: ` faces `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "form.delete_faces",
    "faces": [
      6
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
  "description": "Deletes cage faces; the cage opens there. Result: removed_faces, removed_vertices. Its reference: model_reference {\"command\": \"form.delete_faces\"}.",
  "examples": [
    {
      "cmd": "form.delete_faces",
      "faces": [
        6
      ],
      "form": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "form.delete_faces"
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
    "faces"
  ],
  "title": "form.delete_faces",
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
| `form.delete_faces` | `form`, `faces`, `preview` | `removed_faces`, `removed_vertices` (those no face uses any more); the cage opens there |
