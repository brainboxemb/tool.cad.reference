{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "delete_occurrence",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/delete_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/delete_occurrence.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/delete_occurrence.json)

## Native command JSON Schema

Deletes an occurrence (with its component when it was the last). Result: deleted (features); notices for the cut-scope exclusions it dropped. Its reference: model\_reference \{"command": "delete\_occurrence"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_occurrence" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_occurrence",
    "occurrence": "O2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes an occurrence (with its component when it was the last). Result: deleted (features); notices for the cut-scope exclusions it dropped. Its reference: model_reference {\"command\": \"delete_occurrence\"}.",
  "examples": [
    {
      "cmd": "delete_occurrence",
      "occurrence": "O2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_occurrence"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "delete_occurrence",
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

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `delete_occurrence` | `occurrence` | `deleted`: features; `notices` for the cut-scope exclusions it dropped. What a joint that goes with it placed stays where it is (mitcad#1811), a move of it on the timeline taken into account |

#### Feature definitions > extrude > Assembly scope for Extrude Cut

Exclusions are no references (mitcad#1236). An occurrence in `excluded` or a
body in `excluded_bodies` names what the cut leaves alone, so it makes the cut
a dependent of no feature that builds that occurrence's bodies or that body:
the `dependents` query does not list the cut for them, `delete_feature`
deletes them without refusing, `delete_feature` with `"dependents": true`
does not take the cut along, and they may be suppressed or moved after the
cut. An exclusion of an occurrence that is not placed yet at the cut, or of a
body that is not there at the cut, leaves nothing alone there and does not
fail it. When a delete (`delete_feature`, `delete_occurrence`, `build_remove`) takes the
excluded occurrence or body out of the design, or the feature that made the
body, the exclusion is dropped from the scope: the cut keeps working, and the
command's result has an `info` notice about the cut (`target`: its uid) for
each exclusion dropped. Undo restores it. The real references keep their
dependencies: an explicit scope's `included` components, `participants`,
`object_links`, the profile's sketch and its projections, and planes on
another component's geometry. The cut scope is the only stored list of what
something leaves out: `combine` (its tools and `tool_links`), `split_body`
(its tools and `tool_links`), the moves (the bodies and occurrences they
move), the patterns (their objects) and Section Analysis (its plane's and
axis' occurrences) name only what they use, so what they name stays a
reference; the `interference` query's `bodies` are a query's input, not
stored in the design.

### Commands > Timeline and parameters

- `delete_feature` refuses while other features refer to the feature
  (`Extrude1 is used by Fillet1; …`); with `"dependents": true` they go
  too (the `dependents` query lists them). A cut whose `cut_scope` only
  excludes the feature's component or body does not refer to it
  (mitcad#1236): the delete goes ahead, the cut stays, and an exclusion of
  a body the feature made is dropped with an `info` notice.
  A joint that goes as a dependent (one on a face, an edge, a frame or a
  joint origin of what goes) leaves what it placed where it is
  (mitcad#1820), as `build_remove` and `delete_occurrence` do
  (mitcad#1811): its sides keep their pose, a move of them on the
  timeline taken into account (`Document::held_placements`); only the
  joints to what goes are removed, and undo brings back the features,
  the joints and the occurrences' own placements. A free part of a
  flexible occurrence such a joint placed stays as that occurrence's own
  placement of it (mitcad#2017, [Flexible
  subassemblies](#flexible-subassemblies-mitcad1793)). A joint deleted by
  itself (its own `uid`) still lets what it placed go back where it was
  placed.

## Components and occurrences

- **Deleting.** `delete_occurrence` deletes an occurrence; the last one
  of a component deletes the component with its features, the feature
  that made it and what depends on them, and the components only it
  contained (a component made from bodies gives them back to its parent).
  A cut that excludes the occurrence stays: its exclusion is dropped, with
  an `info` notice in the result (mitcad#1236,
  [Assembly scope for Extrude Cut](#assembly-scope-for-extrude-cut)).

### Joints > Commands and queries

- `delete_occurrence` deletes the joints, as-built joints and rigid groups
  that name an occurrence that is gone, with what depends on them; they
  are in its `deleted`. Copies of components (`paste_new`, an inserted
  copy) take their joints along, naming the copies' occurrences.

### Joints > Flexible subassemblies

- **Free parts** (mitcad#2016). In a flexible occurrence, an occurrence
  placed in its component that the component's joints, rigid groups and
  grounding do not place is free in the parent: a unit of its own there
  too (with what a rigid group of the component ties to it), which the
  parent's joints place alone. So a Gantry with a Carriage and two
  joiners and no joints of its own, made flexible, takes one rigid joint
  of the parent from each joiner to a rail carriage: each joiner moves
  onto its rail carriage, the Carriage stays where the Gantry places it,
  and a rigid group of the Carriage and a joiner moves the two together.
  With no joint of the parent on it, a free part stays where the
  component places it (or where a drag left it). Through the model API
  (`drag_occurrence`, `joint_drag`) such a part drags freely, for the
  flexible occurrence alone, as an occurrence with no joints in its parent
  component does (mitcad#2017); the application refuses both drags with a
  status message, as components move only through joints there
  (mitcad#150). The
  parent's `dof` lists the free parts (`names`, `under`, six motions each
  while nothing holds them), so loose parts show and can be tied by a
  rigid group or joints. A joint of the parent that works against an
  inner rigid group fails naming the group among the joints (`… and
  RigidGroup1 work against each other and cannot all hold`), the group's
  parts its places; one against an inner joint names both joints.
  The design file keeps it as the occurrence's `flexible` `free_parts`
  (true). A flexible occurrence saved before (0.63.0 and earlier) has
  none: a joint of the parent on a part its component's joints do not
  place moves the whole occurrence there, as it did, so such designs open
  with the same positions; made rigid and flexible again it has free
  parts. A drag (`drag_occurrence`) keeps where it leaves a free part as
  the flexible occurrence's own `placements` (`path` of uids from it
  through nested flexible occurrences to the part, and its `transform` in
  the component it is placed in, `linear` rows and `translation`), from which the
  joints solve as from an occurrence's own placement; the component's
  design and its other occurrences do not change. They follow the parts
  by uid (a part added, a component renamed, a linked design read again);
  one whose part is gone is left out without an error, and the design file
  no longer has it. A `move_occurrence` of the component that moves a free
  part moves it from there too, for the flexible occurrence as for the
  component's own placement of it (mitcad#2025): a kept placement is where
  the part is before those Moves, so the part follows a Move as it is
  edited and goes back to its kept placement when the Move is suppressed
  or deleted. When the joints of the parent that place a free part
  go with what they are joined to (`delete_occurrence`, `delete_feature`
  with `dependents`, `build_remove`), the part stays where they left it,
  kept the same way (mitcad#2017, `Document::held_free_parts`), as an
  occurrence of the parent keeps its pose then (mitcad#1811, mitcad#1820);
  undo brings the joints back and drops it. A joint deleted by itself lets
  the part go back, as it does for an occurrence of the parent: where a
  drag left it, else where its component places it.

## Assembly constraints

- Like joints, sets are never written to the result store, are deleted
  with an occurrence they name (`delete_occurrence`), follow copies of
  components and are saved as features.

### An assembly's datums and patterns of components > Release a copy from its pattern

The released occurrence is moved, jointed, made unique, reparented and
deleted like any other; `delete_occurrence` keeps refusing a copy the
pattern still owns. **Joints on a copy the pattern still owns** are
allowed and win: a joint comes after the pattern in the timeline, so it
moves that copy for as long as it holds, and the pattern places it again
when the joint goes. Release a copy to give it a life of its own: to
delete it, to make it unique or reparent it, or to keep it where a joint
put it when the pattern changes.

### BUILD: profile assemblies > Joint conditions

How profiles along sketch lines meet (mitcad#2200; code
`core/model-build/src/conditions.rs`), kept with each joint and changed
afterwards in one undo step for both members:

- **A member removed** (`build_remove`, mitcad#2234): the ends of the
  members left whose joints met its line, where no member is left along
  that line, become square (their joint and their cut go: as drawn), in
  the removal's undo step, with one information each in `notices`
  (`<name>'s end B is left square: <removed>, which it met, is removed.`).
  A joint that cannot be left square is said as a warning and kept; the
  member goes all the same. Following an ordinary deletion
  (`delete_feature`, `delete_occurrence`), the stored joint still puts its
  end at the line. `build_end_meets` reports the joint as stale in `why`
  when no member remains on that line. Undo restores the member and the
  joint's regular report (mitcad#2259).
