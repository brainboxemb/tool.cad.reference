{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "restore_mass_properties",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/restore_mass_properties.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/restore_mass_properties.json)

Mass property overrides

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/restore_mass_properties.json)

## Native command JSON Schema

Takes the mass override of a body, a component's definition or an occurrence away (Restore Automatic): the calculated values from the current geometry and materials, or an override above it, count again; the material assignments are untouched. One undo step, none when it had none. Result: target (with name), changed. Its reference: model\_reference \{"command": "restore\_mass\_properties"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "restore_mass_properties" ` | Yes |  |  |
| ` body ` | ` string ` | No | A body (F2.b0): its override counts wherever it is placed, or only at \`occurrence\` when that is given | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` component ` | ` string ` | No | A placed component by uid (C2) or name: its definition's override, for every occurrence of it with all it holds |  |
| ` occurrence ` | ` string ` | No | An occurrence path by uids (O1/O4) or names (Arm:1): that occurrence's own override, or with \`body\` the body's at that placement |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "restore_mass_properties",
    "component": "Battery"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Takes the mass override of a body, a component's definition or an occurrence away (Restore Automatic): the calculated values from the current geometry and materials, or an override above it, count again; the material assignments are untouched. One undo step, none when it had none. Result: target (with name), changed. Its reference: model_reference {\"command\": \"restore_mass_properties\"}.",
  "examples": [
    {
      "cmd": "restore_mass_properties",
      "component": "Battery"
    }
  ],
  "properties": {
    "body": {
      "description": "A body (F2.b0): its override counts wherever it is placed, or only at `occurrence` when that is given",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "cmd": {
      "const": "restore_mass_properties"
    },
    "component": {
      "description": "A placed component by uid (C2) or name: its definition's override, for every occurrence of it with all it holds",
      "type": "string"
    },
    "occurrence": {
      "description": "An occurrence path by uids (O1/O4) or names (Arm:1): that occurrence's own override, or with `body` the body's at that placement",
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "restore_mass_properties",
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

Mass property overrides

| Command | Fields | Result |
|---|---|---|
| `restore_mass_properties` | the target, as above | `target`, `changed`; undo step `Restore Mass Properties of <name>`, none without an override |

## Mass property overrides

- **Linked designs.** The overrides of a linked design count here, at any
  depth (`core/model/src/document/linked_masses.rs`): its
  own and those that the designs it links give it. They stand for the
  body, component or occurrence here that the link made for theirs, and
  the linked component takes those of the one component its design
  stands for. An override of this design for the same target counts
  before them, and `restore_mass_properties` takes only that one away:
  the linked design's counts again, as it is now. They are never written
  into `mass_overrides` of this design. A design linked without its
  components (a library part, a part with options) has the override of a
  component inside it for the bodies that came in through that component:
  `target` is the linked component with these `bodies`. Given centers and
  moments lie where the linked design places them. An override of a
  component counts only where the whole component came in (`parts`), and
  one part of a library design of several parts takes only its bodies'.
  The link takes them at insert and with each changed file
  ([Materials of inserted
  components](linked-designs.md#materials-of-inserted-components)).
