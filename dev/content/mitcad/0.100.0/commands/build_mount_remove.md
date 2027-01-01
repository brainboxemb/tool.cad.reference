{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_mount_remove",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_mount_remove.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_mount_remove.json)

Mount Component

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_mount_remove.json)

## Native command JSON Schema

Removes a mount and keeps its component: everything the mount made goes (the joint that placed the component, the linked points, the holes cut into the profile, the screws, washers and nuts), with the features that depend on them; the component stays where it was, unmounted. With set false that mount alone, the others of its set staying joined; with set true every mount of its operation; left out: it and the mounts of its repeated or patterned set. One undo step. Result: component, unmounted (the components), removed \{features, components\}. Refused in words for a component that is not mounted. model\_reference \{"section": "Mount Component"\}. Its reference: model\_reference \{"command": "build\_mount\_remove"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_mount_remove" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The mounted component (uid or name) |  |
| ` set ` | ` boolean ` | No | true: every mount of its operation (build\_mounts' operation); false: this mount alone; left out: this mount with those of its repeated or patterned set, one of a series alone |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_mount_remove",
    "component": "Bracket"
  },
  {
    "cmd": "build_mount_remove",
    "component": "Bracket",
    "set": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes a mount and keeps its component: everything the mount made goes (the joint that placed the component, the linked points, the holes cut into the profile, the screws, washers and nuts), with the features that depend on them; the component stays where it was, unmounted. With set false that mount alone, the others of its set staying joined; with set true every mount of its operation; left out: it and the mounts of its repeated or patterned set. One undo step. Result: component, unmounted (the components), removed {features, components}. Refused in words for a component that is not mounted. model_reference {\"section\": \"Mount Component\"}. Its reference: model_reference {\"command\": \"build_mount_remove\"}.",
  "examples": [
    {
      "cmd": "build_mount_remove",
      "component": "Bracket"
    },
    {
      "cmd": "build_mount_remove",
      "component": "Bracket",
      "set": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "build_mount_remove"
    },
    "component": {
      "description": "The mounted component (uid or name)",
      "type": "string"
    },
    "set": {
      "description": "true: every mount of its operation (build_mounts' operation); false: this mount alone; left out: this mount with those of its repeated or patterned set, one of a series alone",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "component"
  ],
  "title": "build_mount_remove",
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

Mount Component

| Command | Fields | Result |
|---|---|---|
| `build_mount_remove` | `component` (uid or name), `set` | `component`, `unmounted` (the components), `removed`: `features`, `components` (the hardware); one undo step `Remove the mount of <name>` |

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- **What stays when a joint goes.** A joint, a rigid group or a constraint
  set that goes with something else places nothing any more: with a component
  it is on (`delete_occurrence`, `build_remove`), with a feature its geometry
  is of (`delete_feature` with `dependents`), with either in `delete_set`,
  with a mount (`build_mount_remove`), or with a member that an edit of a
  spacing set or a timber frame takes away (`build_edit`). What it placed
  stays where it is; the members that such an edit keeps go where it lays
  them out.

### Mount Component > A mount dissolved or removed

- **`build_mount_remove`** `{"component": "Bracket"}`, the timeline cell's
  Delete: the mount goes and its component stays. Its joint, its linked
  points, the holes it cut into the profile and its screws, washers and
  nuts (as `build_remove` takes a part: its derived part and joint) go,
  with the features that depend on them; the component stays where the
  mount put it (its occurrence held there), with what is joined to it,
  without a Build record. One
  undo step, `Remove the mount of Bracket`, which brings everything back.
  Refused in words for a component that is not mounted (`Bracket is not
  mounted by Mount Component: there is no mount to remove`).

## Mount Component: a shaft into a hole

The record: the component's Build record (role `mounted`) keeps the joint
and no `adds`, its `mount` the fields with `kind` `shaft`
(`build_mounts`' `mount.kind`). `build_mounts` lists it, the timeline's
mount cell holds its joint, `build_mount_dissolve` and `build_mount_remove`
take it as any mount, also in an operation of several, where a shaft
mounted again stays. `build_mount_edit` (and Build's edit of a mounted
component) mounts it again with the fields given over its record's
(`hole`, `flip`; a profile mount's field is refused in words: `a shaft
mount is changed by its shaft, hole, depth, joint, angle, flip and
clearance`). A repeat or a pattern of a shaft mount is refused in words.
Replace Component of a shaft-mounted component needs no mount setup
([Replacing Build and mounted
parts](#replacing-build-and-mounted-parts)).
`build_mount_setup` refuses a round face, pointing here ([Mount
setup](#mount-setup)).

## The mounts of one operation

Refused in words for a component that is not mounted (`Plate is not mounted
by Mount Component: there is no mount to take out`) and for a mount alone
(`Bracket is mounted on its own: there is no set to take it out of`).
`build_mount_dissolve` and `build_mount_remove` with `"set": false`, and
Replace Component, leave the others joined by the same rules.
