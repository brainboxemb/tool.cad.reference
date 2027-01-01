{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_assembly_position",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_assembly_position.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_assembly_position.json)

Assembly poses and positions \> Positions of an assembly

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_assembly_position.json)

## Native command JSON Schema

Renames a Position; the projections made in it keep it. One undo step. Result: as capture\_assembly\_position. Its reference: model\_reference \{"command": "rename\_assembly\_position"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_assembly_position" ` | Yes |  |  |
| ` new_name ` | ` string ` | Yes | The new name |  |
| ` position ` | ` string ` | Yes | The saved Position: its name, or its id |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_assembly_position",
    "new_name": "Parked",
    "position": "Low"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a Position; the projections made in it keep it. One undo step. Result: as capture_assembly_position. Its reference: model_reference {\"command\": \"rename_assembly_position\"}.",
  "examples": [
    {
      "cmd": "rename_assembly_position",
      "new_name": "Parked",
      "position": "Low"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_assembly_position"
    },
    "new_name": {
      "description": "The new name",
      "type": "string"
    },
    "position": {
      "description": "The saved Position: its name, or its id",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "position",
    "new_name"
  ],
  "title": "rename_assembly_position",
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
| `rename_assembly_position` | `position`, `new_name` (both required; not empty, not another Position's) | the Position; the projections keep it (they name its id); one undo step `Rename Low` |
