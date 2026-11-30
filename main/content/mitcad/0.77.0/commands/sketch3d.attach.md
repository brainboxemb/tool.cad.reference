{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "sketch3d.attach",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/sketch3d.attach.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/sketch3d.attach.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\` \> Linked references of 3D sketches

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/sketch3d.attach.json)

## Native command JSON Schema

Attaches a point to a source point, or puts it on a source curve or face. Its reference: model\_reference \{"command": "sketch3d.attach"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.attach" ` | Yes |  |  |
| ` point ` | ` string ` | Yes | The point (p\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` source ` | ` string \| object ` | Yes | The source: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |
| ` projected ` | ` boolean ` | No | The source projected onto the sketch's plane instead of in true 3D | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.attach",
    "point": "p1",
    "sketch": "F1",
    "source": "origin"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Attaches a point to a source point, or puts it on a source curve or face. Its reference: model_reference {\"command\": \"sketch3d.attach\"}.",
  "examples": [
    {
      "cmd": "sketch3d.attach",
      "point": "p1",
      "sketch": "F1",
      "source": "origin"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.attach"
    },
    "point": {
      "description": "The point (p<n>)",
      "type": "string"
    },
    "projected": {
      "default": false,
      "description": "The source projected onto the sketch's plane instead of in true 3D",
      "type": "boolean"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "source": {
      "description": "The source: \"origin\", or an object that names its kind by its keys ({\"body\", \"vertex\"}, {\"body\", \"edge\", \"at\"}, {\"body\", \"face\"}, {\"sketch\", \"point\"}, {\"sketch\", \"curve\", \"at\"}, {\"feature\"}), with \"occurrence\" (and \"context\") for another component's geometry",
      "type": [
        "string",
        "object"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "point",
    "source"
  ],
  "title": "sketch3d.attach",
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

3D sketches: `spatial_sketch` and `sketch3d` > Linked references of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.attach` | `point`, `source`, `projected` (default false) | a source point: an attachment; a source curve: a Point on Curve relation on its reference curve, made or reused (`reference`); `made` the relation. A point attached already is refused (Detach first) |

3D sketches: `spatial_sketch` and `sketch3d` > Points on faces of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.attach` | `point`, `source` a face | an On Face relation; `made` the relation. The same face twice is refused, `projected` is refused for a face; a point may lie on several faces (on two it slides along where they meet). A point attached to a source point is refused (Detach first) |

## 3D sketches: `spatial_sketch` and `sketch3d`

**The drawing tools** of the application (mitcad#1525, app/COMMANDS.md
"3D sketch drawing tools") send these commands as an API client would:
a Line's typed Offsets as `offsets` (a field not typed `null`, a typed 0
kept as a driving 0), Axis and Length as `axis`, `sense` and `length`,
Keep Axis as `axis` and `sense`, Keep Plane as `normal_axis` and
`normal_sense`, a snap's source as `start_source`, `end_source` or
`source`; what a curve's command does not take follows it in the same
undo step, merged with `merge_undo` (`Add Line in 3DSketch1`): an
attachment of a spline point or an arc's centre (`sketch3d.attach`), a
relation of a new point with the sketch's own curve (`point_on`,
`midpoint`), an offset typed for an arc's or a spline's point
(`sketch3d.add_dimension` of type `offset` from the point before it).
No command is only the tools'. Tests: `core/model-tests/api/src/sketch3d_tests.rs`
(`the_drawing_tools_commands_make_one_step_each`: offsets with an
explicit zero, Axis and Length, a free end's two degrees of freedom, a
merged Point on Curve undone as one step, a spline point's offset, a
Center Point Arc with Keep Plane, radius and arc length) and CLI
`sketch3d_tools` (the same on the geometry kernel with a Midpoint snap of
a box edge that follows the box).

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
