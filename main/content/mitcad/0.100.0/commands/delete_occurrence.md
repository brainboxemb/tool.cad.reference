{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_occurrence",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_occurrence.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_occurrence.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `delete_occurrence` | `occurrence` | `deleted`: features; `notices` for the cut-scope exclusions it dropped. What a joint that goes with it placed stays where it is, with what is joined to it, a move of it on the timeline taken into account ([What stays when a joint goes](#occurrences-and-placements-in-commands)) |

### Commands > Timeline and parameters

- `delete_feature` refuses while other features refer to the feature
  (`Extrude1 is used by Fillet1; …`); with `"dependents": true` they go
  too (the `dependents` query lists them). A cut whose `cut_scope` only
  excludes the feature's component or body does not refer to it:
  the delete goes ahead, the cut stays, and an exclusion of
  a body the feature made is dropped with an `info` notice.
  A joint that goes as a dependent (one on a face, an edge, a frame or a
  joint origin of what goes) leaves what it placed where it is,
  as `build_remove` and `delete_occurrence` do:
  its sides keep their pose, a move of them on the
  timeline taken into account (`Document::held_placements`), and so does
  every component that other joints, rigid groups, constraints and motion
  links join to them ([What stays when a joint
  goes](assemblies.md#occurrences-and-placements-in-commands)); only the
  joints to what goes are removed, and undo brings back the features,
  the joints and the occurrences' own placements. A free part of a
  flexible occurrence such a joint placed stays as that occurrence's own
  placement of it ([Flexible
  subassemblies](assemblies.md#flexible-subassemblies)). A joint deleted by
  itself (its own `uid`) lets what it placed go back where it was
  placed.
  The parameters the deleted features owned go with them, also when they
  use each other's in expressions, whichever way; one that something left
  uses (a feature, another parameter's expression) becomes a user
  parameter with its expression and value. The same holds for features
  that `delete_occurrence`, `build_remove` or several commands joined by
  `merge_undo` delete ([Merging steps](documents.md#undo-revisions-and-the-saved-state)).
  Tests: `core/model-tests/assembly/src/deleted_together_params_6722_tests.rs`.

### Feature definitions > Assembly scope for Extrude Cut

**Exclusions are no references.** An occurrence in `excluded` or a body in
`excluded_bodies` names what the cut leaves alone, so it makes the cut a
dependent of no feature that builds that occurrence's bodies or that body:
the `dependents` query does not list the cut for them, `delete_feature`
deletes them without refusing, `delete_feature` with `"dependents": true`
does not take the cut along, and they may be suppressed or moved after the
cut. An exclusion of an occurrence that is not placed yet at the cut or
is not in the design (designs saved from Edit in Place by earlier versions
may name the assembly that was around them), or of a body that is not there at the cut, leaves nothing alone there and
does not fail it. When a delete (`delete_feature`, `delete_occurrence`,
`build_remove`) takes the excluded occurrence or body out of the design,
or the feature that made the body, the exclusion is dropped from the
scope: the cut keeps working, and the command's result has an `info`
notice about the cut (`target`: its uid) for each exclusion dropped. Undo
restores it. The real references keep their dependencies: an explicit
scope's `included` components, `participants`, `object_links`, the
profile's sketch and its projections, and planes on another component's
geometry. The cut scope is the only stored list of what something leaves
out: `combine` (its tools and `tool_links`), `split_body` (its tools and
`tool_links`), the moves (the bodies and occurrences they move), the
patterns (their objects) and Section Analysis (its plane's and axis'
occurrences) name only what they use, so what they name stays a
reference; the `interference` query's `bodies` are a query's input, not
stored in the design.

### Splits > Mirrored asymmetric components

A mirrored component deleted by hand stays deleted: `delete_occurrence`
of the copy (Delete on `Bracket Mirrored:1` in the browser) deletes the
component, the components only it holds, their features and what depends
on them, in one undo step `Delete Bracket Mirrored:1`; so does any other
edit that leaves it out of the design while the mirror still mirrors its
source (a released copy deleted). The entry stays with `deleted: true`
(and no `inner`), the copy is the same occurrence, of the source again
(joints on it keep it), numbered on from the source's occurrences and
turned as a mirror without `mirror_images` turns it, and the mirror makes
no new mirrored component for that source, after a recompute, an edit of
the mirror or save and reopen. The mirror's `infos` say it: `Bracket is
symmetric about none of its own planes and its mirrored component was
deleted, so its copy is turned, not mirrored`. Undo of the deletion brings
the component back; an edit that takes the source out of the mirror drops
the entry, so that adding the source again makes a new one.

## Components and occurrences

- **Deleting.** `delete_occurrence` deletes an occurrence; the last one
  of a component deletes the component with its features, the feature
  that made it and what depends on them, and the components only it
  contained (a component made from bodies gives them back to its parent).
  [`remove_component`](#remove-component-remove_component) only ends a
  placement from the timeline marker on and keeps all of that.
  A cut that excludes the occurrence stays: its exclusion is dropped, with
  an `info` notice in the result ([Assembly scope for Extrude
  Cut](solid-features.md#assembly-scope-for-extrude-cut)).

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- **Deleting.** `delete_occurrence` refuses a copy a Pattern at Points
  made (`edit or delete the Pattern at Points feature to remove its
  copies`) and an occurrence inside a linked component.

- **What stays when a joint goes.** A joint, a rigid group or a constraint
  set that goes with something else places nothing any more: with a component
  it is on (`delete_occurrence`, `build_remove`), with a feature its geometry
  is of (`delete_feature` with `dependents`), with either in `delete_set`,
  with a mount (`build_mount_remove`), or with a member that an edit of a
  spacing set or a timber frame takes away (`build_edit`). What it placed
  stays where it is; the members that such an edit keeps go where it lays
  them out.

### Assembly datums and patterns > Release a copy from its pattern

The released occurrence is moved, jointed, made unique, reparented and
deleted like any other; `delete_occurrence` refuses a copy the pattern
owns, except a Mirror of components' copy that is an occurrence of its
mirrored component: that deletes the mirrored component for good and
keeps the copy, an occurrence of the source again ([Mirrored asymmetric
components](solid-features.md#mirrored-asymmetric-components)).
**Joints on a copy the pattern owns** are allowed and win: a joint
comes after the pattern in the timeline, so it moves that copy for as
long as it holds, and the pattern places it again when the joint goes.
Release a copy to give it a life of its own: to delete it, to make it
unique or reparent it, or to keep it where a joint put it when the
pattern changes.

### Joints > Joint commands and queries

- **Deleted and copied.** `delete_occurrence` deletes the joints,
  as-built joints and rigid groups that name an occurrence that is gone,
  with what depends on them; they are in its `deleted`. Copies of
  components (`paste_new`, an inserted copy) take their joints along,
  naming the copies' occurrences.

### Assembly constraints > How constraint sets recompute

- **Like joints**, sets are never written to the result store, are
  deleted with an occurrence they name (`delete_occurrence`), follow
  copies of components and are saved as features.

### Rigid groups > How rigid groups hold

- **Deleted.** `delete_occurrence` deletes the rigid groups that name an
  occurrence that is gone, with what depends on them; they are in its
  `deleted`.

### Flexible subassemblies > Free parts of a flexible occurrence

- **When the parent's joints go.** When the joints of the parent that
  place a free part go with what they are joined to (`delete_occurrence`,
  `delete_feature` with `dependents`, `build_remove`), the part stays
  where they left it, kept the same way (`Document::held_free_parts`), as
  an occurrence of the parent keeps its pose then; undo brings the joints
  back and drops it. A joint deleted by itself lets the part go back, as
  it does for an occurrence of the parent: where a drag left it, else
  where its component places it.

## Remove Component: remove_component

`remove_component` ends one placement of a component at the timeline
marker, with everything placed below it. Nothing is deleted: the component,
its features, its other placements and the occurrence itself stay, so what
was made from it before goes on recomputing. A component whose bodies a
[body transfer](#body-transfers-body_transfer) moved out leaves the design so
without taking the bodies along; `delete_occurrence` of its last occurrence
deletes its features and what depends on them.

### BUILD: profile assemblies > Joint conditions

How profiles along sketch lines meet (code
`core/model-build/src/conditions.rs`), kept with each joint and changed
afterwards in one undo step for both members:

- **A member removed** (`build_remove`): the ends of the
  members left whose joints met its line, where no member is left along
  that line, become square (their joint and their cut go: as drawn), in
  the removal's undo step, with one information each in `notices`
  (`<name>'s End B is left square: <removed>, which it met, is removed.`).
  A joint that cannot be left square is said as a warning and kept; the
  member goes all the same. Following an ordinary deletion
  (`delete_feature`, `delete_occurrence`), the stored joint still puts its
  end at the line. `build_end_meets` reports the joint as stale in `why`
  when no member remains on that line. Undo restores the member and the
  joint's regular report.

## Deleting Build operations

- `components`: occurrences. One goes as `delete_occurrence` takes it, a
  Build part as `build_remove` takes it, a mounted component with its mount,
  the own component of a frame along sketch lines with the frame. One inside
  another of them is left to it.
