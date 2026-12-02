{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "rename_parameter",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/rename_parameter.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/rename_parameter.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/rename_parameter.json)

## Native command JSON Schema

Renames a parameter; the expressions that use it follow. Its reference: model\_reference \{"command": "rename\_parameter"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_parameter" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The parameter by its name | minLength: ` 1 ` |
| ` new_name ` | ` string ` | Yes | Its new name: not a unit, function or constant | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_parameter",
    "name": "w",
    "new_name": "width"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a parameter; the expressions that use it follow. Its reference: model_reference {\"command\": \"rename_parameter\"}.",
  "examples": [
    {
      "cmd": "rename_parameter",
      "name": "w",
      "new_name": "width"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_parameter"
    },
    "name": {
      "description": "The parameter by its name",
      "minLength": 1,
      "type": "string"
    },
    "new_name": {
      "description": "Its new name: not a unit, function or constant",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name",
    "new_name"
  ],
  "title": "rename_parameter",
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

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `rename_parameter` | `name`, `new_name` | |

### Values > Formulas in the style of spreadsheets

- Function names and `PI` are case-insensitive (`FLOOR`, `Floor`,
  `floor`; `pi`); parameter names, units and `E` are not. A parameter
  name that is a function or `PI` in any case (`Max`, `pi`, `Sum`) is
  reserved: `add_parameter` and `rename_parameter` refuse it, and a design
  file or an import with such a parameter renames it (`Max_1`, a load
  warning or an import report row) and rewrites the expressions,
  configuration rows and features that use it.

## Comments

**Targets** take the field names of the `measure` query's picks:

| `target` | Pinned to | `label` | `place` |
|---|---|---|---|
| `{"feature": "F7"}` | a timeline feature, while it is in the timeline (also rolled back or suppressed) | its name, `Hole1` | its first body's (`F7.b0`) box centre; null without one |
| `{"body": "F2.b0", "occurrence": "O1/O4"}` | a body | its name, `Body1` | its box centre |
| `{"body": …, "face": "F2:side(…)", "occurrence": …}` | a face by topological name, or its pieces after splits | `Body1 › Extrude1 side face` (the feature that made the face and its role) | a planar face's middle on its plane (as `measure` gives it), else its box's middle |
| `{"body": …, "edge": "E{…}", "occurrence": …}` | an edge | `Body1 › edge` | its middle, else a straight edge's ends' middle or a circle's centre |
| `{"body": …, "vertex": "V{…}", "occurrence": …}` | a vertex | `Body1 › vertex` | its point |
| `{"sketch": "F1", "curve": "c4"}`, `"point": "p3"`, `"constraint": "k2"`, `"dimension": "k5"` | a sketch's curve, point, constraint or dimension (constraints and dimensions share the `k` numbers) | `Sketch1 › line c4`, `Sketch1 › point p3`, `Sketch1 › horizontal k2`, `Sketch1 › dimension k5` | the middle of the points it uses as the sketch last solved |
| `{"parameter": "width"}` | a parameter, by its name: a rename (`rename_parameter`, or a value slot's `name = expression`) rewrites the target in its own undo step, so the comment follows it and is not orphaned (mitcad#1305) | its name | null |
| `{"at": [x, y, z], "component": "C3", "occurrence": "O1/O4"}` | a free point in its component's coordinates (`component` empty or left out: the root), following the occurrence as an annotation's `at` does | `Point` | the point placed |
| `{"design": true}` | the whole design (mitcad#2010): a request about the design as a whole, also in an empty design before any geometry; alone (no other field, no `occurrence`); always found, so never orphaned; `false` is no target | `Design` | null |

## CAM: setups, operations and machines

- **Values** (depths, heights, stepovers, feeds, margins, tool sizes) are
  JSON numbers in millimetres, mm/min, rpm or degrees, whatever the
  design's units, or **expressions with units** that the design's
  parameters evaluate: `"0.25 in"`, `"thickness + 1"`; a bare number in
  an expression is in the design's length (or angle) unit. A feed's
  expression is a length per minute (`"40 in"` is 40 inches per minute).
  The program is written in millimetres or inches by the setup's
  `post.units` (`millimetres`, `inches`). An expression follows a
  `rename_parameter` of a parameter it names, in the rename's undo step
  (the toolpath stays up to date), and `delete_parameter` refuses a
  parameter a setup's or an operation's value uses, naming them (`the CAM
  setup Setup 1`, `the CAM operation Pocket 1 of Setup 1`); a feature's
  parameter a value uses stays as a user parameter when the feature is
  deleted (mitcad#1830).

## Parameters in drawings' texts

- **Renamed** (`rename_parameter`, a value slot's `name = expression`,
  Remove Name): the references in every drawing's notes, texts and title
  block fields follow in the same undo step, written `{param:NewName}`.
