{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_occurrence_folder",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_occurrence_folder.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_occurrence_folder.json)

Folders and order of occurrences \> Folders of a component's occurrences

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_occurrence_folder.json)

## Native command JSON Schema

Lists an occurrence in a folder of its parent component's occurrences in the browser (organization only; a folder is a name the occurrences in it share, gone when none has it), or in no folder. Refused inside a linked component. Result: folder. Its reference: model\_reference \{"command": "set\_occurrence\_folder"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_occurrence_folder" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` folder ` | ` string \| null ` | No | The folder's name; null or left out: in no folder |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_occurrence_folder",
    "folder": "Frame",
    "occurrence": "Rail:1"
  },
  {
    "cmd": "set_occurrence_folder",
    "occurrence": "Rail:1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Lists an occurrence in a folder of its parent component's occurrences in the browser (organization only; a folder is a name the occurrences in it share, gone when none has it), or in no folder. Refused inside a linked component. Result: folder. Its reference: model_reference {\"command\": \"set_occurrence_folder\"}.",
  "examples": [
    {
      "cmd": "set_occurrence_folder",
      "folder": "Frame",
      "occurrence": "Rail:1"
    },
    {
      "cmd": "set_occurrence_folder",
      "occurrence": "Rail:1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_occurrence_folder"
    },
    "folder": {
      "description": "The folder's name; null or left out: in no folder",
      "type": [
        "string",
        "null"
      ]
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "set_occurrence_folder",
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

Folders and order of occurrences > Folders of a component's occurrences

| Command | Fields | Result |
|---|---|---|
| `set_occurrence_folder` | `occurrence` (uid, name or path), `folder` (a name; null or left out: in no folder) | `folder` (the occurrence's folder after it, or null); undo step `Move Rail:1 to Frame` / `Take Rail:1 out of its Folder` unless nothing changes; nothing recomputed |
