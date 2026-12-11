{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.set_projection_link",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.set_projection_link.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.set_projection_link.json)

Projection Link of projected geometry, and what a projection reused

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.set_projection_link.json)

## Native command JSON Schema

Projection Link: the Project results that list any of the entities follow their sources again (linked true) or keep their geometry where it is, fixed reference geometry, with their sources remembered (linked false); entity ids stay, so constraints and profiles that use them stay. Turning on needs a remembered source (a projection made linked, or with keep\_source); one that is gone or no longer matches its curves is refused in words and nothing changes. Section curves, a sketch's face outline, projections seen in a saved Position and projections linked to an assembly's file are not switched. One undo step. Result: changed (the entities), projections (how many), linked. Its reference: model\_reference \{"command": "sketch.set\_projection\_link"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_projection_link" ` | Yes |  |  |
| ` entities ` | ` array ` of (` string `) | Yes | Curves and points of the projections (c\<n\>, p\<n\>) |  |
| ` linked ` | ` boolean ` | Yes | Follow the source again; false keeps the geometry where it is | default: ` true ` |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` entities `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_projection_link",
    "entities": [
      "c4"
    ],
    "linked": false,
    "sketch": "F2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Projection Link: the Project results that list any of the entities follow their sources again (linked true) or keep their geometry where it is, fixed reference geometry, with their sources remembered (linked false); entity ids stay, so constraints and profiles that use them stay. Turning on needs a remembered source (a projection made linked, or with keep_source); one that is gone or no longer matches its curves is refused in words and nothing changes. Section curves, a sketch's face outline, projections seen in a saved Position and projections linked to an assembly's file are not switched. One undo step. Result: changed (the entities), projections (how many), linked. Its reference: model_reference {\"command\": \"sketch.set_projection_link\"}.",
  "examples": [
    {
      "cmd": "sketch.set_projection_link",
      "entities": [
        "c4"
      ],
      "linked": false,
      "sketch": "F2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.set_projection_link"
    },
    "entities": {
      "description": "Curves and points of the projections (c<n>, p<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "linked": {
      "default": true,
      "description": "Follow the source again; false keeps the geometry where it is",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "entities",
    "linked"
  ],
  "title": "sketch.set_projection_link",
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

## Projection Link of projected geometry, and what a projection reused

GitHub mitcad/Mitcad#1337: a Project result's link to its source can be
turned off and on again, and the application's Project applies each pick
at once (app/COMMANDS.md, "Project's picks applied at once and Projection
Link"). The sketch keeps the projections with Projection Link off in
`unlinked_projections` (`core/sketch/src/projection_link.rs`,
`core/model/src/document/projection_link.rs`), each as a `projections`
record: its source, body, link and entities.

```json
{"cmd": "sketch.project", "sketch": "F2", "source": {"sketch": "F1", "curve": "c5"},
 "linked": false, "keep_source": true}
{"cmd": "sketch.set_projection_link", "sketch": "F2", "entities": ["c9"], "linked": true}
```

- **`sketch.project` with `keep_source`** (default false, as before):
  without `linked`, the projection is made as an unlinked one (fixed
  reference geometry, joined to the unlinked projected geometry there) and
  its record goes to the sketch's `unlinked_projections`, so that its link
  can be turned on later. Ignored with `linked`, a `position` or
  `assembly_link` (linked anyway) and for a section. Without it an unlinked
  projection records nothing, as before.
- **`reused`** in `sketch.project`'s answer (with or without a link): the
  sketch's entities the projection used instead of new ones, the curves it
  left out as the same (`a curve is in the sketch already: not projected
  again`) and the points its new curves end on or its new points joined.
  `entities` stays the new entities only. The application's per-pick
  Project keeps them when another pick is taken back.
- **`sketch.set_projection_link`**: every Project result of the sketch
  that lists one of `entities` keeps its entities where they are and no
  longer follows its source (`linked` false; the record moves to
  `unlinked_projections`), or follows it again (`linked` true; the record
  moves back to `projections`, the last ones). Entity ids stay, so the
  constraints, dimensions and profiles that use them stay; turned on, the
  entities move to where the source is at the next evaluation, each the
  fresh curve of its kind most like it, as a linked projection follows.
  One undo step, `Projection Link Off in <sketch>` or `Projection Link On
  in <sketch>`. Answer: the sketch edit's report with `changed` (the
  entities of the projections that changed), `projections` (how many) and
  `linked`.
- Refusals, in words, nothing changed: an entity that does not exist;
  `the selected geometry follows its source already` and `… does not
  follow its source already`; `the selected geometry has no recorded
  source to link to: project its source again` (an unlinked projection
  made without `keep_source`, of this or an earlier version); section
  curves (Intersect), a sketch's face outline (`automatic`) and a
  projection seen in a saved Position keep their links (`the link of the
  selected geometry is not switched here: …`); geometry linked to an
  assembly's file is Freeze Projection's and Update Assembly
  Projections'. Turned on, a projection whose source is gone (`Projection
  Link cannot turn on: the source of the selected geometry is gone; the
  geometry stays where it is, unlinked`) or whose curves no longer match
  it is refused after the evaluation and the design is as before
  (`Document::all_or_nothing`).
- Deleting or converting an entity takes it out of its remembered record,
  which goes with its last entity, as with `projections`. Save Component
  and reparenting rewrite the records' links as the linked ones'; a copy
  of the sketch into another component remembers no sources. The `sketch`
  query lists `unlinked_projections` when there are any.
- A removal (`sketch.remove` and the edits that drop entities) that
  leaves a linked projection with no curve, only points the curves of
  other linked projections of the same kind use (a projection whose line
  was deleted while a later projection's line ends on its corner, as the
  application's Project takes a pick back), hands those points to the
  projection whose curve uses them, which follows them with that curve,
  and the emptied projection goes. A point no other projection's curve
  uses keeps its projection, as before.
- Tests: `core/sketch/src/projection_link_3836_tests.rs` (the record
  moved, its entities and ids kept, the refusals, a deleted line
  forgetting the record, `join_existing`'s `reused`, a removed projected
  line handing its shared corner to the other projection) and
  `core/model-tests/api/src/projection_link_3836_tests.rs` (a projection of
  another sketch's line made unlinked with `keep_source` stays when the
  source widens, links and follows with its id and the line drawn from its
  end, Undo and Redo, off again and through a save and reopen links again;
  an unlinked projection without `keep_source` and one whose source line
  was deleted refused; `reused` of a line projected after the whole
  sketch).
