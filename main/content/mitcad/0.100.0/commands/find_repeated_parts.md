{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "find_repeated_parts",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/find_repeated_parts.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/find_repeated_parts.json)

Find Repeated Parts

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/find_repeated_parts.json)

## Native command JSON Schema

Find Repeated Parts: a base feature's copies of one body become occurrences of one component. Result: components (component, name, feature, body, occurrences, copies each), kept. Its reference: model\_reference \{"command": "find\_repeated\_parts"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "find_repeated_parts" ` | Yes |  |  |
| ` feature ` | ` string ` | Yes | The base feature | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` tolerance ` | ` number ` | No | How far copies may differ, mm; default the design's join tolerance, else 0.01 mm |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "find_repeated_parts",
    "feature": "F1"
  },
  {
    "cmd": "find_repeated_parts",
    "feature": "F1",
    "tolerance": 0.05
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Find Repeated Parts: a base feature's copies of one body become occurrences of one component. Result: components (component, name, feature, body, occurrences, copies each), kept. Its reference: model_reference {\"command\": \"find_repeated_parts\"}.",
  "examples": [
    {
      "cmd": "find_repeated_parts",
      "feature": "F1"
    },
    {
      "cmd": "find_repeated_parts",
      "feature": "F1",
      "tolerance": 0.05
    }
  ],
  "properties": {
    "cmd": {
      "const": "find_repeated_parts"
    },
    "feature": {
      "description": "The base feature",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "tolerance": {
      "description": "How far copies may differ, mm; default the design's join tolerance, else 0.01 mm",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "feature"
  ],
  "title": "find_repeated_parts",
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

Find Repeated Parts

| Command | Fields | Result |
|---|---|---|
| `find_repeated_parts` | `feature` (a base feature's uid), `tolerance` (mm, optional; greater than zero; default the design's join tolerance, else 0.01 mm) | `components`: `component`, `name`, `feature`, `body`, `occurrences`, `copies`; `kept`; `combines` |

## Find Repeated Parts

```json
{"cmd": "find_repeated_parts", "feature": "F1"}
{"cmd": "find_repeated_parts", "feature": "F1", "tolerance": 0.001}
{"cmd": "import_file", "path": "assembly.step", "repeated_parts": true}
```
