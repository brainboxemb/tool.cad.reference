{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "detach_reference",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/detach_reference.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/detach_reference.json)

Feature definitions \> reference\_faces, reference\_edges \> Linked and detached references

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/detach_reference.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Feature definitions > reference_faces, reference_edges > Linked and detached references

| Command | Fields | Result |
| --- | --- | --- |
| `detach_reference` | `feature`: a linked `reference_faces` or `reference_edges` that built at the marker | `feature`, `linked` (false), `status`. Refused in words: another feature (`only a reference of faces or edges is detached`), a detached reference (`the reference is detached already`) and one without a result at the marker (`the reference has no shape to keep: it must build at the timeline marker`) |

#### Feature definitions > reference_faces, reference_edges > Linked and detached references

- **Detached** (`detached`, written by `detach_reference`): the definition
  keeps the shape the reference had, and the reference refers to nothing:
  its sources are kept for `link_reference` but not read, and they may
  change or be deleted.
  - Of a `reference_faces`: `{"brep": <the body's B-rep data, as a base
    feature's, its curves included>, "faces": [<its faces' names in the
    kernel's face order>], "curves": [<its curves' names>]}`. The body
    comes back with the same face names, so that later features keep their
    picks; none for a body of curves only.
  - `curves`: the own name of each free curve of the body (the `<curve>` of
    its edge name `E{<curve>|<curve>}`) in the kernel's order of its free
    curves, the order its B-rep data keeps; `null` for a curve without one.
    Left out when no curve has a name (a body without curves) and in files
    written without it: their detached curves come back without names
    (link the reference again, or pick the curve again). So a sweep or pipe
    path, a loft rail, a projection or an Intersect on a curve of the body
    still finds it after `detach_reference`, while the sources change or
    are deleted, through undo and redo, and after saving and reopening.
  - `Kernel::free_curve_names` reads the names when the reference is
    detached; `Kernel::with_free_curve_names` gives them back to the body
    read from the kept B-rep data, after its faces are named, as a new
    shape (the shape it is given is left as it is). Names that are not one
    per free curve, or a name given twice, are refused in words; the
    reference then fails with "the kept shape of this detached reference
    does not match its curve names".
  - Of a `reference_edges`: `{"curves": [<fixed curves, as a fixed
    path's>]}`.

The link is changed by two commands, each one undo step (`Detach <name>`,
`Link <name>`):

```json
{"cmd": "detach_reference", "feature": "F5"}
{"cmd": "link_reference", "feature": "F5"}
```
