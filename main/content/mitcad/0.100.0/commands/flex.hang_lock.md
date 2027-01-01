{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex.hang_lock",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/flex.hang_lock.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/flex.hang_lock.json)

Hanging cables \> Hanging cable commands and query

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/flex.hang_lock.json)

## Native command JSON Schema

Locks the hanging item where it rests: an ordinary Flex item again, one undo step. Result: flex, nodes, length, warnings and deviation (mm, the farthest the chain is from the route through the nodes). model\_reference \{"section": "Hanging cables"\}. Its reference: model\_reference \{"command": "flex.hang\_lock"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "flex.hang_lock" ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "flex.hang_lock"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Locks the hanging item where it rests: an ordinary Flex item again, one undo step. Result: flex, nodes, length, warnings and deviation (mm, the farthest the chain is from the route through the nodes). model_reference {\"section\": \"Hanging cables\"}. Its reference: model_reference {\"command\": \"flex.hang_lock\"}.",
  "examples": [
    {
      "cmd": "flex.hang_lock"
    }
  ],
  "properties": {
    "cmd": {
      "const": "flex.hang_lock"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "flex.hang_lock",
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

Hanging cables > Hanging cable commands and query

| Command | Fields | Result |
|---|---|---|
| `flex.hang_lock` | | as the `flex.*` commands (`flex`, `nodes`, `length`, `warnings`) and `deviation` (mm: the farthest the chain is from the route through the nodes); one undo step `Edit Flex1`. Refused (the item still hangs) when the kept nodes are not a valid item or the item is not made whole along them ([Locking a hanging cable](#locking-a-hanging-cable)) |

### Hanging cables > The hanging session

Runtime state of the document, as a preview is: the design does not
change until the lock, and any change of it (an edit, an undo, another
item let hang) ends the session, but `gravity.set`: with a new direction
the item goes on hanging, awake, its gravity the new one and its
obstacles the bodies as they are after the change
(`Document::hang_follow_gravity`), so that a panel can turn gravity
while the item hangs; `gravity.clear` lets it go. No simulation ever
runs in a recompute. `flex.hang_step`, `flex.hang_set` and
`flex.hang_cancel` change only the session: they run without a design
change's work (no undo step, no policy, failures or warnings before and
after, no comments' places, no `recomputed` or `error` in their
answers), so that a step can run many times a second. With no item
hanging, `flex.hang_step`, `flex.hang_set` and `flex.hang_lock` are
refused (`no flex item hangs`; `flex.hang_cancel` answers `cancelled`
false); the first of them after a change of the design that ended the
session is refused with `the design changed since the item was let hang;
let it hang again`.
