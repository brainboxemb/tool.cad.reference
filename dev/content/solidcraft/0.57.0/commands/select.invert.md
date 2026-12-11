{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "select.invert",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/select.invert.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/select.invert.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/select.invert.json)

## Input JSON Schema

\`select.invert\` takes no parameters. It selects, in place of the selected faces, the other faces of their bodies; in place of the selected edges, the other edges of their bodies; and in place of the selected bodies, the other bodies that are shown. A body selected together with faces or edges of it is not swapped for the other bodies: the invert stays inside it. Other selected items, such as features or sketch curves, stay selected. Refused when nothing of those three kinds is selected, or when the result would exceed 10,000 items. Not an undo step.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`select.invert` takes no parameters. It selects, in place of the selected faces, the other\nfaces of their bodies; in place of the selected edges, the other edges of their bodies; and in\nplace of the selected bodies, the other bodies that are shown. A body selected together with\nfaces or edges of it is not swapped for the other bodies: the invert stays inside it. Other\nselected items, such as features or sketch curves, stay selected. Refused when nothing of\nthose three kinds is selected, or when the result would exceed 10,000 items. Not an undo step.",
  "title": "SelectInvertParams",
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
no parameters → in place of the selected faces, edges or bodies, the other faces or edges of their bodies, or the other shown bodies; a body selected with some of its faces or edges inverts inside it; other items stay selected
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.invert",
  "label": "Invert Selection",
  "panel": "",
  "params": "no parameters → in place of the selected faces, edges or bodies, the other faces or edges of their bodies, or the other shown bodies; a body selected with some of its faces or edges inverts inside it; other items stay selected",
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
| [0.61.0](../../0.61.0/commands/select.invert.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/select.invert.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/select.invert.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/select.invert.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/select.invert.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/select.invert.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/select.invert.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/select.invert.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
