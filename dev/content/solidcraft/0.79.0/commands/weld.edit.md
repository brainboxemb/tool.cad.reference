{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.edit.json)

## Input JSON Schema

Edit the manufacturing data of several welds at once (#24180 W65).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ids ` | ` array ` of (` integer `) | Yes | The welds, by the identities weld.create returned, each once; 1 to 1000. | minItems: ` 1 `; maxItems: ` 1000 ` |
| ` clear ` | ` array ` of (` string `) | No | Names of those fields to remove. | default: ` [] `; maxItems: ` 7 ` |
| ` set ` | ` object \| null ` | No | Fields to set, each as weld.create takes it: process, position, quality, wps, filler, tail\_text, ndt. A null removes the field. | default: ` null ` |


### Structure: ` clear `

- ` Array item ` — ` string `

### Structure: ` ids `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edit the manufacturing data of several welds at once (#24180 W65).",
  "properties": {
    "clear": {
      "default": [],
      "description": "Names of those fields to remove.",
      "items": {
        "type": "string"
      },
      "maxItems": 7,
      "type": "array"
    },
    "ids": {
      "description": "The welds, by the identities weld.create returned, each once; 1 to 1000.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    },
    "set": {
      "additionalProperties": true,
      "default": null,
      "description": "Fields to set, each as weld.create takes it: process, position, quality, wps, filler,\ntail_text, ndt. A null removes the field.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "ids"
  ],
  "title": "WeldEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The welds edited.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edited ` | ` array ` of (` integer `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` edited `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The welds edited.",
  "properties": {
    "edited": {
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "edited"
  ],
  "title": "WeldEdited",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
ids: weld identities (1..1000); set?: {process?, position?, quality?, wps?, filler?, tail_text?, ndt?} as weld.create takes them; clear?: names of those fields to remove → edited: ids. All welds or none, one undo step; a symbol built from a weld's settings follows them, one given its own stays
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.edit",
  "label": "Edit Welds",
  "panel": "",
  "params": "ids: weld identities (1..1000); set?: {process?, position?, quality?, wps?, filler?, tail_text?, ndt?} as weld.create takes them; clear?: names of those fields to remove → edited: ids. All welds or none, one undo step; a symbol built from a weld's settings follows them, one given its own stays",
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
