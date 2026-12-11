{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "select.filter",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/select.filter.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/select.filter.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/select.filter.json)

## Input JSON Schema

\`select.filter\`: the pick granularity the window uses. \`mode\` is optional in the type, so the check leaves its refusal to the handler, and required in the schema, because the handler refuses a call without it. The headless engine only echoes the mode; the window keeps it as its own state.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | [` SelectMode `](#input-json-schema-type-selectmode) | Yes | How fine a click picks: a whole body, one of its faces, or one placed component. |  |


### Referenced types

#### Input JSON Schema type SelectMode

` "body" ` \| ` "face" ` \| ` "component" `

How fine the window lets a click pick: the three words \`select.filter\` takes.

- ` oneOf 1 ` — ` "body" `: A whole body.
- ` oneOf 2 ` — ` "face" `: One face of a body.
- ` oneOf 3 ` — ` "component" `: One placed component.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SelectMode": {
      "description": "How fine the window lets a click pick: the three words `select.filter` takes.",
      "oneOf": [
        {
          "const": "body",
          "description": "A whole body.",
          "type": "string"
        },
        {
          "const": "face",
          "description": "One face of a body.",
          "type": "string"
        },
        {
          "const": "component",
          "description": "One placed component.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`select.filter`: the pick granularity the window uses. `mode` is optional in the type, so the\ncheck leaves its refusal to the handler, and required in the schema, because the handler refuses a\ncall without it. The headless engine only echoes the mode; the window keeps it as its own state.",
  "properties": {
    "mode": {
      "$ref": "#/$defs/SelectMode",
      "description": "How fine a click picks: a whole body, one of its faces, or one placed component."
    }
  },
  "required": [
    "mode"
  ],
  "title": "SelectFilterParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.filter\` returns: the mode it was given.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | [` SelectMode `](#output-json-schema-type-selectmode) | Yes | The mode the window picks at now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type SelectMode

` "body" ` \| ` "face" ` \| ` "component" `

How fine the window lets a click pick: the three words \`select.filter\` takes.

- ` oneOf 1 ` — ` "body" `: A whole body.
- ` oneOf 2 ` — ` "face" `: One face of a body.
- ` oneOf 3 ` — ` "component" `: One placed component.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "SelectMode": {
      "description": "How fine the window lets a click pick: the three words `select.filter` takes.",
      "oneOf": [
        {
          "const": "body",
          "description": "A whole body.",
          "type": "string"
        },
        {
          "const": "face",
          "description": "One face of a body.",
          "type": "string"
        },
        {
          "const": "component",
          "description": "One placed component.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.filter` returns: the mode it was given.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "mode": {
      "$ref": "#/$defs/SelectMode",
      "description": "The mode the window picks at now."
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
    "mode"
  ],
  "title": "SelectFilterResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
mode: body|face|component → validated UI pick granularity; headless echo only, no document edits or undo
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.filter",
  "label": "Selection filter",
  "panel": "",
  "params": "mode: body|face|component → validated UI pick granularity; headless echo only, no document edits or undo",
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
| [0.61.0](../../0.61.0/commands/select.filter.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/select.filter.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/select.filter.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/select.filter.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/select.filter.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/select.filter.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/select.filter.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/select.filter.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/select.filter.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/select.filter.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/select.filter.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
