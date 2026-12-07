{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "set_selectable",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/set_selectable.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/set_selectable.json)

Selectable bodies and sketches

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/set_selectable.json)

## Native command JSON Schema

Selectable of a body's or a sketch's row (mitcad#3244): whether the view picks the item's geometry in one occurrence; it stays shown as its light bulb says. With neither body nor sketch, a whole occurrence (a component row's Selectable, mitcad#3292): everything it places, the occurrences inside it too, in that occurrence alone. One undo step unless nothing changes. Its reference: model\_reference \{"command": "set\_selectable"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_selectable" ` | Yes |  |  |
| ` selectable ` | ` boolean ` | Yes | Picked in the view or not |  |
| ` body ` | ` string ` | No | The body; or give sketch, or neither for a whole occurrence (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` occurrence ` | ` string ` | No | The occurrence that places it, by its path from the root (O1/O4); "" or left out for the root's; the occurrence itself when neither body nor sketch is given |  |
| ` sketch ` | ` string ` | No | The sketch; or give body, or neither for a whole occurrence | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "body": "F2.b0",
    "cmd": "set_selectable",
    "selectable": false
  },
  {
    "cmd": "set_selectable",
    "occurrence": "O1",
    "selectable": true,
    "sketch": "F1"
  },
  {
    "cmd": "set_selectable",
    "occurrence": "O1",
    "selectable": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Selectable of a body's or a sketch's row (mitcad#3244): whether the view picks the item's geometry in one occurrence; it stays shown as its light bulb says. With neither body nor sketch, a whole occurrence (a component row's Selectable, mitcad#3292): everything it places, the occurrences inside it too, in that occurrence alone. One undo step unless nothing changes. Its reference: model_reference {\"command\": \"set_selectable\"}.",
  "examples": [
    {
      "body": "F2.b0",
      "cmd": "set_selectable",
      "selectable": false
    },
    {
      "cmd": "set_selectable",
      "occurrence": "O1",
      "selectable": true,
      "sketch": "F1"
    },
    {
      "cmd": "set_selectable",
      "occurrence": "O1",
      "selectable": false
    }
  ],
  "properties": {
    "body": {
      "description": "The body; or give sketch, or neither for a whole occurrence (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "cmd": {
      "const": "set_selectable"
    },
    "occurrence": {
      "description": "The occurrence that places it, by its path from the root (O1/O4); \"\" or left out for the root's; the occurrence itself when neither body nor sketch is given",
      "type": "string"
    },
    "selectable": {
      "description": "Picked in the view or not",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch; or give body, or neither for a whole occurrence",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "selectable"
  ],
  "title": "set_selectable",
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

Selectable bodies and sketches

| Command | Fields | Result |
|---|---|---|
| `set_selectable` | `body` (`F2.b0`) or `sketch` (`F4`, a 2D or 3D sketch), exactly one; `occurrence` (the occurrence that places it, a path from the root, `O1/O4`; empty or left out for the root's); `selectable` | undo step `Make Body1 Unselectable` / `Make Body1 Selectable` unless nothing changes; nothing recomputed; neither or both of `body` and `sketch`, a body that is not there at the marker, a feature that is no sketch and an occurrence path that is not there are refused |

## Selectable of a whole occurrence

`set_selectable` ([Selectable bodies and
sketches](#selectable-bodies-and-sketches-mitcad3244)) also takes an
occurrence alone, with neither `body` nor `sketch`: `{"cmd":
"set_selectable", "occurrence": "O1", "selectable": false}`, a component
row's **Selectable** (GitHub mitcad/Mitcad#1059). Undo step `Make Part:1
Unselectable` / `Make Part:1 Selectable` (the occurrence's name) unless
nothing changes; nothing recomputed; an empty path or one that is not
placed is refused.
