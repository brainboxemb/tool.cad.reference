{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form.set_positions",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/form.set_positions.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/form.set_positions.json)

Feature definitions \> form \> Form commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/form.set_positions.json)

## Native command JSON Schema

Puts cage vertices where they were dragged; undo step Drag in \<Form\>. Its reference: model\_reference \{"command": "form.set\_positions"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.set_positions" ` | Yes |  |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` positions ` | ` array ` of (` object `) | Yes | Where each vertex goes |  |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |


### Structure: ` positions `

- ` Array item ` — ` object `
    - ` at ` — ` array ` of (` number `) (required in this object): Where it goes, mm; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` vertex ` — ` integer ` (required in this object): A vertex: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "form.set_positions",
    "form": "F1",
    "positions": [
      {
        "at": [
          12,
          0,
          0
        ],
        "vertex": 2
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts cage vertices where they were dragged; undo step Drag in <Form>. Its reference: model_reference {\"command\": \"form.set_positions\"}.",
  "examples": [
    {
      "cmd": "form.set_positions",
      "form": "F1",
      "positions": [
        {
          "at": [
            12,
            0,
            0
          ],
          "vertex": 2
        }
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "form.set_positions"
    },
    "form": {
      "description": "The Form (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "positions": {
      "description": "Where each vertex goes",
      "items": {
        "additionalProperties": false,
        "properties": {
          "at": {
            "description": "Where it goes, mm",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "vertex": {
            "description": "A vertex: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
            "type": "integer"
          }
        },
        "required": [
          "vertex",
          "at"
        ],
        "type": "object"
      },
      "type": "array"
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
    "positions"
  ],
  "title": "form.set_positions",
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
| `form.set_positions` | `form`, `positions` [{`vertex`, `at` [x, y, z]}] (a drag: where each vertex goes, in the whole cage), `preview` | undo step `Drag in Form1` |
