{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.browser",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.browser.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.browser.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.browser.json)

## Input JSON Schema

\`view.browser\`: show or hide the Browser tree panel, the design's tree of components, bodies and sketches. A window setting the app keeps: not saved with the design, not an undo step, and it never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` visible ` | ` boolean ` | No | True shows the Browser tree panel, false hides it; omitted toggles it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.browser`: show or hide the Browser tree panel, the design's tree of components, bodies\nand sketches. A window setting the app keeps: not saved with the design, not an undo step,\nand it never opens a dialog.",
  "properties": {
    "visible": {
      "description": "True shows the Browser tree panel, false hides it; omitted toggles it.",
      "type": "boolean"
    }
  },
  "title": "BrowserTreeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.browser\` returns: the request echoed. The window applies it to the Browser tree panel and the design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` visible ` | ` boolean \| null ` | No | The requested state; absent when the call asked to toggle it. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.browser` returns: the request echoed. The window applies it to the Browser tree\npanel and the design is not changed.",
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
    "visible": {
      "description": "The requested state; absent when the call asked to toggle it.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "BrowserTreeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
visible?: bool (omitted: toggle) → visible?; show or hide the Browser tree panel, the design's tree of components, bodies and sketches (window setting)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "view.browser",
  "label": "Browser Tree",
  "panel": "",
  "params": "visible?: bool (omitted: toggle) → visible?; show or hide the Browser tree panel, the design's tree of components, bodies and sketches (window setting)",
  "ribbon": [
    {
      "group": "Views",
      "in_menu": true,
      "label": "Browser Tree",
      "tab": "View"
    }
  ],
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
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
