{
  "referenceBackend": "solidcraft",
  "referenceCategory": "contact",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "contact.enable_sets",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/contact.enable_sets.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/contact.enable_sets.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/contact.enable_sets.json)

## Input JSON Schema

Turn contact sets on or off: while on, driving a joint or playing a motion study stops where bodies in one contact set would pass through each other. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean \| null ` | No | Whether contact sets are on. Default: true. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turn contact sets on or off: while on, driving a joint or playing a motion study stops where\nbodies in one contact set would pass through each other. One undo step.",
  "properties": {
    "enabled": {
      "default": null,
      "description": "Whether contact sets are on. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "ContactEnableParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`contact.enable\_sets\`, \`contact.enable\_all\` and \`contact.disable\_all\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | Whether contact is on. |  |
| ` all ` | ` boolean \| null ` | No | From \`contact.enable\_all\`: always true, every occurrence takes part. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `contact.enable_sets`, `contact.enable_all` and `contact.disable_all` return.",
  "properties": {
    "all": {
      "description": "From `contact.enable_all`: always true, every occurrence takes part.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "enabled": {
      "description": "Whether contact is on.",
      "type": "boolean"
    },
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
    }
  },
  "required": [
    "enabled"
  ],
  "title": "ContactSwitch",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
enabled?: bool (default true) — driving joints and motion studies stop where bodies in one contact set would pass through each other
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "contact_sets",
  "id": "contact.enable_sets",
  "label": "Enable Contact Sets",
  "panel": "ASSEMBLE",
  "params": "enabled?: bool (default true) — driving joints and motion studies stop where bodies in one contact set would pass through each other",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/contact.enable_sets.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/contact.enable_sets.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/contact.enable_sets.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/contact.enable_sets.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/contact.enable_sets.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/contact.enable_sets.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/contact.enable_sets.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/contact.enable_sets.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/contact.enable_sets.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/contact.enable_sets.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/contact.enable_sets.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
