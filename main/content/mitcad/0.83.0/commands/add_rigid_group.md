{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "add_rigid_group",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/add_rigid_group.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/add_rigid_group.json)

Joints \> Commands and queries

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/add_rigid_group.json)

## Native command JSON Schema

Adds a rigid group: occurrences that move as one. Result: uid, name. Its reference: model\_reference \{"command": "add\_rigid\_group"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_rigid_group" ` | Yes |  |  |
| ` occurrences ` | ` array ` of (` string `) | Yes | The occurrences (uids or names), placed in the group's component |  |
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
      "description": "The occurrences (uids or names), placed in the group's component",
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
| `add_rigid_group` | `occurrences` (two or more, placed in the component), `name`, `component`; the members' placements at the marker are recorded (`relative`, mitcad#2946) | `uid`, `name` |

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
