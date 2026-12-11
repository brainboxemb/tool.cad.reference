{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "parameters.complete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/parameters.complete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/parameters.complete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/parameters.complete.json)

## Input JSON Schema

Suggest completions for the word at the end of some expression text: parameters (by name, anywhere in it), functions, constants and units. Changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` prefix ` | ` string \| null ` | No | The text before the cursor; the word being typed is its trailing letters, digits and underscores. Default: empty, which lists every parameter, function and constant. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Suggest completions for the word at the end of some expression text: parameters (by name,\nanywhere in it), functions, constants and units. Changes nothing.",
  "properties": {
    "prefix": {
      "default": null,
      "description": "The text before the cursor; the word being typed is its trailing letters, digits and\nunderscores. Default: empty, which lists every parameter, function and constant.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "ExprCompleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.complete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` suggestions ` | ` array ` of ([` Completion `](#output-json-schema-type-completion)) | Yes | Parameters first (names that start with the word, then the rest; favourites and user parameters first, at most 200), then functions, the constant \`pi\` and units. |  |
| ` word ` | ` string ` | Yes | The word being completed; empty when the text ends in something else. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` suggestions `

- ` Array item ` — [` Completion `](#output-json-schema-type-completion)

### Referenced types

#### Output JSON Schema type Completion

` object `

One suggestion.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` detail ` | ` string ` | Yes | A parameter's expression and value, a function's signature, or a unit's kind. |  |
| ` kind ` | [` CompletionKind `](#output-json-schema-type-completionkind) | Yes |  |  |
| ` text ` | ` string ` | Yes | The text to insert: a parameter's name, a function's name and \`(\`, a constant or a unit. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CompletionKind

` string `

What a completion is. enum: ` ["parameter", "function", "unit", "constant"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Completion": {
      "description": "One suggestion.",
      "properties": {
        "detail": {
          "description": "A parameter's expression and value, a function's signature, or a unit's kind.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/CompletionKind"
        },
        "text": {
          "description": "The text to insert: a parameter's name, a function's name and `(`, a constant or a unit.",
          "type": "string"
        }
      },
      "required": [
        "text",
        "kind",
        "detail"
      ],
      "type": "object"
    },
    "CompletionKind": {
      "description": "What a completion is.",
      "enum": [
        "parameter",
        "function",
        "unit",
        "constant"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.complete` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "suggestions": {
      "description": "Parameters first (names that start with the word, then the rest; favourites and user\nparameters first, at most 200), then functions, the constant `pi` and units.",
      "items": {
        "$ref": "#/$defs/Completion"
      },
      "type": "array"
    },
    "word": {
      "description": "The word being completed; empty when the text ends in something else.",
      "type": "string"
    }
  },
  "required": [
    "word",
    "suggestions"
  ],
  "title": "ExprCompletions",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
prefix?: the text before the cursor → word, suggestions [{text, kind: parameter|function|unit|constant, detail}]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "params",
  "id": "parameters.complete",
  "label": "Complete Expression",
  "panel": "",
  "params": "prefix?: the text before the cursor → word, suggestions [{text, kind: parameter|function|unit|constant, detail}]",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/parameters.complete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/parameters.complete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/parameters.complete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/parameters.complete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/parameters.complete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/parameters.complete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/parameters.complete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/parameters.complete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/parameters.complete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/parameters.complete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/parameters.complete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
