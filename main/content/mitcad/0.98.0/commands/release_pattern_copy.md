{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "release_pattern_copy",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/release_pattern_copy.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/release_pattern_copy.json)

Datums and patterns of components in an assembly \> Release a copy from its pattern

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/release_pattern_copy.json)

## Native command JSON Schema

Releases one copy made by a Rectangular, Circular or Path Pattern, a Mirror or a Pattern at Points of components: it becomes an ordinary occurrence at its current placement, which can be moved, jointed, deleted or made unique, and the pattern no longer makes it, also after its quantities change. One undo step; undo gives the copy back to the pattern. Result: occurrence, name, pattern. Its reference: model\_reference \{"command": "release\_pattern\_copy"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "release_pattern_copy" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The copy: an occurrence uid (O7), name (Bolt:3) or path from the root (O1/O7) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "release_pattern_copy",
    "occurrence": "O7"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Releases one copy made by a Rectangular, Circular or Path Pattern, a Mirror or a Pattern at Points of components: it becomes an ordinary occurrence at its current placement, which can be moved, jointed, deleted or made unique, and the pattern no longer makes it, also after its quantities change. One undo step; undo gives the copy back to the pattern. Result: occurrence, name, pattern. Its reference: model_reference {\"command\": \"release_pattern_copy\"}.",
  "examples": [
    {
      "cmd": "release_pattern_copy",
      "occurrence": "O7"
    }
  ],
  "properties": {
    "cmd": {
      "const": "release_pattern_copy"
    },
    "occurrence": {
      "description": "The copy: an occurrence uid (O7), name (Bolt:3) or path from the root (O1/O7)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "release_pattern_copy",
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

Datums and patterns of components in an assembly > Release a copy from its pattern

| Command | Fields | Result |
|---|---|---|
| `release_pattern_copy` | `occurrence` (uid, name such as `Bolt:3`, or path from the root `O1/O7`): a copy a pattern made | `occurrence`, `name`, `pattern` (the feature it was released from) |

### Splits > Mirrored components of asymmetric components

A mirrored component goes with its mirror: deleting the mirror (its undo
step deletes the component, the components only it holds and their
features), an edit that no longer mirrors its source or `mirror_images:
false` drops the entry, and the copy is an occurrence of the source again.
A released copy (`release_pattern_copy`) keeps its component as an
ordinary one. An edit of the mirror that leaves `mirrored` out (the panel)
keeps the entries of the sources it still mirrors.

### Datums and patterns of components in an assembly > Release a copy from its pattern

```json
{"cmd": "release_pattern_copy", "occurrence": "O7"}
```
