{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "reattach_feature",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/reattach_feature.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/reattach_feature.json)

Linked faces followed by their names in the design, Update Link's preview and Re-attach

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/reattach_feature.json)

## Native command JSON Schema

Re-attach: a feature (a joint, a constraint, any feature) whose faces a linked design read again could not find takes the faces proposed for them (the reattach\_proposal query), everything else of it kept, one undo step; refused when none of its faces has a proposal. Result: uid. Its reference: model\_reference \{"command": "reattach\_feature"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "reattach_feature" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The feature to re-attach | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "reattach_feature",
    "uid": "F12"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Re-attach: a feature (a joint, a constraint, any feature) whose faces a linked design read again could not find takes the faces proposed for them (the reattach_proposal query), everything else of it kept, one undo step; refused when none of its faces has a proposal. Result: uid. Its reference: model_reference {\"command\": \"reattach_feature\"}.",
  "examples": [
    {
      "cmd": "reattach_feature",
      "uid": "F12"
    }
  ],
  "properties": {
    "cmd": {
      "const": "reattach_feature"
    },
    "uid": {
      "description": "The feature to re-attach",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "reattach_feature",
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

## Linked faces followed by their names in the design, Update Link's preview and Re-attach

GitHub mitcad/Mitcad#1242: a linked board whose width and hole positions
changed in its own Sketch1 (no feature added or removed) broke every
drawing dimension and joint on its faces at Update Link, because
[Faces of a linked design followed when it is read
again](#faces-of-a-linked-design-followed-when-it-is-read-again-mitcad3087)
found a face only on its old surface. The faces keep their names
`<feature>:import(<j>)`; what changed is how a face of the old bodies is
found in the new ones (`core/model/src/document/linked_faces.rs`):

- **Each linked body records where it comes from.** A body of a linked
  design (a design's bodies as one base feature, its chosen parts, or a
  design linked with its components) keeps `source` in the base feature's
  body: `{"body": "O3/F2.b0", "faces": [["F2:side(c1[c4,c2])"], …]}`, the
  body in the design (after the occurrences it is placed through, when the
  design's bodies come in as one, so two placements of one body are told
  apart) and the names of each of its faces there, sorted, in the body's
  face order (face `i` is `import(<first face + i>)`), unpainted faces too.
  A record only: it changes neither the body nor its evaluation; the
  reference renames pass over it. A mesh body records none; a kernel that
  cannot list faces' names records a body without faces.
- **Found by its names first.** A face is the one face of the new body of
  the same id that has a name only it had among the old body's faces and
  only that face has among the new body's, when both bodies record names of
  the same body of the design, on a surface of the same type (a plane
  stays a plane, a round face a round face). So a side moved by a width
  change and a hole moved along the board are their faces, wherever they
  are now, and the drawing's dimensions and the joints on them show and
  follow the new sizes.
- **Then by its geometry**, as before, where the names do not tell: a
  body whose faces are named by their places in the design (a body read
  there from a STEP or other file, or linked there: `import(…)` names), a
  link saved before the record, a face whose names changed. Never as a
  face that another old face is by its names: a face that is gone is not
  taken for its neighbour that now lies where it was.
- **Gone, with a proposal.** A face found by neither is gone as before
  (`<feature>:replaced(<feature>:import(<j>))`, the update's line per
  feature). When the old and the new body have as many faces and the face
  at its place in the new body's face order is on a surface of the same
  type (and is not another old face by its names), that face is proposed:
  the new body records it in `source.proposed`. Nothing uses it until the
  person confirms it (Re-attach, below).
- **Links saved before.** A link whose bodies have no record yet reads its
  unchanged file once when the design opens (`update_links`, no undo
  step, nothing said): the file is the revision its bodies were read from,
  so the names it gives are theirs; the next change then finds faces by
  them. `update_link` (Update Link) leaves such a read to the next opening
  and changes only what changed. A link shown by its envelope, a board and
  a design without bodies record nothing.

**Update Link's preview.** `update_link` takes `"hold_if_breaking": true`:
an update that would leave items broken is then not made, and the answer
says `"held": true` with them in `broken`, found as the update itself
finds them; the design and its undo history stay as they were. Either way
the answer lists `broken`: each `{"kind", "name"}`, `kind` one of
`joint`, `as_built_joint`, `constraint`, `motion_link`, `feature` (with
`feature`, its uid), `annotation` (the model's) or `drawing_annotation`
(with `drawing`, `sheet`, `annotation` (its number) and `type`).

```json
{"cmd": "update_link", "component": "Brace", "hold_if_breaking": true}
→ {"updated": ["C1"], "held": true, "messages": [], "layers_left_out": [],
   "broken": [{"kind": "drawing_annotation", "name": "Drawing1", "drawing": "D1",
               "sheet": "Sheet1", "annotation": 3, "type": "linear"}]}
```

The query `link_update_preview` (`component` and `base` as `update_link`
takes them) answers the same without changing anything, made or not:
`updated` (the components it would update), `messages` (with the lines of
the faces it would mark as gone), `layers_left_out` and `broken`. Both read
the linked files, so MCP runs neither (file IO); `mitcad-cli run` does
(`--query` for the preview).

**Re-attach.** The query `reattach_proposal` (`{"pick": <any JSON>}`: a
drawing's pick, a joint's origin, a feature's definition, a face's name)
answers `pick` with each face marked gone replaced by the face proposed
for it, also inside edges' and vertices' names, or `null` when none is
proposed. The command `reattach_feature` (`{"uid": "F12"}`) puts the
proposed faces into a feature's definition, everything else of it (its
parameters, offsets, limits) as it was, one undo step `Re-attach
<name>`; refused with nothing changed when none of its faces has a
proposal ("Joint1 uses no geometry of a linked design that another was
proposed for; pick it again in its panel"). A drawing's annotation takes
its new pick through `edit_drawing_annotation`'s `picks`, its format,
tolerance, place and texts kept.

Unchanged: the link's file and version, when links are read, unrelated
features and annotations, appearances, and mesh bodies.

Code: `core/model/src/document/linked_faces.rs` (`linked_source`,
`found_by_name`, `claimed`, `proposal`, `Document::reattach_proposal`,
`Document::reattach_feature`, `Document::link_lacks_face_names`),
`link_updates.rs` (`Document::update_link_checked`), `features/base.rs`
(`LinkedSource`). Tests: `core.model` (`linked_faces.rs`: a moved side and
holes found by their names, reordered too; names of another placement or
surface type, or two faces', tell nothing; a gone face not taken for its
neighbour; a proposal only at its place in a body of as many faces;
`import(…)` names tell nothing), `core/model-tests/links/src/linked_face_names_3643_tests.rs`
(the record, kept in the file, given once to a link saved before when the
design opens and not by Update Link; an update asked to hold that breaks
nothing is made; the proposal in a pick and an edge's name, none
elsewhere), `cli.link_face_names_reported` (the board of the report:
five drawing dimensions and two joints kept with the new values and
places after its Sketch1 edit, by Update Link, by the opening and for a link
saved before the record; a hole gone: held with that dimension
alone listed, then broken alone).
