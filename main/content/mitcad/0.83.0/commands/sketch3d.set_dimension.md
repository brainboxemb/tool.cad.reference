{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sketch3d.set_dimension",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/sketch3d.set_dimension.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/sketch3d.set_dimension.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\`

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/sketch3d.set_dimension.json)

## Native command JSON Schema

Changes a dimension's value; a driven one becomes driving. Its reference: model\_reference \{"command": "sketch3d.set\_dimension"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.set_dimension" ` | Yes |  |  |
| ` dimension ` | ` string ` | Yes | The dimension (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` value ` | ` number \| string ` | Yes | Its value: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.set_dimension",
    "dimension": "k3",
    "sketch": "F1",
    "value": "w"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a dimension's value; a driven one becomes driving. Its reference: model_reference {\"command\": \"sketch3d.set_dimension\"}.",
  "examples": [
    {
      "cmd": "sketch3d.set_dimension",
      "dimension": "k3",
      "sketch": "F1",
      "value": "w"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.set_dimension"
    },
    "dimension": {
      "description": "The dimension (k<n>)",
      "type": "string"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "value": {
      "description": "Its value: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "dimension",
    "value"
  ],
  "title": "sketch3d.set_dimension",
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

3D sketches: `spatial_sketch` and `sketch3d`

| Command | Fields | Result |
|---|---|---|
| `sketch3d.set_dimension` | `dimension` (`k3`), `value` | a number or expression changes its own parameter, a parameter's name binds it to that parameter, `name = expression` renames its parameter and sets it; a value that uses the dimension's own parameter keeps that parameter as a user parameter, and its bare name only moves it there (result `user_parameters` and `notes`, as `sketch.set_dimension`'s; see [Values](commands.md#values)); a driven one becomes driving; undo step `Edit Dimension in 3DSketch1` |

## Values

- **A sketch dimension's value that uses the dimension's own parameter**
  (mitcad#1535), by its name or through other parameters
  (`BuckleDiameter * 2` in the dimension of `BuckleDiameter`), keeps
  that parameter, with its name, expression and value, as a user
  parameter, and the dimension takes the value as a new parameter of its
  own (the next free `d<n>`; `Slot = BuckleDiameter * 2` names it `Slot`),
  in the same `sketch.set_dimension` and undo step. Every expression,
  configuration and comment that names the parameter keeps it. The bare
  name (`BuckleDiameter`) only moves the parameter to the user parameters
  and makes the dimension use it, at the same value. The result's
  `user_parameters` lists what moved (`name`, `dimension`, and the
  `parameter` the dimension uses now) and its `notes` say it
  (`BuckleDiameter is now a user parameter (5 mm); dimension k3 is d7 =
  BuckleDiameter * 2`), and its `note_messages` in plain words for a
  person (`…; the dimension is d7 = BuckleDiameter * 2`, mitcad#1612: a
  sketch command's `warnings` and `notes` are the agents', with ids, and
  `warning_messages` and `note_messages` beside them what the application
  shows). A parameter that another dimension of the sketch
  uses as well stays the sketch's: the dimension only gets a parameter of
  its own. `BuckleDiameter = BuckleDiameter * 2` (the own name on the
  left) names and sets the own parameter as before, so it is refused as a
  circular reference, as any parameter's own name in its own expression
  is (`set_parameter`). A 3D sketch's dimensions follow the same rule in
  `sketch3d.set_dimension`, with the same result fields (mitcad#1550).

## 3D sketches: `spatial_sketch` and `sketch3d`

**Editing** in the application (mitcad#1526, app/COMMANDS.md "3D sketch
editing") sends these commands as an API client would: a relation or a
dimension added from the selection (`sketch3d.add_constraint`,
`sketch3d.add_dimension` without `value`: at what it measures; several
alignments merged into one step), `sketch3d.set_dimension` and
`sketch3d.set_driven` from the list, `sketch3d.remove` of a relation, a
dimension or the selection (`dependents` once the user takes them),
`sketch3d.fix`, `sketch3d.detach`, `sketch3d.attach` and
`sketch3d.replace_reference` with a source picked in the view, and
`sketch3d.drag` with `preview` while a point, a curve (its points by one
offset) or a tangent handle is dragged, without it on release. Tests:
`core/model-tests/api/src/sketch3d_tests.rs`
(`tangent_handles_curves_and_dimensions_are_edited`),
`core/model/src/spatial_sketch_tests.rs` (`a_dragged_tangent_handle_stays`)
and CLI `sketch3d_edit` (W2, W3 and W17 through the commands).

### 3D sketches: `spatial_sketch` and `sketch3d` > Fillet of 3D sketches

**Editing it later.** The radius is a dimension like any other:
`sketch3d.set_dimension` (or a parameter bound to it) moves the tangent
points and the centre, the corner stays. Undo restores the corner whole:
the lines end at it again with their own lengths.
