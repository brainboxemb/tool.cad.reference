{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "recapture_assembly_position",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/recapture_assembly_position.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/recapture_assembly_position.json)

Assembly poses and positions \> Positions of an assembly

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/recapture_assembly_position.json)

## Native command JSON Schema

Captures a Position again where the design is now, keeping its id and name, so that the projections made in it follow. One undo step. Result: as capture\_assembly\_position. Its reference: model\_reference \{"command": "recapture\_assembly\_position"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "recapture_assembly_position" ` | Yes |  |  |
| ` position ` | ` string ` | Yes | The saved Position: its name, or its id |  |
| ` parameters ` | ` array ` of (` string `) | No | The parameters it keeps, by name; those it kept when left out |  |


### Structure: ` parameters `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "recapture_assembly_position",
    "position": "Low"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Captures a Position again where the design is now, keeping its id and name, so that the projections made in it follow. One undo step. Result: as capture_assembly_position. Its reference: model_reference {\"command\": \"recapture_assembly_position\"}.",
  "examples": [
    {
      "cmd": "recapture_assembly_position",
      "position": "Low"
    }
  ],
  "properties": {
    "cmd": {
      "const": "recapture_assembly_position"
    },
    "parameters": {
      "description": "The parameters it keeps, by name; those it kept when left out",
      "items": {
        "type": "string"
      },
      "type": "array"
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
  "title": "recapture_assembly_position",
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
| `recapture_assembly_position` | `position` (required), `parameters` (those it kept when left out) | the Position; captured again where the design stands, its id and name kept, so the projections made in it follow; one undo step `Capture Low Again` |

#### Assembly poses and positions > Positions of an assembly > Positions with flexible occurrences

- **Captured:** `capture_assembly_position` and
  `recapture_assembly_position` take, beside the joints' own values, per
  flexible occurrence each free motion of the joints that move inside it
  (its component's, and those of flexible occurrences nested in it) at
  its value there, as the `joints` query's `flexible` lists them; but a
  motion that a motion link couples to a joint outside the occurrence
  (the design's own joint, or one of another flexible occurrence kept
  already), a motion coupled inside the occurrence to one kept already,
  and a motion driven by an expression of other parameters that the
  occurrence keeps no value of its own for: those follow.
