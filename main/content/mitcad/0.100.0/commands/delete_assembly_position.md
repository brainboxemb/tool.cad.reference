{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_assembly_position",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_assembly_position.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_assembly_position.json)

Assembly poses and positions \> Positions of an assembly

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_assembly_position.json)

## Native command JSON Schema

Deletes a Position. The projections made in it keep their last geometry and say that it is gone. One undo step. Result: deleted (its id), users (the sketches that still name it). Its reference: model\_reference \{"command": "delete\_assembly\_position"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_assembly_position" ` | Yes |  |  |
| ` position ` | ` string ` | Yes | The saved Position: its name, or its id |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_assembly_position",
    "position": "Low"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a Position. The projections made in it keep their last geometry and say that it is gone. One undo step. Result: deleted (its id), users (the sketches that still name it). Its reference: model_reference {\"command\": \"delete_assembly_position\"}.",
  "examples": [
    {
      "cmd": "delete_assembly_position",
      "position": "Low"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_assembly_position"
    },
    "position": {
      "description": "The saved Position: its name, or its id",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "position"
  ],
  "title": "delete_assembly_position",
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

Assembly poses and positions > Positions of an assembly

| Command | Fields | Result |
|---|---|---|
| `delete_assembly_position` | `position` | `deleted` (its id), `users` (the sketches that still name it); their projections keep their last geometry and warn that the saved position is gone; one undo step `Delete Low` |
