{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "copy_simulation_study",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/copy_simulation_study.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/copy_simulation_study.json)

Simulation studies

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/copy_simulation_study.json)

## Native command JSON Schema

Copies a simulation study (mitcad#5178): a new study with the same type, bodies, settings, materials, supports, loads, contacts and probes, without its mesh and results. One undo step. Result: name. Its reference: model\_reference \{"command": "copy\_simulation\_study"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "copy_simulation_study" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study to copy |  |
| ` new_name ` | ` string ` | No | The copy's name; "\<name\> Copy" (numbered when taken) when left out |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "copy_simulation_study",
    "name": "Bracket",
    "new_name": "Bracket thicker"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copies a simulation study (mitcad#5178): a new study with the same type, bodies, settings, materials, supports, loads, contacts and probes, without its mesh and results. One undo step. Result: name. Its reference: model_reference {\"command\": \"copy_simulation_study\"}.",
  "examples": [
    {
      "cmd": "copy_simulation_study",
      "name": "Bracket",
      "new_name": "Bracket thicker"
    }
  ],
  "properties": {
    "cmd": {
      "const": "copy_simulation_study"
    },
    "name": {
      "description": "The study to copy",
      "type": "string"
    },
    "new_name": {
      "description": "The copy's name; \"<name> Copy\" (numbered when taken) when left out",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "copy_simulation_study",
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

Simulation studies

| Command | Fields | Result |
|---|---|---|
| `copy_simulation_study` | `name`, `new_name` (`<name> Copy`, numbered when taken, when left out) | `name`; the study's type, bodies, settings, materials, supports, loads, contacts and probes, without its mesh and results; undo step `Add Bracket Copy` |

## Simulation: copies, contours and views side by side

- **Copy Study:** `copy_simulation_study` `{name, new_name}` adds a study
  with the same type, bodies, settings, materials, supports, loads,
  contacts and probes, named `new_name` or `<name> Copy` (`<name> Copy 2`
  and on when taken); its mesh and results are not copied (the session's
  results are [the study's own](#simulation-whose-results-they-are);
  a results folder may still serve the same inputs to its solve). Answers `name`; one undo step (`Add Bracket
  Copy`); a name in use is refused (`a simulation study Stiffer exists`).
