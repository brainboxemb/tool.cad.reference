{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.new",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.new.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.new.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.new.json)

## Input JSON Schema

Start a new, empty design and make it the current one. It replaces the design that is open. In the desktop window one with unsaved changes stays open instead, and the new design gets a tab of its own; the command line and headless servers hold one design, so there those changes are lost (save it first: this does not ask). A name you give is kept by Save As. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string \| null ` | No | The design's name. Default: "Untitled". A name other than "Untitled" (and not blank) is the user's own, so Save As offers it as the file name. | default: ` null ` |
| ` new_tab ` | ` boolean \| null ` | No | true opens the new design in a tab of its own, after the active one, and shows it: the design that was open stays open, as it was, and every command after this one acts on the new design. It always opens a tab, even when the active design is empty. Only a window with design tabs has them: the command line and headless servers refuse it. Default: false. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Start a new, empty design and make it the current one. It replaces the design that is open. In\nthe desktop window one with unsaved changes stays open instead, and the new design gets a tab of\nits own; the command line and headless servers hold one design, so there those changes are lost\n(save it first: this does not ask). A name you give is kept by Save As.\nNot an undo step.",
  "properties": {
    "name": {
      "default": null,
      "description": "The design's name. Default: \"Untitled\". A name other than \"Untitled\" (and not blank) is\nthe user's own, so Save As offers it as the file name.",
      "type": [
        "string",
        "null"
      ]
    },
    "new_tab": {
      "default": null,
      "description": "true opens the new design in a tab of its own, after the active one, and shows it: the\ndesign that was open stays open, as it was, and every command after this one acts on the\nnew design. It always opens a tab, even when the active design is empty. Only a window with\ndesign tabs has them: the command line and headless servers refuse it. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "NewDesignParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.new\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The new design's name: the \`name\` given, else "Untitled". |  |
| ` document_id ` | ` string \| null ` | No | The new design's id, as \`document.list\` and \`document.revision\` give it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` kept_open ` | [` KeptOpen `](#output-json-schema-type-keptopen) \| ` null ` | No | The design left open in its own tab because it has unsaved changes, where the new one would have replaced it. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warning ` | ` string \| null ` | No | Where there are no tabs: that the design replaced had unsaved changes, which are gone. |  |


### Structure: ` kept_open `

- ` anyOf 1 ` — [` KeptOpen `](#output-json-schema-type-keptopen)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type KeptOpen

` object `

A design a command left open with its unsaved changes, and started another one beside.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_id ` | ` string ` | Yes | Its id, as \`document.list\` gives it: \`document.activate\` shows it. |  |
| ` name ` | ` string ` | Yes | Its name, as its tab shows it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "KeptOpen": {
      "description": "A design a command left open with its unsaved changes, and started another one beside.",
      "properties": {
        "document_id": {
          "description": "Its id, as `document.list` gives it: `document.activate` shows it.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "Its name, as its tab shows it.",
          "type": "string"
        }
      },
      "required": [
        "document_id",
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.new` returns.",
  "properties": {
    "document_id": {
      "description": "The new design's id, as `document.list` and `document.revision` give it.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kept_open": {
      "anyOf": [
        {
          "$ref": "#/$defs/KeptOpen"
        },
        {
          "type": "null"
        }
      ],
      "description": "The design left open in its own tab because it has unsaved changes, where the new one\nwould have replaced it."
    },
    "name": {
      "description": "The new design's name: the `name` given, else \"Untitled\".",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warning": {
      "description": "Where there are no tabs: that the design replaced had unsaved changes, which are gone.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "name"
  ],
  "title": "NewDesignResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?; new_tab?: bool (true opens the design in a tab of its own after the active one and shows it, so the design that was open stays open and every later command acts on the new one; the desktop window only; default false: the active design is replaced, but in the desktop window one with unsaved changes stays open and the new design gets a tab of its own; the command line and headless servers hold one design, so there unsaved changes are lost, with no Undo) → name, document_id; kept_open {document_id, name} names the design left open
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "new",
  "id": "file.new",
  "label": "New Design",
  "panel": "",
  "params": "name?; new_tab?: bool (true opens the design in a tab of its own after the active one and shows it, so the design that was open stays open and every later command acts on the new one; the desktop window only; default false: the active design is replaced, but in the desktop window one with unsaved changes stays open and the new design gets a tab of its own; the command line and headless servers hold one design, so there unsaved changes are lost, with no Undo) → name, document_id; kept_open {document_id, name} names the design left open",
  "ribbon": [],
  "shortcut": "Ctrl+N",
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | metadata changed | output: modified |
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
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
