{
  "referenceBackend": "solidcraft",
  "referenceCategory": "document",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "document.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/document.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/document.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/document.list.json)

## Input JSON Schema

List the designs that are open, in tab order. Reads only.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the designs that are open, in tab order. Reads only.",
  "title": "DocumentListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`document.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active_document_id ` | ` string ` | Yes | The \`document\_id\` of the design every other command acts on now. |  |
| ` documents ` | ` array ` of ([` OpenDocument `](#output-json-schema-type-opendocument)) | Yes | The open designs, in tab order. |  |
| ` start_page ` | ` boolean ` | Yes | Whether the window's File / Start page covers the designs, so the active design is not on screen whatever the view commands do; \`document.activate\` with its id shows it (#24254). Always false on the command line and headless servers, which have no window. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` shown_document_id ` | ` string \| null ` | No | The \`document\_id\` of the design the window shows, when it is not the active one: the caller's commands run in a background tab (an Assistant turn working behind the shown tab). Left out otherwise. |  |


### Structure: ` documents `

- ` Array item ` — [` OpenDocument `](#output-json-schema-type-opendocument)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type OpenDocument

` object `

One open design in \`document.list\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` boolean ` | Yes | Whether this is the design every other command acts on. |  |
| ` dirty ` | ` boolean ` | Yes | Whether the design has changes that are not saved. |  |
| ` document_id ` | ` string ` | Yes | The design's id, the one \`document.revision\` gives. Kept while the design stays open, through saves and renames; another for each design started or opened. |  |
| ` name ` | ` string ` | Yes | The design's name, as its tab shows it. |  |
| ` path ` | ` string \| null ` | Yes | The file the design is saved in, or null while it has none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "OpenDocument": {
      "description": "One open design in `document.list`.",
      "properties": {
        "active": {
          "description": "Whether this is the design every other command acts on.",
          "type": "boolean"
        },
        "dirty": {
          "description": "Whether the design has changes that are not saved.",
          "type": "boolean"
        },
        "document_id": {
          "description": "The design's id, the one `document.revision` gives. Kept while the design stays open,\nthrough saves and renames; another for each design started or opened.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The design's name, as its tab shows it.",
          "type": "string"
        },
        "path": {
          "description": "The file the design is saved in, or null while it has none.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "document_id",
        "name",
        "path",
        "active",
        "dirty"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `document.list` returns.",
  "properties": {
    "active_document_id": {
      "description": "The `document_id` of the design every other command acts on now.",
      "type": "string"
    },
    "documents": {
      "description": "The open designs, in tab order.",
      "items": {
        "$ref": "#/$defs/OpenDocument"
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
    "shown_document_id": {
      "description": "The `document_id` of the design the window shows, when it is not the active one: the\ncaller's commands run in a background tab (an Assistant turn working behind the shown\ntab). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "start_page": {
      "description": "Whether the window's File / Start page covers the designs, so the active design is not on\nscreen whatever the view commands do; `document.activate` with its id shows it (#24254).\nAlways false on the command line and headless servers, which have no window.",
      "type": "boolean"
    }
  },
  "required": [
    "documents",
    "active_document_id",
    "start_page"
  ],
  "title": "DocumentListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → documents: [{document_id, name, path, active, dirty}] of the open designs in tab order; active_document_id: the design every other command acts on; shown_document_id: the design on screen, only when the caller's commands run in a background tab; start_page: true while the window's File / Start page covers the designs, so the active design is not on screen (document.activate with its id shows it). The command line and headless servers have one design and no Start page; read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "document.list",
  "label": "List Designs",
  "panel": "",
  "params": "no parameters → documents: [{document_id, name, path, active, dirty}] of the open designs in tab order; active_document_id: the design every other command acts on; shown_document_id: the design on screen, only when the caller's commands run in a background tab; start_page: true while the window's File / Start page covers the designs, so the active design is not on screen (document.activate with its id shows it). The command line and headless servers have one design and no Start page; read-only",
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
| 0.53.0 | metadata changed | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
