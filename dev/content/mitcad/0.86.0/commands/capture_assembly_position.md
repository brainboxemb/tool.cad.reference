{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "capture_assembly_position",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/capture_assembly_position.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/capture_assembly_position.json)

Positions of an assembly

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/capture_assembly_position.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

## Positions of an assembly

A **Position** is a named, saved state of an assembly: the values of its
joints' free motions and of chosen parameters. A sketch of one component
can project another component's edges, faces and vertices as a Position
has them, so that features of a chassis are placed by a carriage at
several points of its travel, or by a five-axis mechanism in several
states, from one assembly definition: no copy of a component is made.
The design itself stays as it is; each projection stays where its own
Position puts its source. Code: `core/model/src/assembly_positions.rs`
(the data), `core/model/src/document/assembly_positions.rs` (the
commands and the definition a Position is evaluated in),
`core/model/src/recompute/positions.rs` (the evaluation) and
`core/model-api/src/assembly_positions.rs`.

```json
{"cmd": "drive_joint", "joint": "Slide", "values": {"tz": 40}}
{"cmd": "capture_assembly_position", "name": "Low"}
{"cmd": "drive_joint", "joint": "Slide", "values": {"tz": 120}}
{"cmd": "capture_assembly_position", "name": "High"}
{"cmd": "sketch.project", "sketch": "F9", "source": "F4:side(c1)", "body": "F4.b0",
 "occurrence": "O2", "position": "Low"}
{"cmd": "sketch.project", "sketch": "F9", "source": "F4:side(c1)", "body": "F4.b0",
 "occurrence": "O2", "position": "High"}
```

- `capture_assembly_position` `{name?, parameters?}` (Capture Position,
  in the Assemble group): a new Position, `Position1`, `Position2`, … when
  no name is given. It keeps the value of every free motion of the joints
  before the marker (mm, radians; `joint_value`), but a motion that a
  motion link couples to one it keeps already, and a motion driven by an
  expression of other parameters: that one follows its parameters
  (parameter-driven kinematics), and the Position keeps those it is told
  to. `parameters` names the parameters it keeps (a number in mm or
  radians, a text as its text); left out, the configuration's options. A
  design with nothing to keep is refused. One undo step.
- `recapture_assembly_position` `{position, parameters?}`: the Position
  captured again where the design is now, its id and name kept, so the
  projections made in it follow; the same parameters unless others are
  named.
- `rename_assembly_position` `{position, new_name}`: the projections
  keep it (they name its id). `delete_assembly_position` `{position}`:
  answer `deleted` (the id) and `users`, the sketches that still name it;
  their projections keep their last geometry and warn that the saved
  position is no longer in the design. Ids are never reused.
- `show_assembly_position` `{position}` (Show Position): the design's
  joints driven to the Position's values (within their limits, the
  motions linked to them following, as Play Study keeps a step) and its
  parameters set, one undo step. Projections made in Positions do not
  move.
- `position` names a Position by its name, else by its id. Each command's
  answer is the Position: `id`, `name`, `joints` (`joint`, its `name`,
  `motion`, `value`), `parameters` (`name`, `value` or `text`) and
  `users`. The `assembly_positions` query lists them all as
  `{"positions": […]}`.
- `sketch.project` with `position` (Project, with the Position picked
  beside the source): an edge, a face or a vertex of another component's
  body, picked with `occurrence` (and `context`), or with `section` its
  section, seen where the Position places both occurrences and as it
  makes the body. Always linked; the projection's `link` keeps the
  Position's id (`{"source", "target", "position"}`), so another
  projection of the same edge in another Position is a curve of its own.
  Refused for another sketch's curves, construction planes, axes and
  points, intersection curves, geometry of the sketch's own component and
  together with `assembly_link`.
- `set_projection_position` `{sketch, projection, position?}`: the
  Position a linked projection of another component's body sees its
  source in, picked again (the index in the `sketch` query's
  `projections`); `position` null or left out: the design as it is. One
  undo step; the projected curves follow.
- **Evaluation.** Before a recompute goes through the timeline, each
  Position a feature before the marker uses is evaluated as the design's
  own definition with the Position's parameters set and its joints driven
  to its values, through the whole timeline, with the features that use
  Positions left out (none sees itself), in the document's cache: what
  the Position does not change comes from the cache. A projection in a
  Position reads the placements of both occurrences (inside flexible ones
  too) and the source component's bodies at the end of that evaluation,
  recorded as reads in the Position (`Read::InPosition`,
  `Read::PositionProblem`), so it is evaluated again when the Position
  gives something else. A Position that gives the same keeps the
  projection's cached result.
- **Editing the source.** A dimension of the source that the Position
  does not keep (the carriage's hole diameter) changes in every Position:
  each projection follows. A parameter the Position keeps takes the
  Position's value there.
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
- **Unchanged:** a projection without a Position, the configuration
  chosen, joint drags, Drive Joint and motion study playback work as
  before; a design without Positions evaluates nothing more.
- File: `assembly_positions` (`id`, `name`, `joints`: `{"joint",
  "motion", "value"}`, `parameters`: `{"name", "value"}` or `{"name",
  "text"}`), left out without Positions.
- Tests: `core/model-tests/joints/src/assembly_positions_3395_tests.rs`
  (the reporter's sliding carriage: two projections in two Positions stay
  when a third is shown, a common dimension edited moves both, the same
  with a motion study's steps; a five-axis mechanism with coupled joints
  and a parameter-driven axis saved and reopened without a copy, a
  renamed Position kept; the problems in words; the ordinary projection,
  configuration, drag and study unchanged).


## Positions with flexible occurrences

- `capture_assembly_position` (and `recapture_assembly_position`) take,
  beside the joints' own values, per flexible occurrence each free motion
  of the joints that move inside it (its component's, and those of
  flexible occurrences nested in it) at its value there, as the `joints`
  query's `flexible` lists them; but a motion that a motion link couples
  to a joint outside the occurrence (the design's own joint, or one of
  another flexible occurrence kept already), a motion coupled inside the
  occurrence to one kept already, and a motion driven by an expression of
  other parameters that the occurrence keeps no value of its own for:
  those follow.
