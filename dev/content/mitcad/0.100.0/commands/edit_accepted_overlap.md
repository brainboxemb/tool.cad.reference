{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_accepted_overlap",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_accepted_overlap.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_accepted_overlap.json)

Accepted overlaps

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_accepted_overlap.json)

## Native command JSON Schema

Changes the note or the limits of an accepted overlap; what was accepted stays as measured. One undo step unless nothing changes. Result: accepted. Its reference: model\_reference \{"command": "edit\_accepted\_overlap"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_accepted_overlap" ` | Yes |  |  |
| ` id ` | ` integer ` | Yes | Its id in the interference query's accepted | minimum: ` 1 ` |
| ` depth_limit ` | ` number ` | No | How much deeper it may get, mm (default 0.01) | minimum: ` 0 ` |
| ` note ` | ` string ` | No | Why the overlap is meant |  |
| ` volume_limit ` | ` number ` | No | How much larger the overlap may get before the check tells it again, percent of the accepted volume (default 10) | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_accepted_overlap",
    "depth_limit": 0.05,
    "id": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes the note or the limits of an accepted overlap; what was accepted stays as measured. One undo step unless nothing changes. Result: accepted. Its reference: model_reference {\"command\": \"edit_accepted_overlap\"}.",
  "examples": [
    {
      "cmd": "edit_accepted_overlap",
      "depth_limit": 0.05,
      "id": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_accepted_overlap"
    },
    "depth_limit": {
      "description": "How much deeper it may get, mm (default 0.01)",
      "minimum": 0,
      "type": "number"
    },
    "id": {
      "description": "Its id in the interference query's accepted",
      "minimum": 1,
      "type": "integer"
    },
    "note": {
      "description": "Why the overlap is meant",
      "type": "string"
    },
    "volume_limit": {
      "description": "How much larger the overlap may get before the check tells it again, percent of the accepted volume (default 10)",
      "minimum": 0,
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "edit_accepted_overlap",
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

Accepted overlaps

| Command | Fields | Result |
|---|---|---|
| `edit_accepted_overlap` | `id`, and any of `note`, `volume_limit`, `depth_limit`; the rest stays | `accepted`, as above; undo step `Edit Accepted Overlap`, none when nothing changes |
