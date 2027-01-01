{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_component",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_component.json)

Remove Component: remove\_component

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_component.json)

## Native command JSON Schema

Ends one placement of a component (with all placed below it) at the timeline marker, by a remove\_component feature in the root: from there on it is in no tree, view, count or pick, while the component, its features and its other placements stay, so what was made from it before (a body transfer, a joint) still recomputes. delete\_occurrence deletes instead. Result: uid and name (the feature's), occurrence (its path). Its reference: model\_reference \{"command": "remove\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_component" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The placement: occurrence ids from the root, "O1/O4"; "" the root itself |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_component",
    "occurrence": "O1"
  },
  {
    "cmd": "remove_component",
    "occurrence": "O1/O4"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Ends one placement of a component (with all placed below it) at the timeline marker, by a remove_component feature in the root: from there on it is in no tree, view, count or pick, while the component, its features and its other placements stay, so what was made from it before (a body transfer, a joint) still recomputes. delete_occurrence deletes instead. Result: uid and name (the feature's), occurrence (its path). Its reference: model_reference {\"command\": \"remove_component\"}.",
  "examples": [
    {
      "cmd": "remove_component",
      "occurrence": "O1"
    },
    {
      "cmd": "remove_component",
      "occurrence": "O1/O4"
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_component"
    },
    "occurrence": {
      "description": "The placement: occurrence ids from the root, \"O1/O4\"; \"\" the root itself",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "remove_component",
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

Remove Component: remove_component

| Command | Fields | Result |
|---|---|---|
| `remove_component` | `occurrence`: the placement's path from the root by uids or names; its uid or name alone where the design places it once | `uid`, `name` (the feature's, `RemoveComponent<n>`), `occurrence` (the path) |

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

## Remove Component: remove_component

`remove_component` ends one placement of a component at the timeline
marker, with everything placed below it. Nothing is deleted: the component,
its features, its other placements and the occurrence itself stay, so what
was made from it before goes on recomputing. A component whose bodies a
[body transfer](#body-transfers-body_transfer) moved out leaves the design so
without taking the bodies along; `delete_occurrence` of its last occurrence
deletes its features and what depends on them.

```json
{"cmd": "remove_component", "occurrence": "O1"}
{"cmd": "remove_component", "occurrence": "Arm:2/Pin:1"}
{"type": "remove_component", "occurrence": "O2/O4"}
```
