{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "select.dimensions_on_click",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/select.dimensions_on_click.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/select.dimensions_on_click.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/select.dimensions_on_click.json)

## Input JSON Schema

\`select.dimensions\_on\_click\`: whether a plain click on a face also shows the dimensions that made it, to drag or type (#6642). A window setting: the design, its history and the selection are untouched.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean \| null ` | No | True shows the dimensions on a face click, false only selects; omitted switches between the two. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`select.dimensions_on_click`: whether a plain click on a face also shows the dimensions that\nmade it, to drag or type (#6642). A window setting: the design, its history and the selection\nare untouched.",
  "properties": {
    "on": {
      "default": null,
      "description": "True shows the dimensions on a face click, false only selects; omitted switches between the two.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "DimensionsOnClickParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.dimensions\_on\_click\` returns: the request echoed. The window applies it to its preference; the design is not changed and nothing is added to undo.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` on ` | ` boolean \| null ` | No | The requested state; absent when the call asked to switch. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.dimensions_on_click` returns: the request echoed. The window applies it to its\npreference; the design is not changed and nothing is added to undo.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on": {
      "description": "The requested state; absent when the call asked to switch.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "DimensionsOnClick",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
on?: bool (omitted: switch) → on?; a plain click on a face also shows the dimensions that made it, to drag or type (window setting, off by default)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.dimensions_on_click",
  "label": "Show Dimensions on Click",
  "panel": "",
  "params": "on?: bool (omitted: switch) → on?; a plain click on a face also shows the dimensions that made it, to drag or type (window setting, off by default)",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
