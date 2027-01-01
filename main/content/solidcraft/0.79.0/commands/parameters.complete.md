{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parameters.complete",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parameters.complete.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parameters.complete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parameters.complete.json)

## Input JSON Schema

Suggest completions for the word at the end of some expression text: parameters (by name, anywhere in it), functions, constants and units. Changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` include_groups ` | ` boolean \| null ` | No | Include navigable namespace prefixes with a trailing dot. Off by default. |  |
| ` prefix ` | ` string \| null ` | No | Text before the cursor, including a partial qualified parameter name. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Suggest completions for the word at the end of some expression text: parameters (by name,\nanywhere in it), functions, constants and units. Changes nothing.",
  "properties": {
    "include_groups": {
      "description": "Include navigable namespace prefixes with a trailing dot. Off by default.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "prefix": {
      "default": null,
      "description": "Text before the cursor, including a partial qualified parameter name.",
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
| ` text ` | ` string ` | Yes | A full name, a namespace prefix ending in a dot, a function and \`(\`, a constant or a unit. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CompletionKind

` string `

What a completion is. enum: ` ["group", "parameter", "function", "unit", "constant"] `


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
          "description": "A full name, a namespace prefix ending in a dot, a function and `(`, a constant or a unit.",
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
        "group",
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
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
