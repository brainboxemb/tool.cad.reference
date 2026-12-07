{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "update_assembly_projections",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/update_assembly_projections.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/update_assembly_projections.json)

Assembly projections and Freeze Projection

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/update_assembly_projections.json)

## Native command JSON Schema

Moves the entities of the design's assembly projections linked to an assembly to the curves its document gave (the assembly\_projection\_sources query of that assembly, its requests from this design's assembly\_projections query), one undo step; with repair, another file takes the place of a moved or missing assembly, refused unless every source is there under the same names. Result: updated, messages, label, kept. Its reference: model\_reference \{"command": "update\_assembly\_projections"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` assembly ` | ` string ` | Yes | The assembly's path as the projections record it |  |
| ` cmd ` | ` "update_assembly_projections" ` | Yes |  |  |
| ` file ` | ` string ` | Yes | The file the assembly's document was read from; with repair, the file that takes its place |  |
| ` sources ` | ` array ` of (` object `) | Yes | The sources array of assembly\_projection\_sources |  |
| ` base ` | ` string ` | No | The design's folder; left out: the design file's |  |
| ` repair ` | ` boolean ` | No | file takes the place of a moved or missing assembly | default: ` false ` |


### Structure: ` sources `

- ` Array item ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "assembly": "holder.mitcad",
    "cmd": "update_assembly_projections",
    "file": "/designs/holder.mitcad",
    "sources": []
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves the entities of the design's assembly projections linked to an assembly to the curves its document gave (the assembly_projection_sources query of that assembly, its requests from this design's assembly_projections query), one undo step; with repair, another file takes the place of a moved or missing assembly, refused unless every source is there under the same names. Result: updated, messages, label, kept. Its reference: model_reference {\"command\": \"update_assembly_projections\"}.",
  "examples": [
    {
      "assembly": "holder.mitcad",
      "cmd": "update_assembly_projections",
      "file": "/designs/holder.mitcad",
      "sources": []
    }
  ],
  "properties": {
    "assembly": {
      "description": "The assembly's path as the projections record it",
      "type": "string"
    },
    "base": {
      "description": "The design's folder; left out: the design file's",
      "type": "string"
    },
    "cmd": {
      "const": "update_assembly_projections"
    },
    "file": {
      "description": "The file the assembly's document was read from; with repair, the file that takes its place",
      "type": "string"
    },
    "repair": {
      "default": false,
      "description": "file takes the place of a moved or missing assembly",
      "type": "boolean"
    },
    "sources": {
      "description": "The sources array of assembly_projection_sources",
      "items": {
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "assembly",
    "file",
    "sources"
  ],
  "title": "update_assembly_projections",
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

## Assembly projections and Freeze Projection

While a design is edited in place ("Edit in Place", mitcad#2321), what a
command picks of the assembly around it is fixed where it is now. A
projection of an edge or a face of the assembly can instead stay linked to
the assembly's **file** (Link to Assembly), so that the design, a file of
its own that opens on its own, follows a change of the assembly when it is
updated explicitly.

```json
{"cmd": "sketch.project", "sketch": "F4", "source": "F1:import(3)", "body": "F1.b0",
 "occurrence": "O5", "linked": true, "assembly_link": true}
{"cmd": "sketch.freeze_projection", "sketch": "F4", "entities": ["c7"]}
{"query": "assembly_projections", "base": "/designs", "design": "/designs/part.mitcad"}
{"query": "assembly_projection_sources", "requests": […], "check_names": false}
{"cmd": "update_assembly_projections", "assembly": "holder.mitcad",
 "file": "/designs/holder.mitcad", "sources": […], "repair": false}
```

- **`begin_edit_in_place`** takes `path`, the holder's file. Without it
  (an assembly not saved) Link to Assembly is refused.
- **`sketch.project` with `assembly_link`** (implies `linked`): the
  projections of the assembly around the design that the command made are
  kept as the sketch's `assembly_projections` instead of being frozen,
  in the command's undo step; the answer has `assembly_projections` (how
  many) and a line in `in_place_notices`. A record holds `assembly` (the
  assembly's file, relative to the design's folder when it is in the
  design's project, as a link path is recorded; rewritten by Save As as
  links are), `component` (the linked component in the assembly that
  stands for the design), `edited` (the placement of it the design was
  edited in: the first one, the reference from then on), `occurrence`,
  `body` and `source` (the source's placement, body and face, edge or
  vertex by the **assembly's** names, found by geometry: mitcad#3557
  below),
  `outline`, `target` (the design's occurrence path to the sketch's
  component), `transform` (from the source body into the design, as the
  last update found it), `names` (the placements' names, which a repair
  checks) and `entities`. The entities are fixed reference entities: they
  keep their last geometry at every evaluation; their ids stay through
  updates, so profiles, constraints and features on them stay. Refused in
  words, the projection taken back: outside the mode; a section, a chain
  or anything but a body's edge, face or vertex (vertices since
  mitcad#3557); geometry of another placement of the design itself (a
  second component linked from the same file) or an assembly the design
  itself links (`linking this geometry would make a circular reference
  …`), or geometry made from the design through other designs
  (mitcad#3557); an assembly not saved, or outside the design's project. The design policy's Reference Others applies as to any linked
  projection: a Component design must allow it for the reference.
  Without `assembly_link` a pick of the assembly is fixed as before.
- **`assembly_projections`** (query of the design): `assemblies`, one per
  assembly file: `assembly` (the recorded path), `file` (where it is
  followed to, null when it is not there), `problem` (why not, in words:
  moved or deleted, outside the project), `sketches`, and `requests`, what
  each projection needs: `sketch`, `index`, the record's places,
  `direction` (the sketch's normal in the design) and `design`.
- **`assembly_projection_sources`** (query of the assembly's document):
  `sources`, for each request in its order `sketch`, `index`, `curves` in
  the design's coordinates (`{"line": …}`, `{"conic": …}`, `{"point": …}`,
  as `Curve3` serializes), `transform`, or `problem` in words: the linked
  component or its placement gone, the design no longer linked there, the
  placement, body, face or edge gone, a circular reference; with
  `check_names` (a repair) also placements of other names.
- **`update_assembly_projections`** (command of the design): the entities
  of every projection recorded with `assembly` follow the curves `sources`
  give, each the fresh curve of its kind most like it (as a linked
  projection follows its source); one undo step `Update Assembly
  Projections`, none when nothing moved. A source with a problem, or
  curves that find nothing like them, keep their last geometry with a line
  in `messages` (counted in `kept`). The file must be where `assembly` is
  followed to. With `repair`, `file` takes the place of a moved or missing
  assembly: the records take its path, in one undo step `Repair Assembly
  Projections`, refused as a whole (`the chosen file cannot take the place
  of the assembly: …`) unless every source is there, under the same names.
  The answer: `updated` (sketches), `messages`, `label`, `kept`.
- **`sketch.freeze_projection`**: every linked projection and assembly
  projection that lists one of `entities` no longer follows its source;
  all their entities stay where they are, reference geometry with the Fix
  constraint (`fixed`), so the sketch's shape and what uses it stay; one
  undo step `Freeze Projection in <sketch>`, which Undo takes back. The
  answer has `frozen`, `linked` and `assembly` (how many of each went).
  Refused when none of them follows a source.
- Convert to Unlinked Sketch Geometry and Delete leave the entities they
  take out of their assembly projections, as out of linked projections.
- The `sketch` query lists a sketch's `assembly_projections`.

Code: `core/sketch/src/assembly_projection.rs` (the record, Freeze
Projection), `core/model/src/document/assembly_projections.rs` (Link to
Assembly, the list, the sources, the update), `core/model/src/document/
edit_in_place.rs` (where each body shown is in the holder). Tests:
`core/model-tests/api/src/assembly_projection_3496_tests.rs` (a linked
hole's circle extruded, the part opened alone, the hole moved and updated
after both designs reopen, Undo, Freeze Projection and its Undo; two
placements and a moved placement; a body gone; a moved assembly repaired,
another assembly refused; a circular reference refused while an unlinked
pick is fixed as before).


## Assembly projections: vertices, names by geometry, cycles through other designs

- **Vertices:** `sketch.project` with `assembly_link` takes a vertex of
  the assembly's bodies as it takes an edge or a face: its record's
  `source` is the vertex by the assembly's name, its entity a fixed
  reference point, and `update_assembly_projections` moves the point to
  where the vertex is now. Sections (Intersect) and chains stay refused:
  `only edges, faces and vertices of the assembly's bodies can be linked to
  the assembly …`.
