{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "detach_reference",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/detach_reference.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/detach_reference.json)

Reference Faces and Reference Edges

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/detach_reference.json)

## Native command JSON Schema

Detach a Reference Geometry (reference\_faces) or Reference Edges from its sources (mitcad#3200, mitcad#3360): it keeps the body or curve it has now and no longer follows them; one undo step. Result: feature, linked (false), status. Its reference: model\_reference \{"command": "detach\_reference"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "detach_reference" ` | Yes |  |  |
| ` feature ` | ` string ` | Yes | The reference\_faces or reference\_edges feature, linked and built at the marker | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "detach_reference",
    "feature": "F5"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Detach a Reference Geometry (reference_faces) or Reference Edges from its sources (mitcad#3200, mitcad#3360): it keeps the body or curve it has now and no longer follows them; one undo step. Result: feature, linked (false), status. Its reference: model_reference {\"command\": \"detach_reference\"}.",
  "examples": [
    {
      "cmd": "detach_reference",
      "feature": "F5"
    }
  ],
  "properties": {
    "cmd": {
      "const": "detach_reference"
    },
    "feature": {
      "description": "The reference_faces or reference_edges feature, linked and built at the marker",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "feature"
  ],
  "title": "detach_reference",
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
| `detach_reference` | `feature`: a linked `reference_faces` or `reference_edges` that built at the marker | `feature`, `linked` (false), `status` |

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

The rest of [Reference Geometry: curves picked, a lone body's STEP
part](#reference-geometry-curves-picked-a-lone-bodys-step-part-mitcad3441):
a detached `reference_faces` keeps its curves' own names beside its
faces' names, so a sweep or pipe path, a loft rail, a projection or an
Intersect on a curve of the body still finds it after `detach_reference`,
while the sources change or are deleted, through undo and redo, and after
saving and reopening.
