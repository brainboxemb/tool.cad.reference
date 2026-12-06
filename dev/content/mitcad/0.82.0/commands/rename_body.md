{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "rename_body",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/rename_body.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/rename_body.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/rename_body.json)

## Native command JSON Schema

Renames a body. Its reference: model\_reference \{"command": "rename\_body"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_body" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | Its new name | minLength: ` 1 ` |
| ` uid ` | ` string ` | Yes | The body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_body",
    "name": "Lid",
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a body. Its reference: model_reference {\"command\": \"rename_body\"}.",
  "examples": [
    {
      "cmd": "rename_body",
      "name": "Lid",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_body"
    },
    "name": {
      "description": "Its new name",
      "minLength": 1,
      "type": "string"
    },
    "uid": {
      "description": "The body (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid",
    "name"
  ],
  "title": "rename_body",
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
| `rename_body` | `uid` (body), `name` | |

## Folders of the Bodies folder

- Body names are unique within a component (`rename_body` refuses a
  name another body of the same component has); bodies of different
  components may share one, as an imported design's do. A command that
  takes a body by name finds the first body of that name at the marker;
  give the uid where names repeat.

## Reference Faces and Reference Edges

Faces or an edge chain of bodies of the design, also of bodies of other
components, reused as 3D geometry of the feature's component and linked
to their sources (`features/reference_geometry.rs`). Each source is one
body with its picks and, for a body of another component, its link as a
Derive's (`{"source": <occurrence path>, "target": <path>}`, mitcad#324):

- **`reference_faces`** makes one new surface body `<F>.b0`: each
  source's faces copied in place (as `offset_surface` copies them at 0)
  and moved into the feature's coordinates by its link. Source j's faces
  are named `<F>:inst<j+1>(<F>:offset(<face>))`. The copies of several
  sources stay separate faces of one body (a compound): faces of two
  bodies that touch are never sewn into a solid. The body is renamed with
  `rename_body` and exported with that name as one body (STEP writes the
  body's name).

## Reference Geometry collections

A `reference_faces` ([Reference Faces and Reference
Edges](#reference-faces-and-reference-edges-mitcad3200); the UI's
**Reference Geometry**) collects whole bodies, faces and edges of bodies
of any component as one body that follows them. Each source, one body
seen through its occurrence link, holds one of:

- **Export:** the body is written with its name (`rename_body`) to STEP,
  IGES and BRep, its curves included, alone (`bodies`) and with the whole
  design. In STEP it is a product of its own named after it (a body with
  curves never shares the design's one part with other bodies, and alone
  in a component it is a part of its own placed in the component's,
  `geometry/io/src/xcaf.cpp`, `TreeWriter::is_part`), holding
  its solids (`MANIFOLD_SOLID_BREP`), its faces (`SHELL_BASED_SURFACE_MODEL`)
  and its curves (`GEOMETRIC_CURVE_SET`); a collection of faces only is
  written as surface bodies are (mitcad#2958). A body of curves only
  listed for a mesh format (STL, OBJ, 3MF, USDZ) is refused: `BC_1 holds
  only curves, which STL files cannot hold: export it to STEP, IGES or
  BRep`; with the whole design it is left out of such a file.
