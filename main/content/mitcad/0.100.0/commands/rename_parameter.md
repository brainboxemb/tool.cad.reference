{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_parameter",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_parameter.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_parameter.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_parameter.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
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

## Values

- `name = expression` in a slot (`"width = 40"`, `"width = d1 * 2"`)
  names the slot's parameter as it sets it, in the same command and undo
  step: the parameter the feature owns there (or the one the
  slot uses, when it already has that name) is renamed and takes the
  expression; without one, a new dimension parameter of that name is
  made. A name another parameter has, or an invalid name, rejects the
  command; for an invalid one the refusal says why (`Pattern Extent is not
  a parameter name: a name has no spaces, use letters, digits and _`, `mm
  is a unit, not a parameter name`), as in `add_parameter` and
  `rename_parameter`. A single `=` after a word is this form; expressions compare
  with `==`. Renames by any command keep configurations, bindings,
  explode views, the parameters that
  [saved Positions](assemblies.md#positions-of-an-assembly) set and the
  [comments](app-and-agents.md#comments) on a parameter in step.

### Values > Formulas in the style of spreadsheets

- Function names and `PI` are case-insensitive (`FLOOR`, `Floor`,
  `floor`; `pi`); parameter names, units and `E` are not. A parameter
  name that is a function or `PI` in any case (`Max`, `pi`, `Sum`) is
  reserved: `add_parameter` and `rename_parameter` refuse it, and a design
  file or an import with such a parameter renames it (`Max_1`, a load
  warning or an import report row) and rewrites the expressions,
  configuration rows and features that use it.

### Properties > Values that refer to other values

- **Renames.** `rename_parameter` (and a value slot's `name =
  expression`) renames the references to the parameter in every stored
  property value, in the same undo step, as in drawings' texts.

### Parameters and properties in drawings > Parameters in drawings' texts

- **Renamed** (`rename_parameter`, a value slot's `name = expression`,
  Remove Name): the references in every drawing's notes, texts and title
  block fields follow in the same undo step, written `{param:NewName}`.

### Assembly poses and positions > Positions of an assembly

- **What a Position keeps:** the value of every free motion of the
  joints before the marker (mm, radians; `joint_value`), but a motion
  that a motion link couples to one it keeps already, and a motion
  driven by an expression of other parameters: that one follows its
  parameters (parameter-driven kinematics), and the Position keeps those
  it is told to. A parameter is kept as a number in mm or radians, a
  text as its text. A parameter renamed later (`rename_parameter`, a
  value slot's `name = expression`, Remove Name) keeps its value in every
  Position that sets it, under its new name, in the rename's undo step;
  the rename alone recomputes nothing. `parameters` naming no parameter
  of the design is refused (`there is no parameter …`). A design with
  nothing to keep is
  refused (`there is nothing to capture: the design has no joint that
  moves and no parameter was chosen`).

### Exploded views > Explode views and edits of the design

- **Parameters.** A step's distance and angle follow a renamed parameter
  they name (`rename_parameter` and every other command that renames
  one), in the rename's undo step. `delete_parameter` refuses a parameter
  a step uses, naming the view (`parameter gap is used by the explode
  view Explode1`), and the `parameter_uses` query lists it; a feature's
  own parameter a step uses stays as a user parameter when the feature is
  deleted.

## A linked skeleton's parameters

- **Read only.** `set_parameter`, `rename_parameter`, `delete_parameter`,
  `set_parameter_group` and an import that changes one are refused
  (`parameter Width is a linked design's: change it in that design, then
  update the link`). `expression` is the value written out.

### CAM: setups, operations and machines > Values, ids and messages

- **Parameters:** an expression follows a `rename_parameter` of a
  parameter it names, in the rename's undo step (the toolpath stays up to
  date). `delete_parameter` refuses a parameter a setup's or an
  operation's value uses, naming them (`the CAM setup Setup 1`, `the CAM
  operation Pocket 1 of Setup 1`); a feature's parameter a value uses
  stays as a user parameter when the feature is deleted. The spacings of
  a setup's [toolpath patterns](#cam-toolpath-patterns-and-sort-by-tool)
  count as values of the setup.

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
| `{"parameter": "width"}` | a parameter, by its name: a rename (`rename_parameter`, or a value slot's `name = expression`) rewrites the target in its own undo step, so the comment follows it and is not orphaned | its name | null |
| `{"at": [x, y, z], "component": "C3", "occurrence": "O1/O4"}` | a free point in its component's coordinates (`component` empty or left out: the root), following the occurrence as an annotation's `at` does | `Point` | the point placed |
| `{"design": true}` | the whole design: a request about the design as a whole, also in an empty design before any geometry; alone (no other field, no `occurrence`); always found, so never orphaned; `false` is no target | `Design` | null |
| `{"cam_setup": 1}`, `{"cam_operation": 4}` | a CAM setup or an operation, by its `id` in `cam_setups`; alone. Ids are not given again, so a renamed or moved one keeps its comments, and a copy of an operation has none | its name, `Pocket 1` | null |
| `{"cam_pattern": 4}` | the toolpath pattern an operation is in, by that operation's id (a pattern has no id); alone. When the operation leaves the pattern, the target names another of its operations in the same undo step | its name, `Pattern 1` | null |
