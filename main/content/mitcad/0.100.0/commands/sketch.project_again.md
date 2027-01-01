{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.project_again",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.project_again.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.project_again.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.project_again.json)

## Native command JSON Schema

Projects anew a linked projection that stopped following its source. Its reference: model\_reference \{"command": "sketch.project\_again"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.project_again" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` projection ` | ` integer \| string ` | No | Its index, an entity of it (c4) or its source's name; all that do not follow when left out |  |
| ` successor ` | ` string ` | No | For one whose source edge is gone: one of its candidates |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.project_again",
    "sketch": "F2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Projects anew a linked projection that stopped following its source. Its reference: model_reference {\"command\": \"sketch.project_again\"}.",
  "examples": [
    {
      "cmd": "sketch.project_again",
      "sketch": "F2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.project_again"
    },
    "projection": {
      "description": "Its index, an entity of it (c4) or its source's name; all that do not follow when left out",
      "type": [
        "integer",
        "string"
      ]
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "successor": {
      "description": "For one whose source edge is gone: one of its candidates",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "sketch.project_again",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.project_again` | `projection` (optional: its index in the sketch's `projections`, an entity of it such as `"c4"`, or its source's name; all the sketch's linked projections that do not follow when left out), `successor` (optional: for one whose source edge is gone, one of its `candidates`, the edge on its curve that took its place, which becomes its source; the projection with that candidate when `projection` is left out) | as other edits, and `again` (one per projection: `{"source", "carried": [{"from", "to"}], "kept": [{"entity", "held_by"}], "left": [constraints and dimensions]}`: the old entities and the new ones that took their place, the old ones kept as construction references with the constraints, dimensions, patterns, offsets, texts and curves that hold them, and the constraints and dimensions that stay on them) and `warnings` (what was kept and why, curves the same as another projection's, regions later features use that change their names); undo step `Project Again in Sketch1`; refused for a projection that follows its source and for one whose source is gone (one with `candidates` asks for a `successor`); see [Project Again](sketch-projections.md#project-again) |

### Projections > Projected curves as construction geometry

- `linked` stays its own choice. A linked construction curve follows its
  source as any projected curve does and keeps its flag; Project Again
  (`sketch.project_again`) of a projection whose curves are all
  construction geometry makes its new curves construction geometry too.

### Projections > Project Again

`sketch.project_again` (`sketch/again.rs`) repairs a linked projection
that did not follow its source at the last evaluation: one that kept its
geometry (`kept`: its curves do not match the source's) or has entities
that found nothing like them (`unfollowed`) or that match nothing of the
source (`stale`). Its source must be there (a `lost` one is for [Clean Up
Stale Projections](#clean-up-stale-projections)). The projection is made
anew from the source's curves as that evaluation found them, as
`sketch.project` makes it (joined to the other projections of the same
body, `by_geometry` from then on), and what the sketch tied to its old
entities goes with them where that is unambiguous:

- the old outline is laid over the new one (its bounds moved and scaled
  onto the new outline's), so that an outline that moved or was resized
  covers itself;

- an old curve goes to the new curve of its kind (a circle and an arc count
  as one kind) that covers the most of it: the new curves nearest to more
  than half of 17 points along it, new curves on one line or one circle
  counted together (an arc split in two goes to its larger piece); a curve
  no new one covers so goes nowhere;

- a point of such a curve goes to the new curve's point in the same role (a
  line's end, either way round; an arc's centre and ends), another point to
  the new point nearest to where it lies; each only within a tenth of the
  new outline's size, and the nearest only when no other new point is
  within twice its distance;

- a constraint or dimension on them moves with them when every one of its
  entities of the projection moves (one that needs an arc's ends or length,
  as Arc Length or Midpoint, stays off an arc that became a circle), and so
  do the ends of the user's curves on its points and an offset whose curves
  all go one to one to curves of their kind; constraints that then say
  nothing (two arcs Equal that became one circle) go;

- a new entity that takes the place of old ones takes the lowest of their
  ids, so that the regions keep their names where their outline is the
  same; a region whose name changes and that a later feature uses is a
  warning;

- the old entities go; one that something still needs (a constraint or a
  dimension that did not move, a pattern, an offset or a text, a curve of
  the user's ending on a point that did not move) stays outside the
  projection, a curve as a construction reference, listed in `kept` with
  what holds it, so that nothing is dropped silently; points the
  projection shares with another projection stay as they are;

- the whole is one undo step; the sketch must solve after it, or it is
  refused.

### Projections > Project Sketch Again

| Command | Fields | Result |
|---|---|---|
| `sketch.project_sketch_again` | `sketch` (the sketch with the projection); `source` (the projected sketch); `replacement` (optional: another earlier sketch of the same component as `source`, followed in its place); `occurrence` (optional: the occurrence path the source is projected through, `""` for the sketch's own component) | the editing commands' fields and `sketch_again`: `source` (the sketch followed now), `added` (`{source, entities}` by the source's curve), `updated` and `missing` (`{source, carried, kept, left}` as `sketch.project_again` lists them), `unchanged` and `unsure` (curve ids); `notes` and `warnings` (below); one undo step (`Project Sketch Again in Sketch3`) |

- Without `replacement`, each curve of `source` (as evaluated, before the
  sketch: the only place a source can be) is compared with the
  projections: one with a projection that follows it is `unchanged`; one
  whose projection does not follow it is projected anew (`updated`, as
  `sketch.project_again` does: ids, constraints and dimensions kept where
  they map); one without a projection is projected, linked (`added`,
  construction geometry when all the projected curves are); a projection
  whose curve is gone is taken out (`missing`): its entities go, and those
  a constraint, a dimension, a pattern, an offset, a text or a curve of the
  user's still uses stay as construction references.

### Sketch commands > A source edge merged or split

With none, or with several that leave its used points no one place, it
keeps its last geometry and warns that it is `lost`, and the sketch query
lists the edges that could have taken its place (`candidates`).
`sketch.project_again` with one of them as `successor` makes that edge the
projection's source and projects it again from it, as Project Again
projects one; without it Project Again refuses such a projection and asks
for one. The sketch query describes each candidate for a list a person
reads (`candidate_curves`, one per name in `candidates`): `{"type",
"length", "radius"}`, its curve of the projection's kind as projected onto
the sketch's plane (`line`, `arc` or `circle`; `radius` for an arc or a
circle; lengths in mm). The application's Project Again offers them so
([app/COMMANDS.md](../../../../app/COMMANDS.md)): a row per candidate that
says in words which edge it is, the edge painted while the pointer is over
its row, the chosen one the `successor`.
