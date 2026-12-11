{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "select.same_look",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/select.same_look.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/select.same_look.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/select.same_look.json)

## Input JSON Schema

Select the objects that use the same appearance as a body, or as one face of it. \`body\` names a body in the design and defaults to the body of the current selection; \`face\` says which face to take the appearance from and defaults to the selected face when the call doesn't name another body. A call with neither and no selection is refused, as is a body or face that isn't there and more than 10,000 matches. What it selects is \`select.set\`'s own reply. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No | The name of a body in the design. Default: the body of the current selection. |  |
| ` face ` | ` integer \| null ` | No | Which face of that body to take the appearance from. Default: the face of the current selection, when the call doesn't name another body. | minimum: ` 0 `; format: ` "uint" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select the objects that use the same appearance as a body, or as one face of it. `body` names a\nbody in the design and defaults to the body of the current selection; `face` says which face to\ntake the appearance from and defaults to the selected face when the call doesn't name another\nbody. A call with neither and no selection is refused, as is a body or face that isn't there and\nmore than 10,000 matches. What it selects is `select.set`'s own reply. Not an undo step.",
  "properties": {
    "body": {
      "description": "The name of a body in the design. Default: the body of the current selection.",
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "description": "Which face of that body to take the appearance from. Default: the face of the current\nselection, when the call doesn't name another body.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "SameLookParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.set\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selected ` | ` integer ` | Yes | How many items are selected now. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.set` returns.",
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
    "selected": {
      "description": "How many items are selected now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "selected"
  ],
  "title": "SelectSetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: world body name, face?: face index; defaults to the current body/face selection → selects objects using the resolved appearance
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.same_look",
  "label": "Select Same Look",
  "panel": "",
  "params": "body?: world body name, face?: face index; defaults to the current body/face selection → selects objects using the resolved appearance",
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
| [0.61.0](../../0.61.0/commands/select.same_look.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/select.same_look.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/select.same_look.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/select.same_look.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/select.same_look.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/select.same_look.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/select.same_look.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/select.same_look.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/select.same_look.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/select.same_look.md) | unchanged | input: introduced, output: introduced |
| [0.42.0](../../0.42.0/commands/select.same_look.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
