{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "add_rigid_group",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/add_rigid_group.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/add_rigid_group.json)

Joints \> Commands and queries

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/add_rigid_group.json)

## Native command JSON Schema

Adds a rigid group: occurrences that move as one. Result: uid, name. Its reference: model\_reference \{"command": "add\_rigid\_group"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_rigid_group" ` | Yes |  |  |
| ` occurrences ` | ` array ` of (` string `) | Yes | The occurrences (uids or names, or paths from the group's component): those placed in it, or parts of one Flexible placement in it |  |
| ` component ` | ` string ` | No | The component (uid or name) it goes into; the active component when left out |  |
| ` name ` | ` string ` | No | Its name |  |


### Structure: ` occurrences `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_rigid_group",
    "name": "Fastener",
    "occurrences": [
      "Bolt:1",
      "Nut:1"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a rigid group: occurrences that move as one. Result: uid, name. Its reference: model_reference {\"command\": \"add_rigid_group\"}.",
  "examples": [
    {
      "cmd": "add_rigid_group",
      "name": "Fastener",
      "occurrences": [
        "Bolt:1",
        "Nut:1"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_rigid_group"
    },
    "component": {
      "description": "The component (uid or name) it goes into; the active component when left out",
      "type": "string"
    },
    "name": {
      "description": "Its name",
      "type": "string"
    },
    "occurrences": {
      "description": "The occurrences (uids or names, or paths from the group's component): those placed in it, or parts of one Flexible placement in it",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "occurrences"
  ],
  "title": "add_rigid_group",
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

Joints > Commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_rigid_group` | `occurrences` (two or more, by uids, names or paths from the component: each down through the Flexible placements it lies in, mitcad#4009, keeping its own path: members at different levels make a group across levels, mitcad#4012), `name`, `component`; the members' placements at the marker are recorded (`relative`, mitcad#2946) | `uid`, `name` |

## Rigid Groups hold where they were made

A rigid group joins its members into one unit for the joints after it
(see [What recompute does](#what-recompute-does)). Made after the joints
that place its members, as a group made in a grown assembly usually is
(GitHub mitcad/Mitcad#929), it held nothing: a drive, a drag or an
animation of such a joint re-solved it at its own point of the timeline,
where the group was not yet in effect, so the joint moved its member and
left the others behind. Now the group records where its members are and
holds them there wherever it is in the timeline:

- **Recorded.** `add_rigid_group`, `add_feature`, `add_feature_at`,
  `edit_feature`, `edit_features` and their previews give a
  `rigid_group` without `relative` its members' placements at the
  marker: each member after the first in the first member's coordinates
  (`relative`, rows as an occurrence's transform). An edit that keeps
  the same members in the same order keeps the record the group has; a
  definition that gives `relative` keeps it (one per member after the
  first, rigid, or the feature fails). Imported groups are added the same
  way. A group saved without the record (by earlier versions) joins its
  members as before.

## Rigid groups on the parts of Flexible placements

**Members from picks** (`joints::rigid_group_members`, used by
`add_rigid_group`; the app's Rigid Group does the same with the
components query's `flexible`): each pick goes down through the Flexible
placements it lies in, and its member is the occurrence it reaches in
the component the last of them places. Picks on Base and on Top inside
Cap, both in the Flexible Switch:1, give `Switch:1/Base:1` and
`Switch:1/Cap:1` (Cap is rigid in Switch: Top moves with it). Picks that
lie apart (one inside Switch:1, one on a component of the root) each keep
their own path since mitcad#4012 (before it they gave the occurrences
placed in the root).

```json
{"cmd": "add_rigid_group", "occurrences": ["O1/O3", "O1/O4/O6"], "component": "C0"}
→ the group of O1/O3 and O1/O4 (O1 Flexible, O4 rigid in O1's component)
```

Model tests: `rigid_group_flexible_parts_4009_tests.rs`
(`mitcad-model-tests-joints`): a group of the root on Base and Cap of a
Flexible linked placement holds them together while a rigid joint of the
root moves Base, Cap's components with it, and a second Flexible
placement of the design and the linked file stay; DOF lists one unit and
a drag of Cap takes Base along; the members from picks, files as before (picks in two places keep
their own paths since mitcad#4012); Flexible taken off warns. App:
`joint_holder_rigid_group_4009.cpp` (app.unit), the UI test
`ui-joint-holder-rigid-group` (`tools/ui-joint-holder-rigid-group-test.sh`).

## Rigid groups across levels

**Members from picks** (`joints::rigid_group_members`, `add_rigid_group`,
the app's Rigid Group): each pick keeps its own path down through the
Flexible placements it lies in; picks on Base inside the Flexible
Switch:1 and on the bracket give `Switch:1/Base:1` and the bracket, no
longer Switch:1 whole. The holder question stays as for Joint.

```json
{"cmd": "add_rigid_group", "occurrences": ["O1/O3", "O7"], "component": "C0"}
→ Base:1 inside the Flexible Switch:1 (O1) held to Bracket:1 (O7) of the root
```

Model tests: `rigid_group_across_levels_4012_tests.rs`
(`mitcad-model-tests-joints`): a group of the root between Base, a free
part of a Flexible linked placement, and a bracket of the root holds them
together while a rigid joint of the root moves the bracket onto a
grounded post, and while one moves Base there instead; the placement's
other parts, a second Flexible placement of the design, the design's own
placements and the linked file do not change; DOF lists the group on both
units, a drag of the bracket takes Base along, Move to Component offers
the placement; picks in two Flexible placements give a member in each,
and that group holds them together; with the placement rigid the group
joins nothing and says why.
