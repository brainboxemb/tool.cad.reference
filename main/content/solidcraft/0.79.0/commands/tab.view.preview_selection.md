{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "tab.view.preview_selection",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/tab.view.preview_selection.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/tab.view.preview_selection.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/tab.view.preview_selection.json)

## Input JSON Schema

\`tab.view.preview\_selection\`: a temporary model view with its own camera.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array \| null ` | No | Placed body names. Omit to use the current selection, including nested occurrences. |  |
| ` close ` | ` boolean ` | No | Close the current preview without changing the model. | default: ` false ` |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`tab.view.preview_selection`: a temporary model view with its own camera.",
  "properties": {
    "bodies": {
      "description": "Placed body names. Omit to use the current selection, including nested occurrences.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "close": {
      "default": false,
      "description": "Close the current preview without changing the model.",
      "type": "boolean"
    }
  },
  "title": "TabViewPreviewParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`tab.view.preview\_selection\`: a temporary model view with its own camera.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` close ` | ` boolean ` | Yes | Close the current preview without changing the model. | default: ` false ` |
| ` bodies ` | ` array \| null ` | No | Placed body names. Omit to use the current selection, including nested occurrences. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`tab.view.preview_selection`: a temporary model view with its own camera.",
  "properties": {
    "bodies": {
      "description": "Placed body names. Omit to use the current selection, including nested occurrences.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "close": {
      "default": false,
      "description": "Close the current preview without changing the model.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "close"
  ],
  "title": "TabViewPreviewParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: placed body names (default: selected bodies and occurrences), close?: true to dismiss → bodies, close
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "tab.view.preview_selection",
  "label": "Preview Selection",
  "panel": "",
  "params": "bodies?: placed body names (default: selected bodies and occurrences), close?: true to dismiss → bodies, close",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
