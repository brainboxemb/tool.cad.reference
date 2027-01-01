{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_annotation",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_annotation.json)

Annotations \> \`delete\_annotation\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_annotation.json)

## Native command JSON Schema

Deletes an annotation (name) or several (names). Its reference: model\_reference \{"command": "delete\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_annotation" ` | Yes |  |  |
| ` name ` | ` string ` | No | The annotation (measurement) by its name (Distance1) | minLength: ` 1 ` |
| ` names ` | ` array ` of (` string `) | No | Several annotations by their names |  |


### Structure: ` names `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_annotation",
    "name": "Distance1"
  },
  {
    "cmd": "delete_annotation",
    "names": [
      "Distance1",
      "Note1"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes an annotation (name) or several (names). Its reference: model_reference {\"command\": \"delete_annotation\"}.",
  "examples": [
    {
      "cmd": "delete_annotation",
      "name": "Distance1"
    },
    {
      "cmd": "delete_annotation",
      "names": [
        "Distance1",
        "Note1"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_annotation"
    },
    "name": {
      "description": "The annotation (measurement) by its name (Distance1)",
      "minLength": 1,
      "type": "string"
    },
    "names": {
      "description": "Several annotations by their names",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "delete_annotation",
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

Annotations > `delete_annotation`

| Command | Fields | Result |
|---|---|---|
| `delete_annotation` | `name`, or `names` of several | one undo step `Delete Distance1` / `Delete 3 annotations` |

# Drawing annotations

Each command and query of this topic has one entry, a heading with its
name: [`add_annotation`](#add_annotation), [`edit_annotation`](#edit_annotation),
[`delete_annotation`](#delete_annotation), [`annotations`](#annotations-1),
[`next_datum_letter`](#next_datum_letter),
[`geometric_characteristics`](#geometric_characteristics),
[`set_annotation_text_height`](#set_annotation_text_height),
[`annotation_text_height`](#annotation_text_height) (the model's
annotations); [`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation),
[`delete_drawing_annotation`](#delete_drawing_annotation),
[`propose_drawing_welds`](#propose_drawing_welds),
[`drawing_pick`](#drawing_pick), [`drawing_snap`](#drawing_snap),
[`drawing`](#drawing) (a drawing's annotations, picks and sheets);
[`edit_drawing_sheet`](#edit_drawing_sheet),
[`edit_drawing_title_block`](#edit_drawing_title_block) (sheets and title
blocks); [`sheet_metal_list`](#sheet_metal_list). The sections before
the entries say what the entries share: the annotations' fields, the
picks on a drawing's views, the annotation types and how they are drawn.
