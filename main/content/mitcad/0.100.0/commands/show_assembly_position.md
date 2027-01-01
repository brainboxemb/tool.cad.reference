{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "show_assembly_position",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/show_assembly_position.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/show_assembly_position.json)

Assembly poses and positions \> Positions of an assembly

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/show_assembly_position.json)

## Native command JSON Schema

Show Position: drives the design's joints to a Position's values and sets its parameters, as one undo step. Projections made in Positions stay where their own Positions put their sources. Result: as capture\_assembly\_position. Its reference: model\_reference \{"command": "show\_assembly\_position"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "show_assembly_position" ` | Yes |  |  |
| ` position ` | ` string ` | Yes | The saved Position: its name, or its id |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "show_assembly_position",
    "position": "Low"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show Position: drives the design's joints to a Position's values and sets its parameters, as one undo step. Projections made in Positions stay where their own Positions put their sources. Result: as capture_assembly_position. Its reference: model_reference {\"command\": \"show_assembly_position\"}.",
  "examples": [
    {
      "cmd": "show_assembly_position",
      "position": "Low"
    }
  ],
  "properties": {
    "cmd": {
      "const": "show_assembly_position"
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
  "title": "show_assembly_position",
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
| `show_assembly_position` | `position` | the Position; Show Position: the design's joints driven to the Position's values (within their limits, the motions linked to them following, as Play Study keeps a step) and its parameters set; one undo step `Show Low`. Projections made in Positions do not move |

#### Assembly poses and positions > Positions of an assembly > Positions with flexible occurrences

- **Applied:** when the Position is evaluated (a projection in it) or
  shown (`show_assembly_position`), each such value becomes the
  occurrence's own value of the motion, as `drive_joint` with
  `occurrence` keeps it (held within the joint's limits; a free start a
  drag kept gives way), after the design's own joints are driven. The
  component's design and its other occurrences do not change.
