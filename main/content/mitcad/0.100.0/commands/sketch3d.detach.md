{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.detach",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.detach.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.detach.json)

3D sketch commands \> Linked references of 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.detach.json)

## Native command JSON Schema

Removes points' attachments and their relations with reference curves. Its reference: model\_reference \{"command": "sketch3d.detach"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.detach" ` | Yes |  |  |
| ` points ` | ` array ` of (` string `) | Yes | The points (p\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` points `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.detach",
    "points": [
      "p1"
    ],
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes points' attachments and their relations with reference curves. Its reference: model_reference {\"command\": \"sketch3d.detach\"}.",
  "examples": [
    {
      "cmd": "sketch3d.detach",
      "points": [
        "p1"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.detach"
    },
    "points": {
      "description": "The points (p<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "points"
  ],
  "title": "sketch3d.detach",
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

3D sketch commands > Linked references of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.detach` | `points` | removes each point's attachment, its Point on Curve and Midpoint relations with reference curves (a reference curve nothing uses any more goes with them) and its On Face relations; the point stays where it is, free as far as the other relations allow (`removed`); `Detach` |

#### 3D sketch commands > Editing 3D sketches > Editing in the application

Editing in the application (app/COMMANDS.md "3D sketch editing") sends
these commands as an API client would: a relation or a dimension added
from the selection (`sketch3d.add_constraint`, `sketch3d.add_dimension`
without `value`: at what it measures; several alignments merged into one
step), `sketch3d.set_dimension` and `sketch3d.set_driven` from the list,
`sketch3d.remove` of a relation, a dimension or the selection
(`dependents` once the user takes them), `sketch3d.fix`,
`sketch3d.detach`, `sketch3d.attach` and `sketch3d.replace_reference` with
a source picked in the view, and `sketch3d.drag` with `preview` while a
point, a curve (its points by one offset) or a tangent handle is dragged,
without it on release. Tests: `core/model-tests/api/src/sketch3d_tests.rs`
(`tangent_handles_curves_and_dimensions_are_edited`),
`core/model/src/spatial_sketch_tests.rs` (`a_dragged_tangent_handle_stays`)
and CLI `sketch3d_edit` (W2, W3 and W17 through the commands).
