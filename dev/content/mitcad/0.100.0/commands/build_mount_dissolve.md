{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_mount_dissolve",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_mount_dissolve.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_mount_dissolve.json)

Mount Component

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_mount_dissolve.json)

## Native command JSON Schema

Dissolves a mount: the mounted component's Build record is dropped and everything the mount made is kept as it is (the component's joint, the linked points, the holes, the screws, washers and nuts as fasteners of their own), so that each can be edited on its own; Mount Component no longer edits them and build\_mount\_edit refuses the component. With set false it alone, the others of its set staying joined; with set true every mount of its operation; left out: it and the mounts of its repeated or patterned set. One undo step. Result: component, dissolved (the components), features (those kept), hardware. Refused in words for a component that is not mounted. model\_reference \{"section": "Mount Component"\}. Its reference: model\_reference \{"command": "build\_mount\_dissolve"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_mount_dissolve" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The mounted component (uid or name) |  |
| ` set ` | ` boolean ` | No | true: every mount of its operation (build\_mounts' operation); false: this mount alone; left out: this mount with those of its repeated or patterned set, one of a series alone |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_mount_dissolve",
    "component": "Bracket"
  },
  {
    "cmd": "build_mount_dissolve",
    "component": "Bracket",
    "set": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Dissolves a mount: the mounted component's Build record is dropped and everything the mount made is kept as it is (the component's joint, the linked points, the holes, the screws, washers and nuts as fasteners of their own), so that each can be edited on its own; Mount Component no longer edits them and build_mount_edit refuses the component. With set false it alone, the others of its set staying joined; with set true every mount of its operation; left out: it and the mounts of its repeated or patterned set. One undo step. Result: component, dissolved (the components), features (those kept), hardware. Refused in words for a component that is not mounted. model_reference {\"section\": \"Mount Component\"}. Its reference: model_reference {\"command\": \"build_mount_dissolve\"}.",
  "examples": [
    {
      "cmd": "build_mount_dissolve",
      "component": "Bracket"
    },
    {
      "cmd": "build_mount_dissolve",
      "component": "Bracket",
      "set": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "build_mount_dissolve"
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
  "title": "build_mount_dissolve",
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
| `build_mount_dissolve` | `component` (uid or name), `set` ([which mounts](#a-mount-dissolved-or-removed)) | `component`, `dissolved` (the components whose mounts were dissolved), `features` (the features the mounts made, kept: joints, points, holes, the hardware's derived parts and joints), `hardware`; one undo step `Dissolve the mount of <name>` ([A mount dissolved or removed](#a-mount-dissolved-or-removed)) |

### Mount Component > A mount dissolved or removed

- **`build_mount_dissolve`** `{"component": "Bracket"}`: the mounted
  component's Build record (role `mounted`, its `adds` and `mount`) is
  dropped and everything the mount made is kept as it is: the component's
  occurrence and its joint, the linked points, the holes, and the screws,
  washers and nuts, each still a Build fastener of its own but not added
  by the mount (`added_by` cleared). Nothing in the timeline changes. One
  undo step, `Dissolve the mount of Bracket`. Refused in words for a
  component that is not mounted (`Bracket is not mounted by Mount
  Component: there is no mount to dissolve`). Afterwards
  `build_mounts` does not list it and `build_mount_edit` refuses it
  (`Bracket is no mounted component`).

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
