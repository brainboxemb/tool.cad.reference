{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_appearance",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_appearance.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_appearance.json)

Appearances

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_appearance.json)

## Native command JSON Schema

Deletes a document appearance; bodies and faces that used it get the default look. Result: bodies, faces. Its reference: model\_reference \{"command": "delete\_appearance"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_appearance" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The appearance |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_appearance",
    "id": "red_gloss"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a document appearance; bodies and faces that used it get the default look. Result: bodies, faces. Its reference: model_reference {\"command\": \"delete_appearance\"}.",
  "examples": [
    {
      "cmd": "delete_appearance",
      "id": "red_gloss"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_appearance"
    },
    "id": {
      "description": "The appearance",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "delete_appearance",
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

Appearances

| Command | Fields | Result |
|---|---|---|
| `delete_appearance` | `id` | `bodies`: those that used it, which get the default look, and `faces` (`{"body", "face"}`) that used it, which get their body's, in the same undo step `Delete Appearance Red`; it also goes from the materials' lists of appearances and the components' choices |

## Optimize Design: unused resources

- The single-item deletes (`delete_appearance`, `delete_material`,
  `delete_print_profile`, `remove_sketch_block`, `remove_property_type`,
  `cam_machine_delete`, `cam_my_post_delete`, `delete_parameter`,
  `delete_table`) keep their own refusals.

## Appearances that follow a feature's faces

- The `appearances` query lists the features of each appearance as
  `features` (when there are any); `delete_appearance` takes the links
  away and answers their features as `features`. Deleting a feature takes
  its link away; undo brings both back. Discard History, which removes
  the features, first gives the faces each link paints its appearance as
  per-face appearances, in the same undo step, so they look the same.
  Optimize Design keeps an appearance a link names.
