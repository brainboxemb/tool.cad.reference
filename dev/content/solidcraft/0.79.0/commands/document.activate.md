{
  "referenceBackend": "solidcraft",
  "referenceCategory": "document",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "document.activate",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/document.activate.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/document.activate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/document.activate.json)

## Input JSON Schema

Show an open design in its tab and make it the one every other command acts on. In the window this also closes the File / Start page when it covers the designs (#24254).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_id ` | ` string ` | Yes | The design's id, as \`document.list\` or \`file.new\` with \`new\_tab\` gives it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show an open design in its tab and make it the one every other command acts on. In the\nwindow this also closes the File / Start page when it covers the designs (#24254).",
  "properties": {
    "document_id": {
      "description": "The design's id, as `document.list` or `file.new` with `new_tab` gives it.",
      "type": "string"
    }
  },
  "required": [
    "document_id"
  ],
  "title": "DocumentActivateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`document.activate\` returns: the design now shown.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_id ` | ` string ` | Yes | The design now active. |  |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` path ` | ` string \| null ` | Yes | The file it is saved in, or null while it has none. |  |
| ` background ` | ` boolean ` | No | True when the window did not bring the design to the front: the in-app Assistant, with Follow tabs opened by the Assistant off, goes on with it in its background tab, where commands that need the design on screen are refused. Left out when the design is shown. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | With \`background\`: why the design is not shown and what that means for the next commands. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `document.activate` returns: the design now shown.",
  "properties": {
    "background": {
      "description": "True when the window did not bring the design to the front: the in-app Assistant, with\nFollow tabs opened by the Assistant off, goes on with it in its background tab, where\ncommands that need the design on screen are refused. Left out when the design is shown.",
      "type": "boolean"
    },
    "document_id": {
      "description": "The design now active.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "Its name.",
      "type": "string"
    },
    "note": {
      "description": "With `background`: why the design is not shown and what that means for the next commands.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file it is saved in, or null while it has none.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "document_id",
    "name",
    "path"
  ],
  "title": "DocumentActivateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
document_id: an open design's id, from document.list, document.revision or file.new with new_tab → document_id, name, path; shows that design's tab, closing the window's File / Start page when it covers the designs (also for the design already active), and every command after this one acts on it. Never edits a design or opens a dialog; an id that no open design has is an error
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "document.activate",
  "label": "Show Design",
  "panel": "",
  "params": "document_id: an open design's id, from document.list, document.revision or file.new with new_tab → document_id, name, path; shows that design's tab, closing the window's File / Start page when it covers the designs (also for the design already active), and every command after this one acts on it. Never edits a design or opens a dialog; an id that no open design has is an error",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
