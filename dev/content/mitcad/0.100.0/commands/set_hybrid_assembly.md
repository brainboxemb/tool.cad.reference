{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_hybrid_assembly",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_hybrid_assembly.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_hybrid_assembly.json)

Moving items between components \> Moving features into components

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_hybrid_assembly.json)

## Native command JSON Schema

Allows components beside modeled bodies in the root (a hybrid assembly) without asking again, or asks again. Its reference: model\_reference \{"command": "set\_hybrid\_assembly"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_hybrid_assembly" ` | Yes |  |  |
| ` allowed ` | ` boolean ` | No | Allowed | default: ` true ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_hybrid_assembly"
  },
  {
    "allowed": false,
    "cmd": "set_hybrid_assembly"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Allows components beside modeled bodies in the root (a hybrid assembly) without asking again, or asks again. Its reference: model_reference {\"command\": \"set_hybrid_assembly\"}.",
  "examples": [
    {
      "cmd": "set_hybrid_assembly"
    },
    {
      "allowed": false,
      "cmd": "set_hybrid_assembly"
    }
  ],
  "properties": {
    "allowed": {
      "default": true,
      "description": "Allowed",
      "type": "boolean"
    },
    "cmd": {
      "const": "set_hybrid_assembly"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_hybrid_assembly",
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

Moving items between components > Moving features into components

| Command | Fields | Result |
|---|---|---|
| `set_hybrid_assembly` | `allowed` (default true; false asks again) | |

### Moving items between components > Moving features into components

**The hybrid assembly prompt.** The application asks before it makes a
component in a root with modelled bodies
(`app/framework/HybridAssembly.cpp`): Move into a New Component, Continue
as Is or Cancel. "Don't ask again for this design" runs
`set_hybrid_assembly` (undo step `Allow Hybrid Assembly`); the `document`
query then has `"hybrid_assembly": true`, and the design file keeps
`"hybrid_assembly": true`; `"allowed": false` makes the application ask
again. Tests: `core/model-tests/assembly/src/move_features_tests.rs`,
`tools/ui-hybrid-test.sh`.
