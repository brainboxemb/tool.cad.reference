{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "paste_sketch",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/paste_sketch.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/paste_sketch.json)

Paste a sketch as a new sketch

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/paste_sketch.json)

## Native command JSON Schema

Pastes a copy of a planar sketch as a new sketch of its own at the timeline marker, in the source's component, on the source's plane or face with its placement, geometry, constraints and dimensions. The copy's dimensions are parameters of its own (new names), so editing, moving (sketch.redefine\_plane) or deleting the copy leaves the source and its features as they are; the design's parameters it uses are shared. One undo step. Result: uid, name, parameters (made for the copy), status, and error or warnings when a reference taken from the source does not resolve at the marker. Its reference: model\_reference \{"command": "paste\_sketch"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "paste_sketch" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The planar sketch to copy (its uid, F1) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "paste_sketch",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pastes a copy of a planar sketch as a new sketch of its own at the timeline marker, in the source's component, on the source's plane or face with its placement, geometry, constraints and dimensions. The copy's dimensions are parameters of its own (new names), so editing, moving (sketch.redefine_plane) or deleting the copy leaves the source and its features as they are; the design's parameters it uses are shared. One undo step. Result: uid, name, parameters (made for the copy), status, and error or warnings when a reference taken from the source does not resolve at the marker. Its reference: model_reference {\"command\": \"paste_sketch\"}.",
  "examples": [
    {
      "cmd": "paste_sketch",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "paste_sketch"
    },
    "sketch": {
      "description": "The planar sketch to copy (its uid, F1)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "paste_sketch",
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

Paste a sketch as a new sketch

| Command | Fields | Result |
|---|---|---|
| `paste_sketch` | `sketch` (the planar sketch's uid) | `uid`, `name` (the next free `Sketch<n>`), `parameters` (the names made for the copy), `status` (as the `feature` query's), `warnings` (when any), and as every command's answer `error` (null, or the failure, with `failed_features`); undo step `Paste Sketch3` (the copy's name) |

## Paste a sketch as a new sketch

```json
{"cmd": "paste_sketch", "sketch": "F1"}
```
