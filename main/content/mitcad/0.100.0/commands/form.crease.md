{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form.crease",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/form.crease.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/form.crease.json)

Feature definitions \> form \> Form commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/form.crease.json)

## Native command JSON Schema

Creases cage edges and makes vertices corners, or smooths them again; undo step Crease in \<Form\>. Its reference: model\_reference \{"command": "form.crease"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.crease" ` | Yes |  |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` edges ` | ` array ` of (` array ` of (` integer `)) | No | The edges creased |  |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |
| ` sharpness ` | ` number \| null ` | No | Left out or null: sharp for good; a number: sharp for that many subdivision steps; 0: smooth again (the vertices no longer corners) | minimum: ` 0 ` |
| ` vertices ` | ` array ` of (` integer `) | No | The vertices made corners: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them) |  |


### Structure: ` edges `

- ` Array item ` — ` array ` of (` integer `): An edge: \[a, b\], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them); minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `

### Structure: ` vertices `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "form.crease",
    "edges": [
      [
        1,
        2
      ],
      [
        2,
        3
      ]
    ],
    "form": "F1"
  },
  {
    "cmd": "form.crease",
    "form": "F1",
    "sharpness": 0,
    "vertices": [
      5
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Creases cage edges and makes vertices corners, or smooths them again; undo step Crease in <Form>. Its reference: model_reference {\"command\": \"form.crease\"}.",
  "examples": [
    {
      "cmd": "form.crease",
      "edges": [
        [
          1,
          2
        ],
        [
          2,
          3
        ]
      ],
      "form": "F1"
    },
    {
      "cmd": "form.crease",
      "form": "F1",
      "sharpness": 0,
      "vertices": [
        5
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "form.crease"
    },
    "edges": {
      "description": "The edges creased",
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
    "sharpness": {
      "description": "Left out or null: sharp for good; a number: sharp for that many subdivision steps; 0: smooth again (the vertices no longer corners)",
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "vertices": {
      "description": "The vertices made corners: ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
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
  "title": "form.crease",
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
| `form.crease` | `form`, `edges`, `vertices` (made corners), `sharpness` (left out or null: sharp for good; a number: that many steps; 0: smooth again, and the vertices not corners), `preview` | undo step `Crease in Form1` |
