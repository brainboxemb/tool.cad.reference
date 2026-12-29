{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "paste_bodies",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/paste_bodies.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/paste_bodies.json)

Commands \> paste\_bodies

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/paste_bodies.json)

## Native command JSON Schema

Paste: bodies the copy\_bodies query copied (from this design or another) as the bodies of one new base feature in the active component, at the timeline marker, each placed in the active component's coordinates as it was in the copied design's, with its name, material and appearances. No link and no history. One undo step. Result: feature, feature\_name, bodies, names, component. Its reference: model\_reference \{"command": "paste\_bodies"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` object `) | Yes | The bodies as the copy\_bodies query gives them (each with name, brep and what the design gave it; a wing with reference stays one only beside a body of its structure, which has the same wing number) |  |
| ` cmd ` | ` "paste_bodies" ` | Yes |  |  |
| ` source ` | ` string ` | No | The name of the design copied from (copy\_bodies' source), a label only |  |


### Structure: ` bodies `

- ` Array item ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "bodies": [],
    "cmd": "paste_bodies",
    "source": "Hardware"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Paste: bodies the copy_bodies query copied (from this design or another) as the bodies of one new base feature in the active component, at the timeline marker, each placed in the active component's coordinates as it was in the copied design's, with its name, material and appearances. No link and no history. One undo step. Result: feature, feature_name, bodies, names, component. Its reference: model_reference {\"command\": \"paste_bodies\"}.",
  "examples": [
    {
      "bodies": [],
      "cmd": "paste_bodies",
      "source": "Hardware"
    }
  ],
  "properties": {
    "bodies": {
      "description": "The bodies as the copy_bodies query gives them (each with name, brep and what the design gave it; a wing with reference stays one only beside a body of its structure, which has the same wing number)",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "cmd": {
      "const": "paste_bodies"
    },
    "source": {
      "description": "The name of the design copied from (copy_bodies' source), a label only",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "bodies"
  ],
  "title": "paste_bodies",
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

Commands > paste_bodies

| Command | Fields | Result |
|---|---|---|
| `paste_bodies` | `bodies` (as `copy_bodies` gave them), `source` (a label) | `feature` (the new base feature), `feature_name`, `bodies` (one per copied body, in their order), `names`, `component` (the active one); undo step `Paste Screw` or `Paste 2 Bodies` |

### Feature definitions > base

Bodies without history: the bodies of imported files, of the `.f3d`
import's stored bodies and of the imports' fallbacks, pasted bodies and a
linked design's bodies. Usually made with `import_file`, `paste_bodies` or
the [shape API](import-export.md#base-features-from-shapes), not written by
hand.

### Commands > paste_bodies

```json
{"cmd": "paste_bodies", "source": "Hardware", "bodies": [{"name": "Screw", "brep": {"format": "occt", "compression": "zlib", "size": 4211, "data": "eJ…"}}]}
```

### Queries > copy_bodies

Copies bodies and occurrences of the design as data that
[`paste_bodies`](#paste_bodies) pastes into this design or another.
