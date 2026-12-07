{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "set_policy",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/set_policy.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/set_policy.json)

Design policy

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/set_policy.json)

## Native command JSON Schema

Sets a component's design policy: a preset first, then settings changed (the others stay). Result: component, policy. Its reference: model\_reference \{"command": "set\_policy"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_policy" ` | Yes |  |  |
| ` component ` | ` string ` | No | The component: its uid (C2; C0 the root) or name |  |
| ` policy ` | ` object ` | No | Settings to change, each true or false: sketches, features, components, attach\_to\_others, attachments\_from\_others, first\_sketch\_attaches, first\_sketch\_attachments\_from\_others, reference\_others, references\_from\_others |  |
| ` preset ` | ` string ` | No | A preset applied first (defaults is hybrid) | enum: ` ["hybrid", "defaults", "part", "assembly"] ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_policy",
    "preset": "part"
  },
  {
    "cmd": "set_policy",
    "component": "C0",
    "policy": {
      "components": true,
      "reference_others": false
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a component's design policy: a preset first, then settings changed (the others stay). Result: component, policy. Its reference: model_reference {\"command\": \"set_policy\"}.",
  "examples": [
    {
      "cmd": "set_policy",
      "preset": "part"
    },
    {
      "cmd": "set_policy",
      "component": "C0",
      "policy": {
        "components": true,
        "reference_others": false
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_policy"
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    },
    "policy": {
      "additionalProperties": {
        "type": "boolean"
      },
      "description": "Settings to change, each true or false: sketches, features, components, attach_to_others, attachments_from_others, first_sketch_attaches, first_sketch_attachments_from_others, reference_others, references_from_others",
      "type": "object"
    },
    "preset": {
      "description": "A preset applied first (defaults is hybrid)",
      "enum": [
        "hybrid",
        "defaults",
        "part",
        "assembly"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_policy",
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

Design policy

| Command | Fields | Result |
|---|---|---|
| `set_policy` | `component` (uid or name; the active one when left out), `preset` (optional, applied first), `policy` (optional: settings to change, the others stay) | `component`, `policy` |

## Design presets of new and closed designs

**Changing a preset where it fits.** The `policy` query's `presets` give,
for each preset, the blocked settings the owner's present objects would
break under it (`conflicts`, each `setting` and `count`). An empty list
means the preset fits as it is: a Hybrid root with geometry of its own and
no occurrence placed in it can take Component, one undo step with
`set_policy` that changes no content, undone in one step. A root with
components placed in it lists `components` for Component; one with
sketches or features of its own lists them for Assembly. The application
offers only the presets that fit from the Browser Root's icon and says
why the others do not ([app/COMMANDS.md](../../../app/COMMANDS.md),
"Design presets' question and icons"); the policy commands themselves keep
their rules (a policy governs new work only).

## Design policy

`set_policy` is one undo step named `Policy of <name>` that recomputes
nothing.

Violations list each object once per setting: for containment the
objects directly in the owner (not the whole subtree), for attachments and
references the consumer sketch or feature (not each projected edge), with
the owners on the other side. The `components` query includes each
component's `policy`, and the design file stores `root_policy` and a
component's `policy` when they are not the general defaults (missing
settings are their general default, true; a stored policy has every
setting except, when stored before mitcad#293, the two first-sketch
settings, which then read as on). The application leaves denied geometry
out of sketch-plane picking and its hover highlight
([app/COMMANDS.md](../../../app/COMMANDS.md), "Design policy").
`set_policy` is an MCP model command and the three queries are MCP
read-only queries. Tests: `core/model-tests/assembly/src/policy_tests.rs`.
