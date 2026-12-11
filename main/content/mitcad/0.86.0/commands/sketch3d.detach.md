{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch3d.detach",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch3d.detach.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch3d.detach.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\`

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch3d.detach.json)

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
| `sketch3d.detach` | `points` | removes each point's attachment, or its Point on Curve and Midpoint relations with reference curves (a reference curve nothing uses any more goes with them); the point stays where it is, free as far as the other relations allow (`removed`) |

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

### 3D sketches: `spatial_sketch` and `sketch3d` > Linked references of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, and an `attach`
relation of `sketch3d.add_constraint` take every source: a curve source
puts the point on the curve. `sketch3d.detach` removes a point's
attachment or its relations with reference curves, and a record nothing
uses any more goes with its last user (also when its last relation is
removed or its last point deleted). The `sketch3d` query lists the records
in `references`: [{`id` (`k3` or `c7`), `kind` (`point`, `curve`, or
`face` for an On Face relation, mitcad#1549),
`source`, `body`, `occurrence` (the link's source path), `mode` (`include`
or `project`), `users` (the attached point, or the relations with the
reference curve), `status` (`ok`, `failed` with its `message`, or `unknown`
when the last evaluation stopped before it)}].

### 3D sketches: `spatial_sketch` and `sketch3d` > Points on faces of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, and an `on_face`
relation of `sketch3d.add_constraint` (`{"type": "on_face", "point":
"p3", "source": {...}}`) put a point on a face. `sketch3d.detach` removes
a point's On Face relations with its other links. The `sketch3d` query
lists each On Face relation in `constraints` and in `references` with
`kind` `face`, its `body`, `occurrence`, `users` (the point) and `status`.
