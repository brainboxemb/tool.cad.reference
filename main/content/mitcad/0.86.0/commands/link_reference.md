{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "link_reference",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/link_reference.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/link_reference.json)

Reference Faces and Reference Edges

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/link_reference.json)

## Native command JSON Schema

Link a detached Reference Geometry (reference\_faces) or Reference Edges to its sources again (mitcad#3200); refused with what to select again when a source cannot be read, the reference then stays detached; one undo step. Result: feature, linked (true), status. Its reference: model\_reference \{"command": "link\_reference"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "link_reference" ` | Yes |  |  |
| ` feature ` | ` string ` | Yes | The detached reference\_faces or reference\_edges feature | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "link_reference",
    "feature": "F5"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Link a detached Reference Geometry (reference_faces) or Reference Edges to its sources again (mitcad#3200); refused with what to select again when a source cannot be read, the reference then stays detached; one undo step. Result: feature, linked (true), status. Its reference: model_reference {\"command\": \"link_reference\"}.",
  "examples": [
    {
      "cmd": "link_reference",
      "feature": "F5"
    }
  ],
  "properties": {
    "cmd": {
      "const": "link_reference"
    },
    "feature": {
      "description": "The detached reference_faces or reference_edges feature",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "feature"
  ],
  "title": "link_reference",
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

Reference Faces and Reference Edges

| Command | Fields | Result |
| --- | --- | --- |
| `link_reference` | `feature`: a detached `reference_faces` or `reference_edges` | `feature`, `linked` (true), `status` |

## Reference Faces and Reference Edges

Faces or an edge chain of bodies of the design, also of bodies of other
components, reused as 3D geometry of the feature's component and linked
to their sources (`features/reference_geometry.rs`). Each source is one
body with its picks and, for a body of another component, its link as a
Derive's (`{"source": <occurrence path>, "target": <path>}`, mitcad#324):

- **Detached** (`detached`, written by `detach_reference`): the
  definition keeps the shape the reference had: for faces `{"brep": <the
  surface body's B-rep data, as a base feature's>, "faces": [<its faces'
  names in the kernel's face order>]}`, the body coming back with the
  same face names so that later features keep their picks (since
  mitcad#3475 also `"curves"`, its curves' own names: [Reference Geometry
  curves kept through Detach](#reference-geometry-curves-kept-through-detach-mitcad3475)); for edges
  `{"curves": [<fixed curves, as a fixed path's>]}`. Its sources are kept
  for `link_reference` but not read, and it refers to nothing: the
  sources may change or be deleted.

The link is changed by two commands, each one undo step (`Detach <name>`,
`Link <name>`):

```json
{"cmd": "detach_reference", "feature": "F5"}
{"cmd": "link_reference", "feature": "F5"}
```

`detach_reference` refuses another feature ("only a reference of faces
or edges is detached"), a detached reference and one without a result at
the marker. `link_reference` refuses a linked reference, and a link that
would fail: "the reference cannot be linked to its sources: " with the
reason the feature would give; it then stays detached (an `edit_feature`
with new sources and no `detached` links it to them). The `timeline`
query gives each reference's `source_link`: `"linked"` or `"detached"`.

## Reference Geometry curves kept through Detach

- `link_reference` drops the kept shape as before; the linked curves are
  named as they were.
