{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form.delete_loop",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/form.delete_loop.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/form.delete_loop.json)

Feature definitions \> form \> Form commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/form.delete_loop.json)

## Native command JSON Schema

Deletes the edge loop through an edge. Result: removed\_vertices, removed\_faces. Its reference: model\_reference \{"command": "form.delete\_loop"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.delete_loop" ` | Yes |  |  |
| ` edge ` | ` array ` of (` integer `) | Yes | An edge of the loop: \[a, b\], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |


### Structure: ` edge `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "form.delete_loop",
    "edge": [
      1,
      2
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
  "description": "Deletes the edge loop through an edge. Result: removed_vertices, removed_faces. Its reference: model_reference {\"command\": \"form.delete_loop\"}.",
  "examples": [
    {
      "cmd": "form.delete_loop",
      "edge": [
        1,
        2
      ],
      "form": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "form.delete_loop"
    },
    "edge": {
      "description": "An edge of the loop: [a, b], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
      "items": {
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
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
    "edge"
  ],
  "title": "form.delete_loop",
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
| `form.delete_loop` | `form`, `edge` [a, b], `preview` | `removed_vertices`, `removed_faces`: the edge loop through the edge (on along the edge across at each vertex of four quads) goes, the faces either side of it become one and its vertices between two edges go |
