{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "file.new",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/file.new.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/file.new.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/file.new.json)

## Input JSON Schema

Start a new, empty design and make it the current one, replacing the design that is open (save it first: this does not ask). A name you give is kept by Save As. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string \| null ` | No | The design's name. Default: "Untitled". A name other than "Untitled" (and not blank) is the user's own, so Save As offers it as the file name. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Start a new, empty design and make it the current one, replacing the design that is open\n(save it first: this does not ask). A name you give is kept by Save As. Not an undo step.",
  "properties": {
    "name": {
      "default": null,
      "description": "The design's name. Default: \"Untitled\". A name other than \"Untitled\" (and not blank) is\nthe user's own, so Save As offers it as the file name.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "NewDesignParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.new\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The new design's name: the \`name\` given, else "Untitled". |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.new` returns.",
  "properties": {
    "name": {
      "description": "The new design's name: the `name` given, else \"Untitled\".",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "name"
  ],
  "title": "NewDesignResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "new",
  "id": "file.new",
  "label": "New Design",
  "panel": "",
  "params": "name?",
  "shortcut": "Ctrl+N",
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/file.new.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/file.new.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.new.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.new.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.new.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.new.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.new.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.new.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.new.md) | metadata changed | input: modified, output: modified |
| 0.45.0 (current) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/file.new.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.new.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
