{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_rigid_group",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_rigid_group.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_rigid_group.json)

Rigid groups \> Rigid group command

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_rigid_group.json)

## Native command JSON Schema

Adds a rigid group: occurrences that move as one. Result: uid, name. Its reference: model\_reference \{"command": "add\_rigid\_group"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_rigid_group" ` | Yes |  |  |
| ` occurrences ` | ` array ` of (` string `) | Yes | Two or more occurrences (uids or names, or paths from the group's component), each listed once: those placed in it, parts of its Flexible placements (a path through them), or both: members at different levels make a group across levels, joined per level and the levels held to each other |  |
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
      "description": "Two or more occurrences (uids or names, or paths from the group's component), each listed once: those placed in it, parts of its Flexible placements (a path through them), or both: members at different levels make a group across levels, joined per level and the levels held to each other",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Rigid groups > Rigid group command

| Command | Fields | Result |
|---|---|---|
| `add_rigid_group` | `occurrences` (two or more, by uids, names or paths from the component: each pick goes down through the Flexible placements it lies in and keeps its own path; members at different levels make a group across levels), `name`, `component` (the active one when left out) | `uid`, `name`; the members' placements at the marker are recorded as `relative` |

### Rigid groups > Rigid group command

```json
{"cmd": "add_rigid_group", "occurrences": ["O1/O3", "O1/O4/O6"], "component": "C0"}
{"cmd": "add_rigid_group", "occurrences": ["O1/O3", "O7"], "component": "C0"}
```

The first gives the group of `O1/O3` and `O1/O4` (O1 Flexible, O4 rigid
in O1's component); the second holds Base:1 inside the Flexible Switch:1
(O1) to Bracket:1 (O7) of the root.

- **Members from picks** (`joints::rigid_group_members`, used by
  `add_rigid_group`; the application's Rigid Group command does the same
  with the `components` query's `flexible`): each pick goes down through
  the Flexible placements it lies in, and its member is the occurrence it
  reaches in the component the last of them places. Picks on Base and on
  Top inside Cap, both in the Flexible Switch:1, give `Switch:1/Base:1`
  and `Switch:1/Cap:1` (Cap is rigid in Switch: Top moves with it). Picks
  that lie apart each keep their own path: picks on Base inside the
  Flexible Switch:1 and on a bracket of the root give `Switch:1/Base:1`
  and the bracket, not Switch:1 whole.

- **Recorded.** `add_rigid_group`, `add_feature`, `add_feature_at`,
  `edit_feature`, `edit_features` and their previews give a
  `rigid_group` without `relative` its members' placements at the marker.
  An edit that keeps the same members in the same order keeps the record
  the group has; a definition that gives `relative` keeps it (one per
  member after the first, rigid, or the feature fails). Imported groups
  are added the same way.
