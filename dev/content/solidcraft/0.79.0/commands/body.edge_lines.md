{
  "referenceBackend": "solidcraft",
  "referenceCategory": "body",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "body.edge_lines",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/body.edge_lines.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/body.edge_lines.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/body.edge_lines.json)

## Input JSON Schema

Draw bodies with or without their edge lines, whatever the visual style.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array \| null ` | No | Several bodies, by name. Give this or \`body\`. | default: ` null ` |
| ` body ` | ` string \| null ` | No | The body, by name. Give this or \`bodies\`. | default: ` null ` |
| ` show ` | ` boolean \| null ` | No | \`false\` draws the bodies without their edge lines; \`true\` (the default) draws them as the visual style says. | default: ` null ` |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw bodies with or without their edge lines, whatever the visual style.",
  "properties": {
    "bodies": {
      "default": null,
      "description": "Several bodies, by name. Give this or `body`.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "body": {
      "default": null,
      "description": "The body, by name. Give this or `bodies`.",
      "type": [
        "string",
        "null"
      ]
    },
    "show": {
      "default": null,
      "description": "`false` draws the bodies without their edge lines; `true` (the default) draws them as the\nvisual style says.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "BodyEdgeLinesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`body.edge\_lines\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies set. |  |
| ` show ` | ` boolean ` | Yes | Whether they now draw their edge lines. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `body.edge_lines` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies set.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    },
    "show": {
      "description": "Whether they now draw their edge lines.",
      "type": "boolean"
    }
  },
  "required": [
    "bodies",
    "show"
  ],
  "title": "BodyEdgeLinesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: its name, or bodies: several names; show?: bool (default true): false draws the bodies without their edge lines in every visual style (an overlay such as a thin label), true draws them as the style says; saved in the design
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "body.edge_lines",
  "label": "Edge Lines",
  "panel": "",
  "params": "body: its name, or bodies: several names; show?: bool (default true): false draws the bodies without their edge lines in every visual style (an overlay such as a thin label), true draws them as the style says; saved in the design",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
