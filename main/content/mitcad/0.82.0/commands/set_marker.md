{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "set_marker",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/set_marker.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/set_marker.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/set_marker.json)

## Native command JSON Schema

Moves the timeline marker: the features from position on are rolled back. Its reference: model\_reference \{"command": "set\_marker"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_marker" ` | Yes |  |  |
| ` position ` | ` integer ` | Yes | The number of features before the marker | minimum: ` 0 ` |
| ` temporary ` | ` boolean ` | No | For a command's preview only: no undo step, no new revision; the marker must be put back before anything is committed or saved | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_marker",
    "position": 2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves the timeline marker: the features from position on are rolled back. Its reference: model_reference {\"command\": \"set_marker\"}.",
  "examples": [
    {
      "cmd": "set_marker",
      "position": 2
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_marker"
    },
    "position": {
      "description": "The number of features before the marker",
      "minimum": 0,
      "type": "integer"
    },
    "temporary": {
      "default": false,
      "description": "For a command's preview only: no undo step, no new revision; the marker must be put back before anything is committed or saved",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "position"
  ],
  "title": "set_marker",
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

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `set_marker` | `position`: the number of features before the marker; `temporary` (default false) | |

## Commands

A command that brings a warning to a feature that was there before it
says so in its result (mitcad#1729): `"warnings"` lists each warning such
a feature has now and did not have before the command, as
`"<feature's name>: <warning>"` in timeline order, the text the `feature`
query gives (with the names, for agents), and `"warning_messages"` says
the same in plain words. So `set_parameter`, `suppress_feature`,
`set_marker`, `undo` and the others tell, for example, that a driven
dimension split an extruded profile and the extrude kept its region as
the pieces (`"Extrude1: region r{…} found as r{…} + r{…} after a change in
Sketch1"`), without a look at the timeline; a warning that stays as it
was is not repeated, and one that goes brings nothing. In `add_feature`
and `edit_feature` they come after the feature's own warnings (which are
without its name; no `"warning_messages"` there); in a sketch command
after its own, in both lists. A feature the command added is left out
(`add_feature` gives its own, an import reports its items). A command
whose `"warnings"` say something else (an export's, a count) keeps them
as they are. In every case each is also a warning among the result's
`"notices"`, with the feature's uid as its `target` and its places.
Tests: `core.model.sketch-refs` (`profile_selection_tests.rs`), `cli.mcp`
(`mcp-test.py`, with `"timeline": "none"`).

### Commands > Timeline and parameters

- `set_marker` with `"temporary": true` evaluates a command editor's
  rollback without adding an undo step, dropping redo or changing the
  revision. The editor must restore the original marker with the same flag
  before committing an edit or saving. Cancellation leaves the marker,
  history, revision and displayed results unchanged. Ordinary marker moves
  keep their existing undo behavior.
