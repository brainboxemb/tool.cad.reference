{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_projection_position",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_projection_position.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_projection_position.json)

Assembly poses and positions \> Positions of an assembly

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_projection_position.json)

## Native command JSON Schema

Changes the Position a linked projection of another component's body sees its source in; position left out or null: the design as it is. One undo step; the projected geometry follows. Result: sketch, projection, position, warnings. Its reference: model\_reference \{"command": "set\_projection\_position"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_projection_position" ` | Yes |  |  |
| ` projection ` | ` integer ` | Yes | The projection's index in the sketch's projections | minimum: ` 0 ` |
| ` sketch ` | ` string ` | Yes | The sketch (F\<n\>) |  |
| ` position ` | ` string \| null ` | No | The saved Position: its name, or its id |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_projection_position",
    "position": "Low",
    "projection": 0,
    "sketch": "F7"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes the Position a linked projection of another component's body sees its source in; position left out or null: the design as it is. One undo step; the projected geometry follows. Result: sketch, projection, position, warnings. Its reference: model_reference {\"command\": \"set_projection_position\"}.",
  "examples": [
    {
      "cmd": "set_projection_position",
      "position": "Low",
      "projection": 0,
      "sketch": "F7"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_projection_position"
    },
    "position": {
      "description": "The saved Position: its name, or its id",
      "type": [
        "string",
        "null"
      ]
    },
    "projection": {
      "description": "The projection's index in the sketch's projections",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "The sketch (F<n>)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "projection"
  ],
  "title": "set_projection_position",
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
| `set_projection_position` | `sketch` (F<n>), `projection` (the index in the `sketch` query's `projections`, from 0) (both required), `position` (null or left out: the design as it is) | `sketch`, `projection`, `position`, `warnings`; the Position a linked projection of another component's body sees its source in, picked again; one undo step, the projected curves follow |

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

#### Assembly poses and positions > Positions of an assembly > Projections in a Position

- **Project in a Position:** `sketch.project` with `position` (Project,
  with the Position picked beside the source) projects an edge, a face or
  a vertex of another component's body, picked with `occurrence` (and
  `context`), or with `section` its section, seen where the Position
  places both occurrences and as it makes the body. Always linked; the
  projection's `link` keeps the Position's id (`{"source", "target",
  "position"}`), so another projection of the same edge in another
  Position is a curve of its own. Refused for another sketch's curves,
  construction planes, axes and points, intersection curves, geometry of
  the sketch's own component and together with `assembly_link`. Its
  Position is picked again with
  [`set_projection_position`](#positions-of-an-assembly).

- **Problems** keep the projection's geometry as the sketch's definition
  keeps it, as for any linked projection that cannot follow. Deleting a
  Position, capturing it again and `set_projection_position` first have
  the sketches that use it keep their projections where they are shown
  (`Document::followed_sketch`, in the same undo step), so a deleted
  Position's projections stay where they were. The warning says in
  words: the Position is gone (`the saved position it uses is no longer
  in the design`), a joint it sets is gone or does not hold at its value
  (`a joint cannot hold at the value the saved position gives it`), a
  parameter it sets is gone or refuses its value, the occurrence the
  source is in is gone (`the occurrence it is projected from, or the one
  of this sketch, is no longer in the design`), the body or the edge is
  gone (as for any linked projection). The agents' detail names the
  Position, joint or parameter.
