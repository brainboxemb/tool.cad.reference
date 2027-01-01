{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form.insert_loop",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/form.insert_loop.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/form.insert_loop.json)

Feature definitions \> form \> Form commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/form.insert_loop.json)

## Native command JSON Schema

Inserts an edge loop across the quads on either side of an edge. Result: vertices, faces (the halves with new ids), edges (the new edges). Its reference: model\_reference \{"command": "form.insert\_loop"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.insert_loop" ` | Yes |  |  |
| ` edge ` | ` array ` of (` integer `) | Yes | An edge the loop crosses: \[a, b\], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` at ` | ` number ` | No | Where along the edge, from its first vertex | default: ` 0.5 `; minimum: ` 0 `; maximum: ` 1 ` |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |


### Structure: ` edge `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": 0.25,
    "cmd": "form.insert_loop",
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
  "description": "Inserts an edge loop across the quads on either side of an edge. Result: vertices, faces (the halves with new ids), edges (the new edges). Its reference: model_reference {\"command\": \"form.insert_loop\"}.",
  "examples": [
    {
      "at": 0.25,
      "cmd": "form.insert_loop",
      "edge": [
        1,
        2
      ],
      "form": "F1"
    }
  ],
  "properties": {
    "at": {
      "default": 0.5,
      "description": "Where along the edge, from its first vertex",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "cmd": {
      "const": "form.insert_loop"
    },
    "edge": {
      "description": "An edge the loop crosses: [a, b], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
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
  "title": "form.insert_loop",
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
| `form.insert_loop` | `form`, `edge` [a, b], `at` (0 to 1 from a, default 0.5), `preview` | `vertices`, `faces` (the halves of the quads it split that got new ids), `edges` (the new edges across them); the loop runs across the quads on either side of the edge, from each to the one beyond its opposite edge, until it closes, meets the cage's boundary or a face that is not a quad (which takes the new vertex) |
