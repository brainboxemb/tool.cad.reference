{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_selectable",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_selectable.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_selectable.json)

Visibility and display \> Selectable bodies, sketches and occurrences

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_selectable.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Visibility and display > Selectable bodies, sketches and occurrences

| Command | Fields | Result |
|---|---|---|
| `set_selectable` | `body` (`F2.b0`) or `sketch` (`F4`, a 2D or 3D sketch), at most one; `occurrence` (the occurrence that places it, a path from the root, `O1/O4`; empty or left out for the root's; with neither `body` nor `sketch`: the occurrence itself); `selectable` | undo step `Make Body1 Unselectable` / `Make Body1 Selectable` (`Make Part:1 Unselectable` for an occurrence, by its name). Refused: both `body` and `sketch`, neither with an empty `occurrence`, a body that is not there at the marker, a feature that is no sketch, an occurrence path that is not placed |

### Components and occurrences > Selectable of a whole occurrence

`set_selectable` ([Selectable bodies and
sketches](app-and-agents.md#selectable-bodies-sketches-and-occurrences)) also takes an
occurrence alone, with neither `body` nor `sketch`: `{"cmd":
"set_selectable", "occurrence": "O1", "selectable": false}`, a component
row's **Selectable**. Undo step `Make Part:1 Unselectable` / `Make Part:1
Selectable` (the occurrence's name) unless nothing changes; nothing
recomputed; an empty path or one that is not placed is refused.

## Convert to Features

A step of an [explode view](assemblies.md#explode-view-steps) that moves a
body of the part moves the body that took its place, along and about the
same geometry. A view isolated to a body of the part is isolated to the body
it became, and a body the view does not pick (`set_selectable`) is still not
picked, in each occurrence. A step whose direction or axis was already gone
before the conversion does not refuse it: the step reports it as before
(`convert_keeps_6325_tests.rs` in `core.model.build-timber`).
