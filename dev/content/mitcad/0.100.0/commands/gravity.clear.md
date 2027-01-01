{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "gravity.clear",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/gravity.clear.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/gravity.clear.json)

Gravity \> Gravity commands and query

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/gravity.clear.json)

## Native command JSON Schema

Takes the design's direction of gravity away; an item that hangs is let go (put back as it was). Result: as the gravity query. model\_reference \{"section": "Gravity"\}. Its reference: model\_reference \{"command": "gravity.clear"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "gravity.clear" ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "gravity.clear"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Takes the design's direction of gravity away; an item that hangs is let go (put back as it was). Result: as the gravity query. model_reference {\"section\": \"Gravity\"}. Its reference: model_reference {\"command\": \"gravity.clear\"}.",
  "examples": [
    {
      "cmd": "gravity.clear"
    }
  ],
  "properties": {
    "cmd": {
      "const": "gravity.clear"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "gravity.clear",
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

Gravity > Gravity commands and query

| Command | Fields | Result |
|---|---|---|
| `gravity.clear` | | the same; undo step `Clear Gravity` |

### Gravity > Gravity commands and query

A Flex item that hangs while the direction changes (the Let It Hang
panel's Direction From) goes on hanging and settles again toward the new
direction, among the bodies as they are after the change;
`gravity.clear` leaves no direction, so it is let go (put back as it
was). The change is an undo step of its own all the same; undoing it, as
any other change of the design, ends the hanging ([The hanging
session](#the-hanging-session)).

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
