{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "capture_assembly_position",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/capture_assembly_position.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/capture_assembly_position.json)

Assembly poses and positions \> Positions of an assembly

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/capture_assembly_position.json)

## Native command JSON Schema

Capture Position: keeps the values of the joints' free motions (but those a motion link or an expression of other parameters drives) and of chosen parameters as a named Position of the assembly. A projection made in it (sketch.project with position) sees its source where the Position puts it, while the design moves on. One undo step. Result: id, name, joints \{joint, name, motion, value; occurrence and occurrence\_name for a flexible occurrence's own value\}, parameters \{name, value or text\}, users (sketches). Its reference: model\_reference \{"command": "capture\_assembly\_position"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "capture_assembly_position" ` | Yes |  |  |
| ` name ` | ` string ` | No | Its name; Position1, Position2, ... when left out |  |
| ` parameters ` | ` array ` of (` string `) | No | The parameters it keeps, by name (a configuration's options when left out; \[\] for none) |  |


### Structure: ` parameters `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "capture_assembly_position",
    "name": "Low",
    "parameters": [
      "travel"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Capture Position: keeps the values of the joints' free motions (but those a motion link or an expression of other parameters drives) and of chosen parameters as a named Position of the assembly. A projection made in it (sketch.project with position) sees its source where the Position puts it, while the design moves on. One undo step. Result: id, name, joints {joint, name, motion, value; occurrence and occurrence_name for a flexible occurrence's own value}, parameters {name, value or text}, users (sketches). Its reference: model_reference {\"command\": \"capture_assembly_position\"}.",
  "examples": [
    {
      "cmd": "capture_assembly_position",
      "name": "Low",
      "parameters": [
        "travel"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "capture_assembly_position"
    },
    "name": {
      "description": "Its name; Position1, Position2, ... when left out",
      "type": "string"
    },
    "parameters": {
      "description": "The parameters it keeps, by name (a configuration's options when left out; [] for none)",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "capture_assembly_position",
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
| `capture_assembly_position` | `name` (`Position1`, `Position2`, … when left out; a name another Position has is refused), `parameters` (the parameters it keeps, by name; the configuration's options when left out; `[]` for none) | the Position (below); Capture Position (the Assemble group): a new Position of the joints' values and the parameters; one undo step `Capture Low` that recomputes nothing |

### Assembly poses and positions > Positions of an assembly

```json
{"cmd": "drive_joint", "joint": "Slide", "values": {"tz": 40}}
{"cmd": "capture_assembly_position", "name": "Low"}
{"cmd": "drive_joint", "joint": "Slide", "values": {"tz": 120}}
{"cmd": "capture_assembly_position", "name": "High"}
{"cmd": "sketch.project", "sketch": "F9", "source": "F4:side(c1)", "body": "F4.b0",
 "occurrence": "O2", "position": "Low"}
{"cmd": "sketch.project", "sketch": "F9", "source": "F4:side(c1)", "body": "F4.b0",
 "occurrence": "O2", "position": "High"}
{"cmd": "set_projection_position", "sketch": "F9", "projection": 0, "position": "High"}
```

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
